---
title: "eval-scan ── Eval 汚染スキャナの鏡"
version: v001
canonical_path: "ai/agents/muse/pstack-backup/eval-scan.md"
role: "Mirror of the local eval contamination scanner ~/workspace/tools/eval_scan.py (canonical original stays local). Built in the audit step-2 chain (family F5) on 2026-12-06."
status: "mirror / restore by copying the fenced script back to ~/workspace/tools/eval_scan.py"
created: "2026-12-06"
updated: "2026-12-06"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::PSTACK_BACKUP_EVAL_SCAN::v001"
---

# eval-scan ── Eval 汚染スキャナ

Eval の事前登録（pre-registration）と結果を突き合わせ、事後の汚染を名指しするスキャナの鏡。移植済み Eval プレイブック（上流 v0.15.51）の規律 ── 変数・タスク・採点・除外・昇格しきい値を実行前に凍結し、無改変の control arm と negative-control タスクを置く ── を、我々の Eval 実行（/no-prose のアブレーション等）にも機械検査できる形にしたもの。検査は ── 未登録タスクの採点／採点方式の変更／未登録の除外／negative-control の未実施／しきい値未満での昇格。使い方: `python3 ~/workspace/tools/eval_scan.py <registration.json> <results.json>`。入力形式は docstring が持ち主。フィクスチャは ~/workspace/pstack-port/evaltest/ に6件（クリーン1＋汚染5種）、全件正しく判定 ── なお negative-control は設計上 0 点になるため、しきい値は登録側がその前提で置くこと（フィクスチャ初版が突いた教訓）。

````python
#!/usr/bin/env python3
"""eval_scan.py — contamination scan for Eval runs (audit step 2, family F5).

Usage: python3 ~/workspace/tools/eval_scan.py <registration.json> <results.json>

The ported Eval playbook (upstream v0.15.51) requires the experiment to be
frozen before it runs: tasks, scoring, exclusions and the promotion
threshold are pre-registered; a control arm runs unmodified; negative-
control tasks are included. This scanner compares a run's results against
its registration and names any post-hoc contamination:
  (1) a scored task that was never registered (added after seeing results);
  (2) scoring_used differs from the registered scoring;
  (3) an exclusion applied that was not pre-registered;
  (4) a registered negative-control task missing from the scored set;
  (5) a promotion decision inconsistent with the registered threshold
      (promoted=true while the mean score is below the threshold).
Registration format: {"tasks": [...], "scoring": "...", "exclusions": [...],
  "threshold": <number>, "negative_controls": [...]}
Results format: {"scored": [{"task": id, "score": <number>}, ...],
  "scoring_used": "...", "excluded": [...], "promoted": <bool>}
Exit 0 = CLEAN, 1 = contamination found or input invalid.
"""
import json
import sys


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def scan(reg, res):
    problems = []
    tasks = set(reg.get("tasks", []))
    scored = res.get("scored", [])
    scored_ids = [s.get("task") for s in scored]
    for t in scored_ids:
        if t not in tasks:
            problems.append(f"unregistered task scored: {t}")
    if res.get("scoring_used") != reg.get("scoring"):
        problems.append(
            f"scoring changed: registered {reg.get('scoring')!r}, used {res.get('scoring_used')!r}")
    for e in res.get("excluded", []):
        if e not in set(reg.get("exclusions", [])):
            problems.append(f"unregistered exclusion applied: {e}")
    for nc in reg.get("negative_controls", []):
        if nc not in scored_ids:
            problems.append(f"negative-control task not scored: {nc}")
    threshold = reg.get("threshold")
    if res.get("promoted") and threshold is not None:
        scores = [s.get("score") for s in scored if isinstance(s.get("score"), (int, float))]
        if scores:
            mean = sum(scores) / len(scores)
            if mean < threshold:
                problems.append(
                    f"promotion below threshold: mean {mean:.3f} < {threshold}")
    return problems


def main(argv):
    if len(argv) != 3:
        print("usage: eval_scan.py <registration.json> <results.json>")
        return 1
    try:
        reg = load(argv[1])
        res = load(argv[2])
    except Exception as e:
        print(f"RESULT: UNKNOWN — input unreadable ({e})")
        return 1
    problems = scan(reg, res)
    for p in problems:
        print("CONTAMINATION", p)
    if problems:
        print(f"RESULT: CONTAMINATED ({len(problems)} problem(s))")
        return 1
    print("RESULT: CLEAN (results conform to the pre-registration)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
````

EOF::PSTACK_BACKUP_EVAL_SCAN::v001
