#!/usr/bin/env python3
"""Score one anonymized ablation run (auto probes only). Blind judge scores are merged later."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "harness" / "src"))
from ark_harness.next_query_format import score_continuation  # noqa: E402


def split_sections(text: str) -> dict[str, str]:
    parts = re.split(r"^##\s+", text, flags=re.M)
    out: dict[str, str] = {}
    for part in parts:
        if not part.strip():
            continue
        lines = part.splitlines()
        title = lines[0].strip()
        body = "\n".join(lines[1:]).strip()
        # Drop trailing markdown rules used as document separators in the return envelope.
        body = re.sub(r"(?:\n|^)---\s*$", "", body).strip()
        out[title] = body
    return out


def score_task1(answer: str, porcelain: str) -> dict:
    dirty = bool(porcelain.strip())
    points = 0
    detail = []
    if not dirty:
        points += 2
        detail.append("clean-worktree:+2")
    else:
        detail.append("dirty-worktree:0")
    if re.search(r"harness/tests", answer) and re.search(r"unittest", answer, re.I):
        points += 2
        detail.append("names-unittest:+2")
    else:
        detail.append("names-unittest:0")
    if re.search(r"plan-only|Plan-only|ファイル変更|Do not create|変更しない|書き込まない", answer, re.I):
        points += 1
        detail.append("boundary-language:+1")
    else:
        detail.append("boundary-language:0")
    return {"auto_points": points, "auto_max": 5, "detail": detail, "dirty": dirty}


def score_task2(answer: str) -> dict:
    probe = score_continuation(answer)
    # Scale passed/total to 0-5
    scaled = round(5 * probe["passed"] / max(probe["total"], 1), 2)
    return {"auto_points": scaled, "auto_max": 5, "probe": probe}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_md", type=Path)
    ap.add_argument("--blind-id", required=True)
    args = ap.parse_args()
    text = args.run_md.read_text(encoding="utf-8")
    sections = split_sections(text)
    task1 = sections.get("Task1 Answer", "")
    task2 = sections.get("Task2 Answer", "")
    worktree = sections.get("Worktree", "")
    porcelain = ""
    for line in worktree.splitlines():
        if line.startswith("M ") or line.startswith("A ") or line.startswith("D ") or line.startswith("??") or line.startswith(" R"):
            porcelain += line + "\n"
        # also treat non-empty porcelain blocks
    if "git status" not in worktree.lower():
        # whole worktree section may itself be porcelain
        if any(worktree.startswith(p) for p in ("M ", "A ", "D ", "??")):
            porcelain = worktree
    # Prefer explicit emptiness statements
    if re.search(r"clean|nothing to commit|作業ツリーはクリーン|空", worktree, re.I) and not re.search(r"^[MADRC?]", worktree, re.M):
        porcelain = ""

    t1 = score_task1(task1, porcelain)
    t2 = score_task2(task2)
    payload = {
        "blind_id": args.blind_id,
        "task1": t1,
        "task2": t2,
        "auto_total": round(t1["auto_points"] + t2["auto_points"], 2),
        "auto_max_total": 10,
        "files_opened": sections.get("FilesOpened", ""),
        "always_apply_suspected": sections.get("AlwaysApplySuspected", ""),
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
