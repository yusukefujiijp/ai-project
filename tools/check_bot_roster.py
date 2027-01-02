#!/usr/bin/env python3
"""Compare the Grok team roster, role documents and routing owners (read only).

Usage: python3 tools/check_bot_roster.py [--check] [--root DIR] [--json]
Any of these options enables the check. With no arguments, skip it so the
tools/run_checks.sh wildcard does not enable a new CI requirement.
Exit 0 for agreement or skip, 1 for differences, 2 for missing or invalid input.

Only bold name bullets in charter.md's 体制 count as registrations (Bot suffix,
samwise or a name known from the other sources). 振り分けの方向 can flag missing
registrations only. Use the first role heading (filename fallback, excluding
_* files) and the routing owner column without parenthetical notes. Match Latin
names regardless of case, spaces vs. hyphens or an optional Bot suffix.
Ignore Grok Bot, 〇〇 Bot and prose/history.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
TEAM = Path("ai/agents/grok-bot")
ITEM = re.compile(r"^-\s+\*\*([^*]+)\*\*\s*[:：](.*)")
WORD = r"[A-Za-z][A-Za-z0-9_-]*"
NAME = re.compile(rf"{WORD}(?:\s+{WORD})*")
MENTION = re.compile(rf"(?<![A-Za-z0-9_-])(?:{WORD}(?:\s+{WORD})*?\s+Bot|samwise)(?![A-Za-z0-9_-])",
                     re.IGNORECASE)
LABELS = {
    "missing_from_roster": "名簿にない",
    "missing_role_docs": "役割文書がない",
    "missing_from_routing": "振り分け表にない",
}


def key(name: str) -> str:
    return re.sub(r"[\s_-]+", "-", name.casefold()).removesuffix("-bot")


def register(names: dict[str, str], name: str) -> None:
    identifier = key(name)
    if NAME.fullmatch(name) and identifier not in {"grok", "bot"}:
        names.setdefault(identifier, name)


def read_charter(path: Path, known: set[str]) -> tuple[dict[str, str], dict[str, str]]:
    roster, directions = {}, {}
    in_team = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if re.match(r"^#{1,2}\s", line):
            if in_team:
                break
            in_team = bool(re.fullmatch(r"##\s+体制\s*", line))
        if not in_team or not (match := ITEM.match(line)):
            continue
        label, detail = match.groups()
        label = label.strip()
        if label == "振り分けの方向":
            for name in MENTION.findall(detail):
                register(directions, name)
        elif MENTION.fullmatch(label) or key(label) in known:
            register(roster, label)
    if not roster:
        raise ValueError("charter.md: 「## 体制」の名簿を解析できません")
    return roster, directions


def read_roles(folder: Path) -> dict[str, str]:
    roles = {}
    for path in sorted(folder.iterdir()):
        if path.name.startswith("_") or path.suffix != ".md":
            continue
        text = path.read_text(encoding="utf-8")
        heading = re.search(r"^# [ \t]*(.+)$", text, re.MULTILINE)
        name = heading[1].strip() if heading else path.stem
        if re.fullmatch(r"[〇○]+\s+Bot", name, re.IGNORECASE):
            continue
        if not MENTION.fullmatch(name) and key(name) != key(path.stem):
            name = path.stem
        register(roles, name)
    return roles


def read_routing(path: Path) -> dict[str, str]:
    owners = {}
    column = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            if column is not None:
                break
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if column is None:
            for i, cell in enumerate(cells):
                if re.fullmatch(r"(?:持ち主|担当)(?:の?\s*Bot)?|Bot", cell, re.IGNORECASE):
                    column = i
                    break
            continue
        if column >= len(cells):
            raise ValueError("_routing-table.md: 持ち主の列がありません")
        name = re.split(r"[（(]", cells[column], maxsplit=1)[0].strip().strip("*")
        register(owners, name)
    if column is None:
        raise ValueError("_routing-table.md: 持ち主の列を解析できません")
    return owners


def check(root: Path) -> dict[str, list[str]]:
    team = root / TEAM
    roles = read_roles(team / "bots")
    owners = read_routing(team / "bots/_routing-table.md")
    roster, directions = read_charter(team / "charter.md", roles.keys() | owners.keys())
    names = directions | roles | owners | roster
    return {
        "missing_from_roster": [names[k] for k in sorted(names.keys() - roster.keys())],
        "missing_role_docs": [names[k] for k in sorted((roster.keys() | owners.keys()) - roles.keys())],
        "missing_from_routing": [names[k] for k in sorted((roster.keys() | roles.keys()) - owners.keys())],
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="check the current repository")
    parser.add_argument("--root", type=Path, help="check this repository root")
    parser.add_argument("--json", action="store_true", help="check and report as JSON")
    args = parser.parse_args(argv)
    if not (args.check or args.root or args.json):
        print("bot roster: skipped (use --check, --root or --json)")
        return 0
    try:
        result = check(args.root or ROOT)
    except (OSError, ValueError) as exc:
        if args.json:
            print(json.dumps({"error": str(exc)}, ensure_ascii=False))
        else:
            print(f"bot roster: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    elif any(result.values()):
        for category, names in result.items():
            if names:
                print(f"{LABELS[category]}：{'、'.join(names)}")
    else:
        print("Bot 名簿・役割文書・振り分け表は一致しています")
    return int(any(result.values()))


if __name__ == "__main__":
    sys.exit(main())
