#!/usr/bin/env python3
"""Fail when a shared skill is added without the pieces every other skill has.

Rules, each checked per skills/<name>/SKILL.md:
  unindexed    no row in the skills/README.md "## 2. Available skills" table links <name>/
  frontmatter  SKILL.md does not open with a front matter block whose `name:` is <name>
  readme       skills/<name>/README.md is missing
  dead-link    a link in the Hub table points at a file that does not exist

Existing violations live in tools/skill-structure-baseline.txt, one per line:
    rule<TAB>name<TAB>reason
A new violation fails. A baseline line whose violation is gone also fails, so the
file only shrinks. History this catches: 1cbc0a1 (decision-answers added, indexed
later by 97566b5), d793c9d, 7a1d514, 2338314, 0131f5a (still unindexed).

Usage: python3 tools/check_skill_structure.py [--root DIR] [--baseline FILE]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def hub_rows(root: Path) -> list[str]:
    hub = (root / "skills/README.md").read_text(encoding="utf-8")
    section = hub.split("## 2. Available skills", 1)[1].split("\n## ", 1)[0]
    return [r for r in section.splitlines() if r.startswith("| ") and not r.startswith("| Skill")]


def violations(root: Path) -> set[tuple[str, str]]:
    found: set[tuple[str, str]] = set()
    rows = hub_rows(root)
    indexed = {m for r in rows for m in re.findall(r"\]\(([\w-]+)/(?:README|SKILL)\.md", r)}
    for link in {m for r in rows for m in re.findall(r"\]\(([^)\s#]+)", r)}:
        if not link.startswith(("http", "/")) and not (root / "skills" / link).exists():
            found.add(("dead-link", link))
    for skill_md in sorted((root / "skills").glob("*/SKILL.md")):
        name = skill_md.parent.name
        if name not in indexed:
            found.add(("unindexed", name))
        head = re.match(r"---\n(.*?)\n---\n", skill_md.read_text(encoding="utf-8"), re.S)
        declared = re.search(r"^name:\s*[\"']?([^\"'\n]+)", head.group(1), re.M) if head else None
        if not declared or declared.group(1).strip() != name:
            found.add(("frontmatter", name))
        if not (skill_md.parent / "README.md").exists():
            found.add(("readme", name))
    return found


def load_baseline(path: Path) -> dict[tuple[str, str], str]:
    entries = {}
    for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        if line.strip() and not line.startswith("#"):
            rule, name, reason = line.split("\t", 2)
            entries[(rule, name)] = reason
    return entries


FIXES = {
    "unindexed": "add a row for skills/{0}/ to the skills/README.md §2 table (and update the count sentence)",
    "frontmatter": "start skills/{0}/SKILL.md with a front matter block containing `name: {0}`",
    "readme": "add skills/{0}/README.md",
    "dead-link": "skills/README.md links {0}, which does not exist; fix or remove the row",
}


def check(root: Path, baseline: Path) -> list[str]:
    allowed = load_baseline(baseline)
    found = violations(root)
    problems = [f"{rule}: {FIXES[rule].format(name)}" for rule, name in sorted(found - allowed.keys())]
    problems += [
        f"stale-baseline: {rule} {name} no longer applies; delete its line from {baseline.name}"
        for rule, name in sorted(allowed.keys() - found)
    ]
    return problems


def main() -> int:
    default_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--baseline", type=Path, default=default_root / "tools/skill-structure-baseline.txt")
    args = parser.parse_args()
    problems = check(args.root, args.baseline)
    for p in problems:
        print(f"skill-structure: {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
