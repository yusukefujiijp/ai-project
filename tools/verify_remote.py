#!/usr/bin/env python3
"""Re-fetch selected UTF-8 files from yusukefujiijp/ai-project in one GitHub query.

Run from this repository. Requires git and gh with read access to github.com.
Example after pushing a reviewed commit:
  python3 tools/verify_remote.py "$(git rev-parse HEAD)" README.md AGENTS.md --branch main

Use --branch to also require the remote branch to point to the given commit.
Compares committed files, not the working tree. Check the intended diff, removed
paths, permissions and LFS payloads separately. For partial results, binary files
or large responses, verify through the original per-file route.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys


def local_blobs(commit: str, paths: list[str]) -> dict[str, str]:
    if not re.fullmatch("[0-9a-f]{40}", commit):
        raise ValueError("supply the full commit SHA")
    if not paths or len(paths) != len(set(paths)):
        raise ValueError("supply distinct repository-relative paths")
    if subprocess.check_output(["git", "--no-replace-objects", "cat-file", "-t", commit]) != b"commit\n":
        raise ValueError("expected a commit object")
    tree = subprocess.check_output(["git", "--no-replace-objects", "ls-tree", "-rz", commit])
    expected = {}
    for row in tree.split(b"\0"):
        if not row:
            continue
        meta, path = row.split(b"\t", 1)
        mode, kind, oid = meta.decode("ascii").split()
        if kind == "blob" and mode in ("100644", "100755"):
            expected[path.decode("utf-8", errors="surrogateescape")] = oid
    for path in paths:
        if path not in expected:
            raise ValueError(f"not a regular file at {commit}: {path}")
    return {path: expected[path] for path in paths}


def fetch(commit: str, paths: list[str], branch: str | None) -> dict:
    # Only numbered aliases enter the query. Path and ref values travel as variables.
    variables = {f"p{i}": f"{commit}:{p}" for i, p in enumerate(paths)}
    fields = [f"f{i}: object(expression: $p{i}) "
              "{ ... on Blob { oid byteSize isTruncated text } }" for i in range(len(paths))]
    if branch is not None:
        variables["branch"] = f"refs/heads/{branch}"
        fields.append("ref(qualifiedName: $branch) { target { oid } }")
    args = ", ".join(f"${key}: String!" for key in variables)
    query = (f"query({args}) {{ "
             'repository(owner: "yusukefujiijp", name: "ai-project") { '
             + " ".join(fields) + " } }")
    result = subprocess.check_output(
        ["gh", "api", "--hostname", "github.com", "graphql", "--input", "-"],
        input=json.dumps({"query": query, "variables": variables}).encode(),
        timeout=60,
    )
    response = json.loads(result)
    if response.get("errors") or not (response.get("data") or {}).get("repository"):
        raise ValueError("incomplete GitHub response")
    return response["data"]["repository"]


def verify(commit: str, expected: dict[str, str], remote: dict, branch: str | None) -> None:
    if branch is not None:
        ref = remote.get("ref") or {}
        if (ref.get("target") or {}).get("oid") != commit:
            raise ValueError(f"unexpected or missing branch head: {branch}")
    for i, (path, oid) in enumerate(expected.items()):
        blob = remote.get(f"f{i}") or {}
        if blob.get("isTruncated") is not False or not isinstance(blob.get("text"), str):
            raise ValueError(f"missing, non-text or truncated blob: {path}")
        data = blob["text"].encode("utf-8")
        if data.startswith((b"version https://git-lfs.github.com/spec/", b"version https://hawser.github.com/spec/")):
            raise ValueError(f"verify LFS content separately: {path}")
        actual = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        if actual != oid or blob.get("oid") != oid or blob.get("byteSize") != len(data):
            raise ValueError(f"Git blob or byte count mismatch: {path}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("commit")
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--branch")
    args = parser.parse_args()
    try:
        expected = local_blobs(args.commit, args.paths)
        remote = fetch(args.commit, args.paths, args.branch)
        verify(args.commit, expected, remote, args.branch)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        print(f"unverified: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({"commit": args.commit, "branch": args.branch, "verified": expected}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
