"""Deterministic inventory and lint for agent-facing instruction files.

Judgment, theology, and authority remain in prose. This module only encodes
checks that a compiler, schema, or test can decide without reading the room.
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

SKILL_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
MAX_SKILL_DESCRIPTION = 600


@dataclass(frozen=True)
class DocItem:
    path: str
    bytes: int
    kind: str


@dataclass(frozen=True)
class LintFinding:
    code: str
    path: str
    detail: str
    severity: str = "fail"  # fail | warning


def _size(path: Path) -> int:
    return path.stat().st_size


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Parse a minimal YAML-like frontmatter block without external deps."""
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return {}, text
    lines = text.splitlines(True)
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return {}, text
    meta: dict = {}
    for raw in lines[1:end]:
        line = raw.strip("\n")
        if not line or line.lstrip().startswith("#") or line.strip() == "---":
            continue
        if line.startswith(" ") or line.startswith("\t") or line.startswith("- "):
            # Nested / list values are out of scope for skill discovery fields.
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if value:
            meta[key] = value
    body = "".join(lines[end + 1 :])
    return meta, body


def inventory(repo: Path) -> list[DocItem]:
    """Enumerate agent-oriented unstructured text under a repository root."""
    repo = repo.resolve()
    items: list[DocItem] = []

    def add(path: Path, kind: str) -> None:
        if path.is_file():
            items.append(DocItem(path=str(path.relative_to(repo)).replace("\\", "/"),
                                 bytes=_size(path), kind=kind))

    for name, kind in (("AGENTS.md", "root-kernel"), ("README.md", "root-nav"), ("ARK.md", "root-nav")):
        add(repo / name, kind)

    cursor = repo / ".cursor"
    if cursor.is_dir():
        for path in cursor.rglob("*"):
            if path.is_file() and path.suffix.lower() in {".md", ".mdc", ".jsonc"}:
                add(path, "cursor-rule")

    skills = repo / "skills"
    if skills.is_dir():
        for skill_dir in sorted(skills.iterdir()):
            if not skill_dir.is_dir() or skill_dir.name.startswith("_") or skill_dir.name == "__archives":
                continue
            add(skill_dir / "SKILL.md", "skill-body")
            add(skill_dir / "README.md", "skill-readme")
            for path in skill_dir.rglob("*.md"):
                if path.name in {"SKILL.md", "README.md"}:
                    continue
                if "__archives" in path.parts:
                    continue
                add(path, "skill-reference")

    for path in repo.rglob("INSTRUCTIONS.md"):
        if "__archives" in path.parts:
            continue
        add(path, "project-instructions")

    prompts = repo / "prompts"
    if prompts.is_dir():
        for path in prompts.rglob("*.md"):
            if "__archives" in path.parts:
                continue
            add(path, "prompt")

    for rel, kind in (
        ("task-mode-system/operation.md", "task-mode"),
        ("task-mode-system/validation.md", "task-mode"),
        ("task-mode-system/experience/README.md", "task-mode"),
    ):
        add(repo / rel, kind)

    harness = repo / "harness"
    if harness.is_dir():
        for path in harness.rglob("*.md"):
            add(path, "harness-doc")

    # Deduplicate while preserving order
    seen: set[str] = set()
    unique: list[DocItem] = []
    for item in items:
        if item.path in seen:
            continue
        seen.add(item.path)
        unique.append(item)
    return unique


def summarize(items: list[DocItem]) -> dict:
    by_kind: dict[str, dict] = {}
    for item in items:
        bucket = by_kind.setdefault(item.kind, {"count": 0, "bytes": 0})
        bucket["count"] += 1
        bucket["bytes"] += item.bytes
    return {
        "file_count": len(items),
        "total_bytes": sum(i.bytes for i in items),
        "by_kind": by_kind,
        "items": [asdict(i) for i in items],
    }


