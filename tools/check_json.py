#!/usr/bin/env python3
"""Fail when a tracked .json or .jsonl file is not valid JSON.

On 2026-12-05, ark-recall-portal/items.json was committed five times in a row
with placeholder text instead of JSON (061161f `PLACEHOLDER_FOR_FULL_UPDATE`,
3654f89 and 6593b84 and 6ee56ea a literal `$(cat /tmp/...)`, 0596771
`FULL_CONTENT_WILL_BE_READ_FROM_SANDBOX`) before 54d1651 restored it. No check
looked at JSON syntax, so each of those commits landed on main.

Rules:
  .json   the whole file must parse as one JSON value
  .jsonl  every non-blank line must parse as one JSON value

Only syntax is checked (plus duplicate object keys, which JSON readers silently
drop). Schema and required fields belong to each file's own contract.
`__archives/` is frozen record and is not scanned. There is no baseline: every
tracked JSON file on main parses today.

Usage: python3 tools/check_json.py [--root DIR]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

FROZEN = ("__archives/",)


def no_duplicate_keys(pairs: list[tuple[str, object]]) -> dict:
    seen: set[str] = set()
    for key, _ in pairs:
        if key in seen:
            raise ValueError(f"duplicate key {key!r}")
        seen.add(key)
    return dict(pairs)


def tracked_json(root: Path) -> list[str]:
    out = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"], text=True)
    return sorted(
        f
        for f in out.split("\0")
        if f.endswith((".json", ".jsonl")) and not f.startswith(FROZEN)
    )


def reject_constant(token: str) -> None:
    raise ValueError(f"invalid JSON constant {token}")


def parse(text: str) -> None:
    json.loads(text, object_pairs_hook=no_duplicate_keys, parse_constant=reject_constant)


def problems_in(rel: str, raw: bytes) -> list[str]:
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        return [f"{rel}: not valid UTF-8 ({e.reason} at byte {e.start})"]
    if rel.endswith(".json"):
        try:
            parse(text)
        except ValueError as e:
            return [f"{rel}: not valid JSON ({e}); restore the JSON content"]
        return []
    problems = []
    for number, line in enumerate(text.split("\n"), 1):
        if not line.strip():
            continue
        try:
            parse(line)
        except ValueError as e:
            problems.append(f"{rel}:{number}: line is not valid JSON ({e}); one JSON value per line")
    return problems


def check(root: Path) -> list[str]:
    problems: list[str] = []
    for rel in tracked_json(root):
        problems += problems_in(rel, (root / rel).read_bytes())
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    problems = check(args.root)
    for p in problems:
        print(f"json: {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
