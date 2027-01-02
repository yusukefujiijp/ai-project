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
import errno
import hashlib
import json
import os
import re
import subprocess
import sys
from collections.abc import Iterator


def _ls_tree(commit: str, paths: list[str]) -> bytes:
    git = ["git", "--no-replace-objects"]
    # Matching many pathspecs can cost more than a full walk. Git also rejects
    # literal mode with global glob or case-insensitive matching enabled.
    if len(paths) <= 128 and not {"GIT_GLOB_PATHSPECS", "GIT_ICASE_PATHSPECS"}.intersection(os.environ):
        # Match the tree decoder even under non-UTF-8 locales. Skip aliases Git
        # would normalize or reject. The caller still checks every original path.
        specs = [
            p.encode("utf-8", errors="surrogateescape") for p in paths
            if "\0" not in p and not {"", ".", ".."}.intersection(p.split("/"))
        ]
        if not specs:
            return b""
        try:
            return subprocess.check_output([*git, "--literal-pathspecs", "ls-tree", "-z", commit, "--", *specs])
        except OSError as exc:
            if exc.errno != errno.E2BIG:
                raise
    return subprocess.check_output([*git, "ls-tree", "-rz", commit])


def _tree_rows(tree: bytes) -> Iterator[bytes]:
    # Limit the list of split rows to one chunk, extending it to a NUL boundary.
    start = 0
    while start < len(tree):
        end = tree.find(b"\0", start + 64 * 1024)
        if end == -1:
            end = len(tree)
        yield from tree[start:end].split(b"\0")
        start = end + 1


def local_blobs(commit: str, paths: list[str]) -> dict[str, str]:
    if not re.fullmatch("[0-9a-f]{40}", commit):
        raise ValueError("supply the full commit SHA")
    # Keep only requested paths in caller order. An OID field is never empty.
    expected = dict.fromkeys(paths, "")
    if not paths or len(paths) != len(expected):
        raise ValueError("supply distinct repository-relative paths")
    if subprocess.check_output(["git", "--no-replace-objects", "cat-file", "-t", commit]) != b"commit\n":
        raise ValueError("expected a commit object")
    for row in _tree_rows(_ls_tree(commit, paths)):
        if not row:
            continue
        meta, raw_path = row.split(b"\t", 1)
        mode, kind, oid = meta.decode("ascii").split()
        if kind == "blob" and mode in ("100644", "100755"):
            path = raw_path.decode("utf-8", errors="surrogateescape")
            if path in expected:
                expected[path] = oid
    for path, oid in expected.items():
        if not oid:
            raise ValueError(f"not a regular file at {commit}: {path}")
    return expected


def _require_object(value: object, field: str) -> dict:
    if not isinstance(value, dict):
        raise ValueError(f"missing or invalid GitHub object: {field}")
    return value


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
    response = _require_object(json.loads(result), "response")
    if response.get("errors"):
        raise ValueError("incomplete GitHub response")
    data = _require_object(response.get("data"), "data")
    repository = _require_object(data.get("repository"), "repository")
    if not repository:
        raise ValueError("incomplete GitHub response")
    return repository


def verify(commit: str, expected: dict[str, str], remote: dict, branch: str | None) -> None:
    _require_object(remote, "repository")
    if branch is not None:
        ref = _require_object(remote.get("ref"), f"ref for {branch}")
        target = _require_object(ref.get("target"), f"ref target for {branch}")
        if target.get("oid") != commit:
            raise ValueError(f"unexpected or missing branch head: {branch}")
    for i, (path, oid) in enumerate(expected.items()):
        blob = _require_object(remote.get(f"f{i}"), f"blob for {path}")
        if blob.get("isTruncated") is not False or not isinstance(blob.get("text"), str):
            raise ValueError(f"missing, non-text or truncated blob: {path}")
        size = blob.get("byteSize")
        if type(size) is not int or size < 0:
            raise ValueError(f"invalid byteSize: {path}")
        data = blob["text"].encode("utf-8")
        if data.startswith((b"version https://git-lfs.github.com/spec/", b"version https://hawser.github.com/spec/")):
            raise ValueError(f"verify LFS content separately: {path}")
        actual = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        if actual != oid or blob.get("oid") != oid or size != len(data):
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
