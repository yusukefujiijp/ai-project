#!/usr/bin/env python3
"""Fail when a live Markdown document restates auto-merge.md §3 conditions.

Single Source of Truth:
  ai/agents/ai-to-ai-communication/conventions/auto-merge.md §3

Other live documents must link to auto-merge.md §3 instead of copying its
condition clauses, because copied clauses silently drift whenever the canonical
rule changes (real past drift: PR #134 / 9a1d6359 on for-outside-ais.md and
cafe966c on ai/agents/muse/auto-merge.md).

Existing copies live in tools/auto-merge-ssot-baseline.txt as:
  file -> rule
A new violation fails. A baseline entry whose violation is gone also fails, so
the baseline only shrinks (one-way ratchet).

Usage:
  python3 tools/check_auto_merge_ssot.py [--root DIR] [--baseline FILE]
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from markdown_fences import mark_fences

CANONICAL = "ai/agents/ai-to-ai-communication/conventions/auto-merge.md"
FROZEN_PREFIXES = ("__archives/", "ark-project/")
DEFAULT_BASELINE = "tools/auto-merge-ssot-baseline.txt"
FIX_HINT = f"link to {CANONICAL} §3 instead of restating the conditions"

RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("md-only", re.compile(r"(?:変更|差分)が.{0,12}\.md.{0,12}(?:だけ|のみ)")),
    ("no-delete", re.compile(r"ファイル(?:の)?削除がな(?:く|い)")),
    (
        "no-structure-change",
        re.compile(r"(?:ワークフロー|workflow)[・/／](?:設定|config)[・/／](?:Skill|スキル|skill).{0,10}(?:構造|変更|触れ)"),
    ),
    ("condition-heading", re.compile(r"(?:マージしてよい条件|自動マージの条件)（[0-9０-９]+つ")),
)


def is_in_scope(rel_path: str) -> bool:
    if rel_path == CANONICAL:
        return False
    if rel_path.startswith(FROZEN_PREFIXES):
        return False
    if "/archive/" in rel_path or rel_path.startswith("archive/"):
        return False
    return rel_path.endswith(".md")


def tracked_markdown_files(root: Path) -> list[str]:
    out = subprocess.check_output(
        ["git", "-C", str(root), "ls-files", "--", "*.md"],
        text=True,
    )
    return [line for line in out.splitlines() if line]


def scan_text(text: str) -> dict[str, int]:
    """Return {rule_name: first_line_number} for violations outside code fences."""
    found: dict[str, int] = {}
    for lineno, (line, in_fence) in enumerate(mark_fences(text.splitlines()), start=1):
        if in_fence:
            continue
        for name, pattern in RULES:
            if name not in found and pattern.search(line):
                found[name] = lineno
    return found


def load_baseline(path: Path) -> set[str]:
    if not path.exists():
        return set()
    entries: set[str] = set()
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        entries.add(line)
    return entries


def check_repo(root: Path, baseline_path: Path, files: list[str] | None = None) -> tuple[list[str], list[str]]:
    """Return (new_violations, stale_baseline_entries)."""
    candidates = tracked_markdown_files(root) if files is None else files
    current: dict[str, int] = {}
    for rel in sorted(candidates):
        if not is_in_scope(rel):
            continue
        full = root / rel
        if not full.is_file():
            continue
        text = full.read_text(encoding="utf-8", errors="replace")
        for rule, lineno in scan_text(text).items():
            current[f"{rel} -> {rule}"] = lineno

    baseline = load_baseline(baseline_path)
    new_violations = [
        f"{key} (line {current[key]}): {FIX_HINT}"
        for key in sorted(current)
        if key not in baseline
    ]
    stale_entries = [
        key for key in sorted(baseline) if key not in current
    ]
    return new_violations, stale_entries


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--baseline", type=Path, default=None)
    args = parser.parse_args(argv)

    root = args.root.resolve()
    baseline_path = args.baseline if args.baseline is not None else root / DEFAULT_BASELINE
    new_violations, stale_entries = check_repo(root, baseline_path)

    for msg in new_violations:
        print(f"auto-merge-ssot: {msg}", file=sys.stderr)
    for key in stale_entries:
        print(
            f"auto-merge-ssot: stale baseline entry (fixed — remove from {DEFAULT_BASELINE}): {key}",
            file=sys.stderr,
        )

    return 1 if (new_violations or stale_entries) else 0


if __name__ == "__main__":
    sys.exit(main())