def _agents_role_map_links(repo: Path) -> list[LintFinding]:
    agents = repo / "AGENTS.md"
    if not agents.is_file():
        return [LintFinding("agents-missing", "AGENTS.md", "root AGENTS.md is required", "fail")]
    text = agents.read_text(encoding="utf-8")
    # Only check relative markdown links inside the Role Map section when present.
    match = re.search(r"## 1\. Role Map.*?(?=\n## |\Z)", text, flags=re.S)
    target = match.group(0) if match else text
    findings: list[LintFinding] = []
    for href in MARKDOWN_LINK.findall(target):
        if href.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path_part = href.split("#", 1)[0]
        if not path_part:
            continue
        resolved = (agents.parent / path_part).resolve()
        try:
            resolved.relative_to(repo.resolve())
        except ValueError:
            findings.append(LintFinding("role-map-escape", "AGENTS.md", f"link escapes repo: {href}"))
            continue
        if not resolved.exists():
            findings.append(LintFinding("role-map-missing", "AGENTS.md", f"broken role-map link: {href}"))
    return findings


def _skill_findings(repo: Path) -> list[LintFinding]:
    skills = repo / "skills"
    if not skills.is_dir():
        return []
    findings: list[LintFinding] = []
    names: dict[str, str] = {}
    for skill_dir in sorted(skills.iterdir()):
        if not skill_dir.is_dir() or skill_dir.name.startswith("_") or skill_dir.name == "__archives":
            continue
        rel_dir = str(skill_dir.relative_to(repo)).replace("\\", "/")
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            findings.append(LintFinding("skill-missing-body", rel_dir, "SKILL.md required"))
            continue
        text = skill_md.read_text(encoding="utf-8")
        meta, _body = parse_frontmatter(text)
        name = meta.get("name", "")
        description = meta.get("description", "")
        rel = str(skill_md.relative_to(repo)).replace("\\", "/")
        if not name:
            findings.append(LintFinding("skill-name-missing", rel, "frontmatter name is required"))
        elif not SKILL_NAME.match(name):
            findings.append(LintFinding("skill-name-format", rel, f"invalid skill name: {name}"))
        elif name != skill_dir.name and skill_dir.name not in {"map-ark-current-position", "ark-recall-portal"}:
            # Compatibility redirect folders may keep a legacy directory name.
            findings.append(LintFinding(
                "skill-name-mismatch", rel,
                f"frontmatter name {name!r} != directory {skill_dir.name!r}",
                "warning",
            ))
        if name:
            if name in names:
                findings.append(LintFinding(
                    "skill-name-collision", rel,
                    f"duplicate name {name!r} also used by {names[name]}",
                ))
            else:
                names[name] = rel
        if not description:
            findings.append(LintFinding("skill-description-missing", rel, "frontmatter description is required"))
        elif len(description) > MAX_SKILL_DESCRIPTION:
            findings.append(LintFinding(
                "skill-description-long", rel,
                f"description length {len(description)} > {MAX_SKILL_DESCRIPTION}",
                "warning",
            ))
        readme = skill_dir / "README.md"
        if not readme.is_file():
            findings.append(LintFinding("skill-readme-missing", rel_dir, "README.md required for shared skills"))
    return findings


def lint_agent_docs(repo: Path) -> list[LintFinding]:
    repo = repo.resolve()
    findings: list[LintFinding] = []
    findings.extend(_agents_role_map_links(repo))
    findings.extend(_skill_findings(repo))
    agents = repo / "AGENTS.md"
    if agents.is_file():
        text = agents.read_text(encoding="utf-8")
        # Historical patch logs belong in control-center, not the always-applied kernel.
        if text.count("\n") > 400 and text.lower().count("patch") + text.lower().count("_patch:") > 8:
            findings.append(LintFinding(
                "agents-history-bloat", "AGENTS.md",
                "AGENTS.md still carries a long patch/history frontmatter; keep identity only",
                "warning",
            ))
    return findings


def failures(findings: list[LintFinding]) -> list[LintFinding]:
    return [f for f in findings if f.severity == "fail"]


def inventory_json(repo: Path) -> str:
    return json.dumps(summarize(inventory(repo)), ensure_ascii=False, indent=2)
