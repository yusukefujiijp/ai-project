#!/usr/bin/env python3
"""Fail when a live Markdown file links to a repository path that does not exist.

Moves (d64f50a board/ -> ai/agents/ai-to-ai-communication/board/, c11cb38 DESIGN-LAW
-> herd-lane/) left links behind that still do not resolve. Inline links only; fenced
code, inline code, URLs and #anchors are skipped. `__archives/` and `ark-project/` are
frozen records and are not scanned.

Existing breaks live in tools/markdown-links-baseline.txt as `file -> target`. A new
break fails. A baseline line that now resolves also fails, so the file only shrinks.
A dead relative link under ai/agents/muse/pstack-backup/ is a VERBATIM port whose
upstream path does not exist here: rewrite it to the in-repo mirror or an absolute
upstream URL, and do not add it to the baseline.

Usage: python3 tools/check_markdown_links.py [--root DIR] [--baseline FILE]
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import urllib.parse
from collections.abc import Iterator
from itertools import chain
from pathlib import Path

if __package__:
    from .markdown_fences import mark_fences
else:
    from markdown_fences import mark_fences

FROZEN = ("__archives/", "ark-project/")
PORT_DIR = "ai/agents/muse/pstack-backup/"
BULK_READ_LIMIT = 256 * 1024
CHUNK_CHARS = 64 * 1024
INLINE_CODE = re.compile(r"`[^`\n]*`")
# Match the literal "[" first so the regex engine can skip prose in bulk.
# At this point the two-character lookbehind excludes image openers "![".
LINK = re.compile(r"\[(?<!!\[)[^\]\n]*\]\(([^)\s]+)\)")


def tracked_files(root: Path) -> list[str]:
    out = subprocess.check_output(["git", "-C", str(root), "ls-files"], text=True)
    return [f for f in out.splitlines() if f]


def link_targets(path: Path) -> Iterator[str]:
    with path.open(encoding="utf-8", errors="replace") as source:
        if os.fstat(source.fileno()).st_size > BULK_READ_LIMIT:
            # Whole lines keep link matches intact across chunks. Once a fence
            # is possible, track its state in one iterator through EOF.
            while text := source.read(CHUNK_CHARS):
                if not text.endswith("\n"):
                    text += source.readline()
                if "```" in text or "~~~" in text:
                    for line, fenced in mark_fences(chain(text.split("\n"), source)):
                        if not fenced and "[" in line:
                            yield from LINK.findall(INLINE_CODE.sub("", line))
                    return
                if "[" in text:
                    yield from LINK.findall(INLINE_CODE.sub("", text))
            return
        text = source.read()
    if "[" not in text:
        return
    if "```" in text or "~~~" in text:
        text = "\n".join(
            line for line, fenced in mark_fences(text.split("\n")) if not fenced and "[" in line
        )
    yield from LINK.findall(INLINE_CODE.sub("", text))


def broken_links(root: Path) -> set[str]:
    files = tracked_files(root)
    known = set(files)
    for f in files:
        parent = os.path.dirname(f)
        while parent and parent not in known:
            known.add(parent)
            parent = os.path.dirname(parent)
    broken = set()
    for f in files:
        if not f.endswith(".md") or f.startswith(FROZEN):
            continue
        directory = os.path.dirname(f)
        for target in link_targets(root / f):
            if target.startswith(("http:", "https:", "mailto:", "tel:", "#")):
                continue
            # Strip literal suffixes before decoding escaped filename characters.
            path = urllib.parse.unquote(target.partition("#")[0].partition("?")[0])
            if not path:
                continue
            resolved = path[1:] if path.startswith("/") else os.path.normpath(os.path.join(directory, path))
            if resolved.rstrip("/") not in known:
                broken.add(f"{f} -> {target}")
    return broken


def dead_link_message(item: str) -> str:
    path = item.split(" -> ", 1)[0]
    if path.startswith(PORT_DIR):
        return (
            f"dead-link: {item}; VERBATIM port: rewrite this relative link to the "
            "in-repo mirror path or an absolute upstream URL. Do not add it to the baseline"
        )
    return f"dead-link: {item}; point it at the file's current path"


def check(root: Path, baseline: Path) -> list[str]:
    allowed = {l for l in baseline.read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")} if baseline.exists() else set()
    found = broken_links(root)
    problems = [dead_link_message(b) for b in sorted(found - allowed)]
    problems += [f"stale-baseline: '{b}' now resolves or is gone; delete it from {baseline.name}" for b in sorted(allowed - found)]
    return problems


def main() -> int:
    default_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--baseline", type=Path, default=default_root / "tools/markdown-links-baseline.txt")
    args = parser.parse_args()
    problems = check(args.root, args.baseline)
    for p in problems:
        print(f"markdown-links: {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
