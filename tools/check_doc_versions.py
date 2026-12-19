#!/usr/bin/env python3
"""Fail when a live document's front matter version, expected_eof and trailing EOF line disagree.

Legacy documents carry their version by hand in three places: front matter "version:",
front matter "expected_eof:" (usually EOF::NAME::TOKEN, also NAME_EOF_TOKEN or END::NAME::TOKEN)
and the trailing marker line. A bump that edits one and not the others leaves a copy that lies.

The versionless form writes no version in the EOF marker (EOF::NAME, END::NAME or NAME_EOF).
There front matter "version:" is the single source of truth, so only the trailing line is
checked against expected_eof. 新規・更新は版数なし EOF::名前 を推奨.

In scope: tracked .md files whose leading front matter has expected_eof. Rules:
  eof-mismatch  the last non-blank line is the same marker (NAME) with another TOKEN
  eof-missing   the last non-blank line is not the expected_eof marker at all
  version-mismatch  versioned expected_eof only: version is set and differs from TOKEN, the
                    part of expected_eof after the last "::" or "_EOF_". A leading "v" is
                    optional on either side (1.14.0 == v1.14.0); suffixes such as -candidate
                    must match exactly.
TOKEN is a version when it starts with an optional "v" and a digit; every expected_eof on
main does. Any other trailing part is a NAME, so the marker is versionless.
`__archives/` and `ark-project/` are frozen records and are not scanned, as in
check_markdown_links.py.

Existing mismatches live in tools/doc-versions-baseline.txt as "file -> problem". A new
mismatch fails. A baseline line that no longer occurs also fails, so the file only shrinks.
Fix a legacy mismatch by making all three markers say the same version, or by moving the
document to the versionless form.

Usage: python3 tools/check_doc_versions.py [--root DIR] [--baseline FILE]
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

FROZEN = ("__archives/", "ark-project/")
TOKEN = re.compile(r"(?:::|_EOF_)([^:]+)$")
VERSION = re.compile(r"v?\d")
GUIDANCE = "新規・更新は版数なし EOF::名前 を推奨"


def tracked_files(root: Path) -> list[str]:
    out = subprocess.check_output(["git", "-C", str(root), "ls-files"], text=True)
    return [f for f in out.splitlines() if f]


def front_matter(text: str) -> str | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 3)
    return text[4:end] if end >= 0 else None


def field(block: str, key: str) -> str | None:
    m = re.search(rf"^{key}:[ \t]*(.*?)[ \t]*$", block, re.M)
    if not m:
        return None
    value = m.group(1)
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1]
    return value


def version_token(expected: str) -> str:
    """The version in expected_eof, or "" when the marker is versionless."""
    m = TOKEN.search(expected)
    return m.group(1) if m and VERSION.match(m.group(1)) else ""


def doc_problems(text: str) -> list[str]:
    block = front_matter(text)
    expected = field(block, "expected_eof") if block is not None else None
    if not expected:
        return []
    problems = []
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    last = lines[-1] if lines else ""
    token = version_token(expected)
    # The marker name with its separator: "EOF::NAME::" when versioned, else expected itself.
    name = expected[: len(expected) - len(token)] if token else expected
    if last != expected:
        same_marker = last.startswith(name) if token else (
            last.startswith(expected + "::") or last.startswith(expected + "_")
        )
        if same_marker:
            problems.append(f"eof-mismatch (expected_eof {expected}, last line {last})")
        else:
            problems.append(f"eof-missing (expected_eof {expected})")
    version = field(block, "version")
    if version and token and version.removeprefix("v") != token.removeprefix("v"):
        problems.append(f"version-mismatch (version {version}, expected_eof {token})")
    return problems


def hint(problem: str) -> str:
    expected = problem.split("expected_eof ", 1)[1].split(",")[0].rstrip(")")
    if "version-mismatch" not in problem and not version_token(expected):
        return f"make the trailing EOF line equal expected_eof; {GUIDANCE}"
    return f"make version, expected_eof and the trailing EOF line say the same version; {GUIDANCE}"


def mismatches(root: Path) -> set[str]:
    found = set()
    for f in tracked_files(root):
        if not f.endswith(".md") or f.startswith(FROZEN):
            continue
        text = (root / f).read_text(encoding="utf-8", errors="replace")
        found.update(f"{f} -> {p}" for p in doc_problems(text))
    return found


def check(root: Path, baseline: Path) -> list[str]:
    allowed = {l for l in baseline.read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")} if baseline.exists() else set()
    found = mismatches(root)
    problems = [f"{m}; {hint(m)}" for m in sorted(found - allowed)]
    problems += [f"stale-baseline: '{b}' is fixed or gone; delete it from {baseline.name}" for b in sorted(allowed - found)]
    return problems


def main() -> int:
    default_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--baseline", type=Path, default=default_root / "tools/doc-versions-baseline.txt")
    args = parser.parse_args()
    problems = check(args.root, args.baseline)
    for p in problems:
        print(f"doc-versions: {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
