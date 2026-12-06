---
title: "proc-check ── 決定ログ完了証拠チェッカーの鏡"
version: v001
canonical_path: "ai/agents/muse/pstack-backup/proc-check.md"
role: "Mirror of the local decision-log completion checker ~/workspace/tools/proc_check.py (canonical original stays local). Built in the audit step-2 chain (family F8) on 2026-12-06."
status: "mirror / restore by copying the fenced script back to ~/workspace/tools/proc_check.py"
created: "2026-12-06"
updated: "2026-12-06"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::PSTACK_BACKUP_PROC_CHECK::v001"
---

# proc-check ── 決定ログの完了証拠チェッカー

Loop の決定ログ（方法 §4 ── 意図／結果／陰性判断の3種の行）を監査し、「検証した範囲を超えて完了を言わない」規律（対応表の行1）を機械化したチェッカーの鏡。検査は ── 輪セクションごとに結果を含む行が在ること／完了主張の行に証拠トークン（7桁以上のハッシュ・4/4 のような分数・件数・MD5）が同行か直後2行以内に随伴すること。意図セクションと地図要素行（目的／柵／push 点／終了条件／停止条件）は計画であり主張ではないので対象外。証拠そのものの真偽は各検証器（check_mirrors 等）の仕事で、本チェッカーは形だけを見る。F8 の5節（各プレイブックの「結果を検証せよ」）の移行先として、家で常時走る手順である決定ログに着地させた ── 縮小の理由と根拠は鎖の決定ログに記録済み。使い方: `python3 ~/workspace/tools/proc_check.py <decision-log.md>`。フィクスチャは ~/workspace/pstack-port/proctest/ に4件（実ログ PASS を含む）、全件正しく判定。

````python
#!/usr/bin/env python3
"""proc_check.py — completion-evidence check for Loop decision logs.

Usage: python3 ~/workspace/tools/proc_check.py <decision-log.md> [...]

Audit step 2, family F8 (procedure-completion). The ported playbooks'
"verify the outcome" prose reduces, for this house, to one constantly
run procedure: the Loop decision log (method §4 — rows of intent /
result / negative judgment). This checker audits such a log for the
discipline of rule-table row 1 (no completion claim beyond what was
verified):
  (1) every wheel section (a heading naming 輪N) contains at least one
      result-bearing line (結果 / 検証 / PASS / MATCH / commit) before
      the next heading of the same or higher level;
  (2) every completion-claim line (完了 / ALL PASS / MATCH / push /
      保存した / 同期した) carries an evidence token on the same line.
      Lines under an 意図 heading and map-element lines (目的 / 柵 /
      push 点 / 終了条件 / 停止条件) are plans, not claims, and are exempt
      or within the next two lines: a hex hash of 7+ characters, a
      fraction like 4/4, a count like 33件, or the word MD5.
It audits the log's form, not the truth of the evidence — re-verifying
the evidence itself is the verifiers' job (check_mirrors, bundle_lint).
Exit 0 = ALL PASS, 1 = any gap.
"""
import re
import sys

WHEEL_RE = re.compile(r"^#{1,4}.*輪\s*\d")
RESULT_RE = re.compile(r"結果|検証|PASS|MATCH|commit")
CLAIM_RE = re.compile(r"完了|ALL PASS|MATCH|push|保存した|同期した")
EVIDENCE_RE = re.compile(r"[0-9a-f]{7,}|\d+\s*/\s*\d+|\d+\s*件|MD5|33=33")


def check(text):
    problems = []
    lines = text.split("\n")
    headings = [i for i, l in enumerate(lines) if l.startswith("#")]
    wheel_heads = [i for i in headings if WHEEL_RE.match(lines[i])]
    for h in wheel_heads:
        end = next((x for x in headings if x > h), len(lines))
        body = lines[h + 1:end]
        if not any(RESULT_RE.search(l) for l in body):
            problems.append(f"line {h + 1}: wheel section has no result-bearing line: {lines[h][:60]}")
    # Claim check: lines under an 意図 heading are the map (prospective by
    # definition in method §4), and map-element lines are plans, not claims.
    intent_ranges = []
    for h in headings:
        if "意図" in lines[h]:
            end = next((x for x in headings if x > h), len(lines))
            intent_ranges.append((h, end))
    def in_intent(i):
        return any(a <= i < b for a, b in intent_ranges)
    MAP_LABEL_RE = re.compile(r"^\s*-\s*(目的|柵|push 点|終了条件|停止条件)\s*:")
    for i, l in enumerate(lines):
        if in_intent(i) or MAP_LABEL_RE.match(l):
            continue
        if CLAIM_RE.search(l):
            window = "\n".join(lines[i:i + 3])
            if not EVIDENCE_RE.search(window):
                problems.append(f"line {i + 1}: completion claim without an evidence token: {l.strip()[:60]}")
    return problems


def main(argv):
    if len(argv) < 2:
        print("usage: proc_check.py <decision-log.md> [...]")
        return 1
    bad = 0
    for path in argv[1:]:
        try:
            text = open(path, encoding="utf-8").read()
        except Exception as e:
            print(f"UNKNOWN {path}: unreadable ({e})")
            bad += 1
            continue
        problems = check(text)
        for p in problems:
            print(f"FAIL {path}: {p}")
        bad += len(problems)
        if not problems:
            print(f"PASS {path}")
    print(f"RESULT: {'ALL PASS' if bad == 0 else f'{bad} problem(s)'}")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
````

EOF::PSTACK_BACKUP_PROC_CHECK::v001
