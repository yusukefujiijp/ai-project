#!/usr/bin/env python3
"""Check tracked JSON syntax and daily activity records.

On 2026-12-05, ark-recall-portal/items.json was committed five times in a row
with placeholder text instead of JSON (061161f `PLACEHOLDER_FOR_FULL_UPDATE`,
3654f89 and 6593b84 and 6ee56ea a literal `$(cat /tmp/...)`, 0596771
`FULL_CONTENT_WILL_BE_READ_FROM_SANDBOX`) before 54d1651 restored it. No check
looked at JSON syntax, so each of those commits landed on main.

Rules:
  .json   the whole file must parse as one JSON value
  .jsonl  every non-blank line must parse as one JSON value

All files reject duplicate object keys and nonstandard numeric constants.
Daily records/YYYY/MM/YYYY-MM-DD.jsonl also follow records/README.md §§3, 5.
`__archives/` is frozen record and is not scanned. There is no baseline: every
tracked JSON file on main parses today.

Usage: python3 tools/check_json.py [--root DIR]
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import ChainMap
from collections.abc import Iterable, Iterator, MutableMapping
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

FROZEN = ("__archives/",)
DAILY = re.compile(r"records/[0-9]{4}/[0-9]{2}/[0-9]{4}-[0-9]{2}-[0-9]{2}\.jsonl")
UUID = re.compile(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}")
TOKYO = ZoneInfo("Asia/Tokyo")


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


def parse(text: str) -> object:
    return json.loads(text, object_pairs_hook=no_duplicate_keys, parse_constant=reject_constant)


def nonblank(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def activity_path(stamp: object) -> str | None:
    if not isinstance(stamp, str):
        return None
    try:
        utc = datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ")
        # strptime also accepts unpadded components and lowercase t/z.
        if utc.isoformat() + "Z" != stamp:
            return None
        day = utc.replace(tzinfo=timezone.utc).astimezone(TOKYO).date().isoformat()
    except (ValueError, OverflowError):
        return None
    return f"records/{day[:4]}/{day[5:7]}/{day}.jsonl"


def activity_problems(
    row: object, rel: str, number: int, seen: MutableMapping[str, tuple[str, int]]
) -> list[str]:
    if not isinstance(row, dict):
        return ["expected an activity record object"]

    problems = []
    version = row.get("schema_version")
    if type(version) is not int or version != 1:
        problems.append("schema_version must be the integer 1")
    for field in ("recorded_by", "summary"):
        if not nonblank(row.get(field)):
            problems.append(f"{field} must be a non-empty string")

    expected = activity_path(row.get("recorded_at"))
    if expected is None:
        problems.append("recorded_at must be a valid UTC timestamp (YYYY-MM-DDTHH:mm:ssZ)")
    elif expected != rel:
        problems.append(f"recorded_at belongs in {expected} (Asia/Tokyo)")

    sources = row.get("sources")
    locators = []
    if not isinstance(sources, list) or not sources:
        problems.append("sources must be a non-empty array")
    else:
        for index, source in enumerate(sources):
            if not isinstance(source, dict) or not all(
                nonblank(source.get(field)) for field in ("locator", "supports")
            ):
                problems.append(f"sources[{index}] must have non-empty locator and supports strings")
            else:
                locators.append(source["locator"].strip())

    # Sorted daily paths and append order put existing targets before corrections.
    record_id = row.get("id")
    if "corrects" in row:
        target = row["corrects"]
        if not isinstance(target, str) or not UUID.fullmatch(target):
            problems.append("corrects must be a lowercase UUID")
        elif target == record_id or target not in seen:
            problems.append("corrects must refer to a different, earlier activity record")
        else:
            target_rel, _ = seen[target]
            if target_rel != rel:
                # Accept a filename, path or URL, optionally with a line reference.
                filename = re.escape(Path(target_rel).name)
                if not any(re.search(rf"(^|/){filename}($|[#?:])", loc) for loc in locators):
                    problems.append(f"sources must identify the corrected file {target_rel}")

    if not isinstance(record_id, str) or not UUID.fullmatch(record_id):
        problems.append("id must be a lowercase UUID")
    elif record_id in seen:
        path, line = seen[record_id]
        problems.append(f"duplicate activity id (first seen at {path}:{line})")
    else:
        seen[record_id] = (rel, number)
    return problems


def problems_in(
    rel: str, raw: bytes, seen: dict[str, tuple[str, int]] | None = None
) -> list[str]:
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
    lines = text.removesuffix("\n").split("\n")
    if not DAILY.fullmatch(rel):
        return _jsonl_problems(rel, lines)
    problems = _jsonl_problems(rel, lines, seen if seen is not None else {})
    if text and not text.endswith("\n"):
        problems.insert(0, f"{rel}:{len(lines)}: missing final LF")
    return problems


def _jsonl_problems(
    rel: str, lines: Iterable[str], daily_ids: MutableMapping[str, tuple[str, int]] | None = None
) -> list[str]:
    problems = []
    for number, line in enumerate(lines, 1):
        if daily_ids is not None and "\r" in line:
            problems.append(f"{rel}:{number}: use LF line endings")
        if not line.strip():
            if daily_ids is not None:
                problems.append(f"{rel}:{number}: expected a record, not a blank line")
            continue
        try:
            value = parse(line)
        except ValueError as e:
            problems.append(f"{rel}:{number}: line is not valid JSON ({e}); one JSON value per line")
            continue
        except RecursionError:
            # Even an excessively nested value must not mask a later UTF-8 error.
            for _ in lines:
                pass
            raise
        if daily_ids is not None:
            for issue in activity_problems(value, rel, number, daily_ids):
                problems.append(f"{rel}:{number}: {issue}")
    return problems


def _stream_jsonl(
    rel: str, source: Iterable[bytes], seen: dict[str, tuple[str, int]] | None = None
) -> list[str]:
    offset = 0
    missing_lf = 0

    def lines() -> Iterator[str]:
        nonlocal offset, missing_lf
        for number, raw in enumerate(source, 1):
            # Decode the LF too so a truncated character before it is not mistaken for EOF.
            yield raw.decode("utf-8").removesuffix("\n")
            offset += len(raw)
            if seen is not None and not raw.endswith(b"\n"):
                missing_lf = number
        if seen is not None and not offset:
            yield ""  # An empty daily file counts as one blank record.

    # Same-day corrections can see earlier IDs, but a late UTF-8 error invalidates the day.
    pending = {}
    daily_ids = ChainMap(pending, seen) if seen is not None else None
    try:
        problems = _jsonl_problems(rel, lines(), daily_ids)
    except UnicodeDecodeError as e:
        # As with whole-file decoding, suppress any earlier JSON diagnostics.
        return [f"{rel}: not valid UTF-8 ({e.reason} at byte {offset + e.start})"]
    if seen is not None:
        seen.update(pending)
        if missing_lf:
            problems.insert(0, f"{rel}:{missing_lf}: missing final LF")
    return problems


def check(root: Path) -> list[str]:
    problems: list[str] = []
    seen: dict[str, tuple[str, int]] = {}
    for rel in tracked_json(root):
        path = root / rel
        if rel.endswith(".jsonl"):
            with path.open("rb") as source:
                problems += _stream_jsonl(rel, source, seen if DAILY.fullmatch(rel) else None)
        else:
            problems += problems_in(rel, path.read_bytes(), seen)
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
