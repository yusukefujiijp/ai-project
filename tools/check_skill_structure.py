#!/usr/bin/env python3
"""Fail when a shared skill is added without the pieces every other skill has.

Rules, each checked per skills/<name>/SKILL.md:
  unindexed    no row in the skills/README.md "## 2. Available skills" table links <name>/
  frontmatter  SKILL.md does not open with a front matter block whose `name:` is <name>
  readme       skills/<name>/README.md is missing
  dead-link    a link in the Hub table points at a file that does not exist
  row-mismatch a Hub row links a live README and procedure in different skill folders

The new location .agents/skills/ gets a smaller set (no Hub row, count or README.md
needed). Its names in the baseline and in messages start with ".agents/skills/":
  new-skill-md     a direct child folder (not starting with _) has no SKILL.md
  new-frontmatter  its SKILL.md does not open with a front matter block whose `name:` is the folder name
  new-description  its front matter `description:` is missing, null, empty or whitespace only
  misplaced        a SKILL.md sits anywhere but directly in a non-reserved child folder
                   (inside a _reserved folder, or at any deeper depth)
  name-collision   the name is also a live skill under skills/
Direct child folders starting with _ are reserved and need no SKILL.md.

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
from collections.abc import Iterator
from pathlib import Path


def hub_rows(root: Path) -> list[str]:
    hub = (root / "skills/README.md").read_text(encoding="utf-8")
    section = hub.split("## 2. Available skills", 1)[1].split("\n## ", 1)[0]
    return [r for r in section.splitlines() if r.startswith("| ") and not r.startswith("| Skill |")]


# Consume the label even if the target is missing. Every '[' inside it
# would otherwise retry the same ']' (or search to the end of the row).
HUB_LINK_CANDIDATE = re.compile(r"\[([^\]]*)(?:\]\(([^)\s#]+))?")


def hub_links(row: str) -> Iterator[tuple[str, str]]:
    for match in HUB_LINK_CANDIDATE.finditer(row):
        link = match[2]
        if link is not None:
            yield match[1], link


NEW_ROOT = ".agents/skills"


def front_matter(skill_md: Path) -> str | None:
    head = re.match(r"---\n(.*?)\n---\n", skill_md.read_text(encoding="utf-8"), re.S)
    return head.group(1) if head else None


def description_escape(match: re.Match[str]) -> str:
    """Only the whitespace distinction matters for double-quoted YAML escapes."""
    escape = match.group(1)
    if len(escape) == 1:
        return " " if escape in " \t\ntrnvfN_LP" else escape
    point = int(escape[1:], 16)
    return chr(point) if point <= sys.maxunicode else ""


def has_description(head: str) -> bool:
    """Check the common YAML scalar forms used in skill front matter without a YAML dependency."""
    field = re.search(r"^description:(?=[ \t]|$)", head, re.M)
    if not field:
        return False

    value = ""
    continuation = []
    for index, line in enumerate(head[field.end():].split("\n")):
        if not line.strip():
            continue
        if not value and line.lstrip().startswith("#"):
            continue
        if index and not line.startswith(" "):
            break
        if value:
            continuation.append(line)
        else:
            value = line.strip()

    # A '#' inside quotes or indented block text is part of the description.
    if value.startswith("'"):
        quoted = re.match(r"'((?:''|[^'])*)'", "\n".join([value, *continuation]))
        return bool(quoted and quoted.group(1).strip())
    if value.startswith('"'):
        quoted = re.match(r'"((?:\\.|[^"\\])*)"', "\n".join([value, *continuation]), re.S)
        if not quoted:
            return False
        escapes = r"\\(x[0-9a-fA-F]{2}|u[0-9a-fA-F]{4}|U[0-9a-fA-F]{8}|.)"
        return bool(re.sub(escapes, description_escape, quoted.group(1), flags=re.S).strip())

    value = re.split(r"(?:^|[ \t])#", value, maxsplit=1)[0].strip()
    if re.fullmatch(r"[|>](?:[1-9][+-]?|[+-][1-9]?)?", value):
        indent = int(value.strip("|>+-") or "1")
        return bool(continuation and continuation[0].startswith(" " * indent))
    return value not in ("", "~", "null", "Null", "NULL") or any(
        not line.lstrip().startswith("#") for line in continuation
    )


def new_root_violations(root: Path, old_names: set[str]) -> set[tuple[str, str]]:
    found: set[tuple[str, str]] = set()
    base = root / NEW_ROOT
    for skill_md in sorted(base.glob("**/SKILL.md")):
        if skill_md.parent.parent != base or skill_md.parent.name.startswith("_"):
            found.add(("misplaced", skill_md.relative_to(root).as_posix()))
    for folder in sorted(p for p in base.glob("*") if p.is_dir() and not p.name.startswith("_")):
        name, label = folder.name, f"{NEW_ROOT}/{folder.name}"
        if not (folder / "SKILL.md").exists():
            found.add(("new-skill-md", label))
            continue
        head = front_matter(folder / "SKILL.md")
        declared = re.search(r"^name:\s*[\"']?([^\"'\n]+)", head, re.M) if head else None
        if not declared or declared.group(1).strip() != name:
            found.add(("new-frontmatter", label))
        if not head or not has_description(head):
            found.add(("new-description", label))
        if name in old_names:
            found.add(("name-collision", label))
    return found


def violations(root: Path) -> set[tuple[str, str]]:
    found: set[tuple[str, str]] = set()
    indexed = set()
    for row in hub_rows(root):
        readmes, procedures = set(), set()
        for label, link in hub_links(row):
            if not link.startswith(("http", "/")) and not (root / "skills" / link).exists():
                found.add(("dead-link", link))
            # Only direct children of skills/ participate, never a separate Pilot.
            target = re.fullmatch(r"(?:\./)?([\w-]+)/(README|SKILL)\.md", link)
            if not target:
                continue
            name, kind = target.groups()
            indexed.add(name)
            if kind == "SKILL":
                procedures.add(name)
            elif label != "旧版の読取案内":
                readmes.add(name)
        if readmes and procedures and len(readmes | procedures) > 1:
            targets = [f"{name}/README.md" for name in sorted(readmes)]
            targets.extend(f"{name}/SKILL.md" for name in sorted(procedures))
            found.add(("row-mismatch", ", ".join(targets)))

    old_names: set[str] = set()
    for skill_md in sorted((root / "skills").glob("*/SKILL.md")):
        name = skill_md.parent.name
        if not name.startswith("_"):
            old_names.add(name)
        if name not in indexed:
            found.add(("unindexed", name))
        head = front_matter(skill_md)
        declared = re.search(r"^name:\s*[\"']?([^\"'\n]+)", head, re.M) if head else None
        if not declared or declared.group(1).strip() != name:
            found.add(("frontmatter", name))
        if not (skill_md.parent / "README.md").exists():
            found.add(("readme", name))
    return found | new_root_violations(root, old_names)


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
    "row-mismatch": "skills/README.md §2 links {0} in one row; use the same skill folder for README.md and SKILL.md",
    "new-skill-md": "add {0}/SKILL.md, or rename the folder to start with _ if it is a reserved folder",
    "new-frontmatter": "start {0}/SKILL.md with a front matter block whose `name:` is the folder name",
    "new-description": "give {0}/SKILL.md a non-empty `description:` in its front matter",
    "misplaced": "{0} is in the wrong place; a SKILL.md belongs directly in a non-reserved folder of .agents/skills/",
    "name-collision": "{0} has the same name as a live skill under skills/; rename one of them",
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
