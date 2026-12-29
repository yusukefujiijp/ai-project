#!/usr/bin/env python3
"""Fail when a paste payload's hand-typed character count differs from its text block.

Files that set `payload_character_count` in front matter carry one ```text fence.
The count is Unicode code points of that fence's body, including LF newlines
inside the body, and excluding the fences and the newline that closes the fence.
The prose before the fence must state the same number as N文字. `payload_limit`,
when set, must appear as 上限N or 上限はN in that same prose.

A claim that is already stale is listed in tools/payload-counts-baseline.txt as
`file<TAB>what<TAB>stated number`. A new mismatch fails. A baseline line whose
claim is now correct also fails, so the file only shrinks.

Usage: python3 tools/check_payload_counts.py [--root DIR] [--baseline FILE]
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

FENCE = re.compile(r"```text\n(.*?)\n```", re.S)
COUNT = re.compile(r"^payload_character_count:\s*(\d+)\s*$", re.M)
LIMIT = re.compile(r"^payload_limit:\s*(\d+)\s*$", re.M)


def tracked_markdown(root: Path) -> list[str]:
    out = subprocess.check_output(["git", "-C", str(root), "ls-files", "*.md"], text=True)
    return [f for f in out.splitlines() if f]


def front_and_body(text: str) -> tuple[str, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[4:end], text[end + 5 :]
    return "", text


def stale_payloads(root: Path) -> dict[tuple[str, str, str], str]:
    problems: dict[tuple[str, str, str], str] = {}
    for rel in tracked_markdown(root):
        text = (root / rel).read_text(encoding="utf-8")
        if "payload_character_count:" not in text:
            continue
        front, rest = front_and_body(text)
        stated = COUNT.search(front)
        if not stated:
            continue
        count = stated.group(1)
        fence = FENCE.search(rest)
        if not fence:
            problems[(rel, "fence-missing", "")] = (
                f"{rel}: payload_character_count is {count} but there is no ```text block; "
                "add the paste block or remove the count"
            )
            continue
        actual = len(fence.group(1))
        if int(count) != actual:
            problems[(rel, "payload", count)] = (
                f"{rel}: states {count} characters but the ```text block has {actual}; "
                "change the number or the paste"
            )
        prose = rest[: fence.start()]
        if f"{count}文字" not in prose:
            problems[(rel, "prose", count)] = (
                f"{rel}: payload_character_count is {count} but the prose before the paste "
                f"block does not say {count}文字; state that number there"
            )
        limit = LIMIT.search(front)
        if limit and f"上限{limit.group(1)}" not in prose and f"上限は{limit.group(1)}" not in prose:
            problems[(rel, "limit", limit.group(1))] = (
                f"{rel}: payload_limit is {limit.group(1)} but the prose before the paste "
                f"block does not say 上限{limit.group(1)} or 上限は{limit.group(1)}"
            )
    return problems


def check(root: Path, baseline: Path) -> list[str]:
    lines = baseline.read_text(encoding="utf-8").splitlines() if baseline.exists() else []
    allowed = {tuple(l.split("\t")[:3]) for l in lines if l.strip() and not l.startswith("#")}
    found = stale_payloads(root)
    problems = [msg for key, msg in sorted(found.items()) if key not in allowed]
    problems += [
        f"stale-baseline: {'/'.join(key)} is correct now; delete its line from {baseline.name}"
        for key in sorted(allowed - found.keys())
    ]
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    default_root = Path(__file__).resolve().parents[1]
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--baseline", type=Path, default=default_root / "tools/payload-counts-baseline.txt")
    args = parser.parse_args()
    problems = check(args.root, args.baseline)
    for p in problems:
        print(f"payload-count: {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
