#!/usr/bin/env python3
"""Fail when a live document outside ai/agents/muse/ writes another document's version number.

A version typed next to another document's name ("[auto-merge.md](...)（v005）",
"DESIGN-LAW v003") goes stale the next time that document is bumped, and nothing
notices. PR #35 and PR #60 removed such citations; the fix is to drop the number
and link to the document, which always shows its current version.

In scope: tracked .md files outside ai/agents/muse/ and outside the historical or
frozen areas of the 2026-12-15 audit: a path containing __archives/, records/,
ark-project/, control-center/changes/, artifacts/, handoff, dialogue or migration_,
or a dated name _2026-MM-DD.

A line is a citation when all of these hold:
  - it is below the leading YAML front matter, outside a section whose heading
    contains 変更履歴/版履歴/改訂履歴/履歴/Changelog/Revision/History, and is not
    an EOF marker line, an eof_sentinel/expected_eof line, a "改訂 vNNN" line or
    a "README版: vNNN" line
  - it has a version token vNNN (three digits, optional -suffix such as
    v002-candidate) that is not part of a file name (preceded by - _ / . or a
    letter or digit, or followed by an extension such as .md or .schema.json)
    and is not the tail of an EOF marker quoted in the text (EOF::NAME::vNNN)
  - the same line names a document: a .md path, a Markdown link, or
    DESIGN-LAW / CURRENT / README / charter / CONTROL / SKILL / AGENTS
A token equal to the file's own version still counts: another document often
carries the same number, and bumping the file's own version must not turn an
old citation into a new finding. Fenced blocks are scanned too, because paste
queries quote versions as well. Headings inside them do not start or end history.

Existing citations live in tools/version-citations-baseline.txt as
"file -> cited versions | line text". A new citation fails. A baseline line that
no longer occurs also fails, so the file only shrinks. Fix a citation by removing
the version number and linking to the document.

Usage: python3 tools/check_version_citations.py [--root DIR] [--baseline FILE] [--list]
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

if __package__:
    from .markdown_fences import mark_fences
else:
    from markdown_fences import mark_fences

MUSE = "ai/agents/muse/"
HISTORICAL = ("__archives/", "records/", "ark-project/", "control-center/changes/", "artifacts/", "handoff", "dialogue", "migration_")
DATED = re.compile(r"_2026-\d\d-\d\d")
HISTORY_HEADING = re.compile(r"変更履歴|版履歴|改訂履歴|履歴|Changelog|Revision|History", re.I)
VERSION = re.compile(r"(?<![A-Za-z0-9_./-])v\d{3}(?![A-Za-z0-9]|\.[A-Za-z])(?:-[A-Za-z0-9]+)*")
DOC_REF = re.compile(r"\.md\b|\]\([^)\s]+\)|DESIGN-LAW|\bCURRENT\b|README|charter|CONTROL|SKILL|AGENTS")
MARKER_TAIL = re.compile(r"(?:EOF|END)::[^\s\"'|]*?::[^\s\"'|]+|[A-Za-z0-9]+_EOF_[^\s\"'|]+")
SKIP_LINE = re.compile(r"^\s*(?:(?:EOF|END)::|(?:eof_sentinel|expected_eof)\s*:|改訂\s*v\d|README版\s*[:：])")
SEP = " | "


def tracked_files(root: Path) -> list[str]:
    out = subprocess.check_output(["git", "-C", str(root), "ls-files"], text=True)
    return [f for f in out.splitlines() if f]


def in_scope(path: str) -> bool:
    if not path.endswith(".md") or path.startswith(MUSE):
        return False
    return not any(h in path for h in HISTORICAL) and not DATED.search(path)


def body_start(lines: list[str]) -> int:
    """Index of the first line below the leading YAML front matter."""
    if not lines or lines[0].strip() != "---":
        return 0
    end = next((i for i in range(1, len(lines)) if lines[i].strip() in ("---", "...")), None)
    return 0 if end is None else end + 1


def cited_versions(line: str) -> list[str]:
    if "EOF" not in line and "END" not in line:
        return VERSION.findall(line)
    if not VERSION.search(line):
        return []

    # Both iterators advance left to right. Skip markers ending before this
    # token and exclude it only if its start is inside the remaining marker.
    markers = MARKER_TAIL.finditer(line)
    marker = next(markers, None)
    versions = []
    for token in VERSION.finditer(line):
        while marker and marker.end() <= token.start():
            marker = next(markers, None)
        if marker is None or token.start() < marker.start():
            versions.append(token.group(0))
    return versions


def citations_in(text: str) -> list[tuple[int, list[str], str]]:
    lines = text.split("\n")
    found = []
    in_history = False
    history_level = 0
    start = body_start(lines)
    for n, (line, fenced) in enumerate(mark_fences(lines[start:]), start):
        h = re.match(r"^(#+)\s*(.*)", line) if not fenced and line.startswith("#") else None
        if h:
            level = len(h.group(1))
            if in_history and level <= history_level:
                in_history = False
            if HISTORY_HEADING.search(h.group(2)):
                in_history, history_level = True, level
            continue
        if in_history or "v" not in line or SKIP_LINE.match(line):
            continue
        versions = cited_versions(line)
        if not versions or not DOC_REF.search(line):
            continue
        found.append((n + 1, versions, line.strip()))
    return found


def entry(path: str, versions: list[str], line: str) -> str:
    return f"{path} -> {' '.join(versions)}{SEP}{line}"


def scan(root: Path) -> list[tuple[str, int]]:
    found = []
    for f in tracked_files(root):
        if not in_scope(f):
            continue
        text = (root / f).read_text(encoding="utf-8", errors="replace")
        found.extend((entry(f, versions, line), n) for n, versions, line in citations_in(text))
    return found


def read_baseline(baseline: Path) -> Counter[str]:
    if not baseline.exists():
        return Counter()
    return Counter(l for l in baseline.read_text(encoding="utf-8").splitlines() if l and not l.startswith("#"))


def check(root: Path, baseline: Path) -> list[str]:
    allowed = read_baseline(baseline)
    hits = scan(root)
    found = Counter(e for e, _ in hits)
    where: dict[str, list[int]] = {}
    for e, n in hits:
        where.setdefault(e, []).append(n)
    problems = []
    for e, count in sorted((found - allowed).items()):
        at = ",".join(str(n) for n in where[e])
        message = (f"new-citation: {e.split(SEP, 1)[0]} (line {at}); "
                   f"remove the version number and link to the document instead; do not add it to {baseline.name}")
        problems.extend([message] * count)
    for e, count in sorted((allowed - found).items()):
        message = f"stale-baseline: '{e}' is fixed or gone; delete it from {baseline.name}"
        problems.extend([message] * count)
    return problems


def main() -> int:
    default_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--baseline", type=Path, default=default_root / "tools/version-citations-baseline.txt")
    parser.add_argument("--list", action="store_true", help="print every citation found, as baseline lines")
    args = parser.parse_args()
    if args.list:
        for e in sorted(Counter(e for e, _ in scan(args.root)).elements()):
            print(e)
        return 0
    problems = check(args.root, args.baseline)
    for p in problems:
        print(f"version-citations: {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
