#!/usr/bin/env python3
"""Fail when a paste payload's character count is stale or exceeds its limit.

Files that set `payload_character_count` in front matter carry one ```text fence.
The count is Unicode code points of that fence's body, including LF newlines
inside the body, and excluding the fences and the newline that closes the fence.
The prose before the fence must state the same number as N文字. `payload_limit`,
when set, must appear as 上限N or 上限はN in that same prose and must be at
least the measured length of the block.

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

READ_CHARS = 64 * 1024
FENCE_OPEN = "```text\n"
COUNT = re.compile(r"^payload_character_count:\s*(\d+)\s*$", re.M)
LIMIT = re.compile(r"^payload_limit:\s*(\d+)\s*$", re.M)
# A limit ending in 文字 is not a second statement of the payload length.
PROSE_COUNT = re.compile(r"(?<!上限)(?<!上限は)(?<!\d)(\d+)文字")
PROSE_LIMIT = re.compile(r"上限は?(\d+)(?!\d)")


def tracked_markdown(root: Path) -> list[str]:
    out = subprocess.check_output(["git", "-C", str(root), "ls-files", "*.md"], text=True)
    return [f for f in out.splitlines() if f]


def front_and_body(text: str) -> tuple[str, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[4:end], text[end + 5 :]
    return "", text


def first_payload(text: str) -> tuple[int, int] | None:
    """Return the opening fence offset and body length without copying the body."""
    start = text.find(FENCE_OPEN)
    if start == -1:
        return None
    body_start = start + len(FENCE_OPEN)
    end = text.find("\n```", body_start)
    if end == -1:
        return None
    return start, end - body_start


def read_payload_text(path: Path) -> str:
    """Keep only the prefix when later text cannot affect the first payload."""
    with path.open(encoding="utf-8") as source:
        prefix = source.read(READ_CHARS)
        if len(prefix) < READ_CHARS:
            return prefix
        if prefix.startswith("---\n"):
            front, rest = front_and_body(prefix)
            # A missing closing delimiter or text fence may fall beyond the prefix.
            if rest == prefix or (COUNT.search(front) and first_payload(rest) is None):
                return prefix + source.read()

        # Still reject invalid UTF-8 anywhere, even in a long, unrelated appendix.
        while source.read(READ_CHARS):
            pass
        return prefix


def stale_payloads(root: Path) -> dict[tuple[str, str, str], str]:
    problems: dict[tuple[str, str, str], str] = {}
    for rel in tracked_markdown(root):
        text = read_payload_text(root / rel)
        if "payload_character_count:" not in text:
            continue
        front, rest = front_and_body(text)
        stated = COUNT.search(front)
        if not stated:
            continue
        count = stated.group(1)
        payload = first_payload(rest)
        if payload is None:
            problems[(rel, "fence-missing", "")] = (
                f"{rel}: payload_character_count is {count} but there is no ```text block; "
                "add the paste block or remove the count"
            )
            continue
        fence_start, actual = payload
        if int(count) != actual:
            problems[(rel, "payload", count)] = (
                f"{rel}: states {count} characters but the ```text block has {actual}; "
                "change the number or the paste"
            )
        prose = rest[:fence_start]
        if count not in PROSE_COUNT.findall(prose):
            problems[(rel, "prose", count)] = (
                f"{rel}: payload_character_count is {count} but the prose before the paste "
                f"block does not say {count}文字; state that number there"
            )
        declared_limit = LIMIT.search(front)
        if not declared_limit:
            continue
        limit = declared_limit.group(1)
        if actual > int(limit):
            problems[(rel, "over-limit", limit)] = (
                f"{rel}: the ```text block has {actual} characters, which exceeds payload_limit {limit}"
            )
        if limit not in PROSE_LIMIT.findall(prose):
            problems[(rel, "limit", limit)] = (
                f"{rel}: payload_limit is {limit} but the prose before the paste "
                f"block does not say 上限{limit} or 上限は{limit}"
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
