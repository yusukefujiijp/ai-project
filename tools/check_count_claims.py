#!/usr/bin/env python3
"""Fail when a hand-typed count in a live document differs from the count it claims.

Each claim names the document, the sentence that states the number, and the
function that counts the real thing. A stale number is either corrected or the
sentence is rewritten as a pointer to the owner of the count (see
ai/agents/muse/tower/lane/skill-lane/cases/003_question-count-fossil.md).

A claim that is already stale is listed in tools/count-claims-baseline.txt as
`file<TAB>what<TAB>stated number`. A new stale claim fails. A baseline line whose claim
is now correct also fails, so the file only shrinks. f41caf6 (a skill row added, count
left at 49) and 0d67b5a (success-cases +1, CONTROL left at 22) are the past mistakes.

Usage: python3 tools/check_count_claims.py [--root DIR] [--baseline FILE]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

PILLARS = ("feedback", "lessons", "success-cases")
PILLAR_DIR = "ai/agents/muse/references"
LEGACY_GUIDE = "旧版の読取案内"
# A row that no longer types the counts is resolved only if it says, in these words, that
# each .jsonl file owns the counts. A loose mention of .jsonl is not enough.
POINTER = re.compile(r"件数の原本は各\s*`?\.jsonl`?\s*ファイル")


def jsonl_records(path: Path) -> int:
    return sum(1 for line in path.read_text(encoding="utf-8").splitlines() if line.strip())


def hub_skill_counts(section: str) -> tuple[int, int]:
    # A successor row can link both its own files and a legacy guide.
    directories = set()
    legacy = set()
    for row in section.splitlines():
        if not row.startswith("|"):
            continue
        for label, name in re.findall(r"\[([^\]]*)\]\(([\w-]+)/(?:README|SKILL)\.md(?:#[^)]*)?\)", row):
            directories.add(name)
            if label == LEGACY_GUIDE:
                legacy.add(name)
    return len(directories - legacy), len(legacy)


def stale_claims(root: Path) -> dict[tuple[str, str, str], str]:
    problems: dict[tuple[str, str, str], str] = {}

    control = "ai/agents/muse/CONTROL.md"
    row = next(
        (l for l in (root / control).read_text(encoding="utf-8").splitlines() if l.startswith("| 経験の基盤")),
        None,
    )
    claimed = re.search(r"feedback (\d+)／lessons (\d+)／success-cases (\d+)", row or "")
    if not claimed and POINTER.search(row or ""):
        pass
    elif not claimed:
        problems[(control, "sentence-missing", "")] = f"{control}: the 経験の基盤 row states neither 'feedback N／lessons N／success-cases N' nor the pointer '件数の原本は各 .jsonl ファイル'; update tools/check_count_claims.py"
    else:
        for pillar, said in zip(PILLARS, map(int, claimed.groups())):
            actual = jsonl_records(root / PILLAR_DIR / pillar / f"{pillar}.jsonl")
            if said != actual:
                problems[(control, pillar, str(said))] = f"{control}: states {pillar} {said} but {PILLAR_DIR}/{pillar}/{pillar}.jsonl has {actual} records; change the number or replace it with a pointer"

    hub = "skills/README.md"
    text = (root / hub).read_text(encoding="utf-8")
    section = text.partition("## 2. Available skills")[2].split("\n## ", 1)[0]
    stated = re.search(r"掲載する共有Skillは(\d+)件([^。\n]*)", section)
    if not stated:
        problems[(hub, "sentence-missing", "")] = f"{hub}: the '掲載する共有Skillは N件' sentence is gone; update tools/check_count_claims.py"
    else:
        active, legacy = hub_skill_counts(section)
        total = active + legacy
        if int(stated.group(1)) != total:
            problems[(hub, "skills", stated.group(1))] = f"{hub}: states {stated.group(1)} skills but the §2 table links {total}; change the number or replace it with a pointer"
        for label, actual in (("現用", active), (LEGACY_GUIDE, legacy)):
            claim = re.search(rf"{label}(\d+)件", stated.group(2))
            if claim and int(claim.group(1)) != actual:
                problems[(hub, label, claim.group(1))] = (
                    f"{hub}: states {claim.group()} but the §2 table has {label}{actual}件"
                )

    return problems


def check(root: Path, baseline: Path) -> list[str]:
    lines = baseline.read_text(encoding="utf-8").splitlines() if baseline.exists() else []
    allowed = {tuple(l.split("\t")[:3]) for l in lines if l.strip() and not l.startswith("#")}
    found = stale_claims(root)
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
    parser.add_argument("--baseline", type=Path, default=default_root / "tools/count-claims-baseline.txt")
    args = parser.parse_args()
    problems = check(args.root, args.baseline)
    for p in problems:
        print(f"count-claim: {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
