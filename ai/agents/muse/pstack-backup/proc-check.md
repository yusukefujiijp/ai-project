---
title: "proc-check ── 決定ログ完了証拠チェッカーの鏡"
version: v002
canonical_path: "ai/agents/muse/pstack-backup/proc-check.md"
role: "Mirror of the local decision-log completion checker ~/workspace/tools/proc_check.py (canonical original stays local). Built in the audit step-2 chain (family F8) on 2026-12-06; the script was then audited to production over 23 /interrogate rounds the same night."
status: "mirror / restore by copying the fenced script back to ~/workspace/tools/proc_check.py"
created: "2026-12-06"
updated: "2026-12-06"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::PSTACK_BACKUP_PROC_CHECK::v002"
---

# proc-check ── 決定ログの完了証拠チェッカー

Loop の決定ログ（方法 §4 ── 意図／結果／陰性判断の3種の行）を監査し、「検証した範囲を超えて完了を言わない」規律（対応表の行1）を機械化したチェッカーの鏡。検査は ── 輪セクションごとに結果を含む行が在ること／完了主張の行に証拠トークン（7桁以上のハッシュ・4/4 のような分数・件数・MD5）が同行か直後2行以内に随伴すること。意図セクションと地図要素行（目的／柵／push 点／終了条件／停止条件）は計画であり主張ではないので対象外。証拠そのものの真偽は各検証器（check_mirrors 等）の仕事で、本チェッカーは形だけを見る。F8 の5節（各プレイブックの「結果を検証せよ」）の移行先として、家で常時走る手順である決定ログに着地させた ── 縮小の理由と根拠は鎖の決定ログに記録済み。使い方: `python3 ~/workspace/tools/proc_check.py <decision-log.md>`。

監査の完走（2026-12-06 夜）: 初版は鎖の終了時照合で自身に所見3件を出し、検証器変更の発動条件により修正そのものが /interrogate を受けた ── 攻撃ラウンド全23件、フィクスチャは 4 件から 88 件へ成長し、第23ラウンドで production-safe の判定。確定した形の規則 ── 主張の評価は節 （文節） 単位で、二次述語（見送り・否定形）は が で閉じた独立の言明を殺さない／括弧の補足は主張にも証拠にも数えない（入れ子も補足のまま）／陰性判断の行（番号・修飾・複合行・自己宣言の形を含む）は判断の記録であって結果ではなく、他行の証拠にもならない／範囲の断片（対象は・対象：等＋件数）は範囲の注記であって測定ではない。宣言済みの残余 ── 日付の無い N/N は分数として数える／完了複合語の名詞用法は loud に誤検出しうる／証拠の真偽と帰属は形の検査の外／ stated rules を超える日本語のスコープ構文は定義上の残余。フィクスチャは ~/workspace/pstack-port/proctest/ に88件、実ログ（監査ステップ2の鎖の決定ログ）は ALL PASS。監査の全記録は pstack-lane の artifacts に保存された proc-check-fix 報告（interrogate-proc-check-fix_2026-12-06 ── 本版と同一の束で保存）に在る。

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
RESULT_RE = re.compile(r"結果|検証|完了|PASS|MATCH|commit")
# "push" claims only in an inflected form (push した/済/し/を実行/
# 完了/も済) — the bare noun is the deferral's object in
# "push は見送った" and the label in "push 点" (fix-audit r7 regression).
CLAIM_RE = re.compile(r"完了|ALL PASS|MATCH|push\s*(?:した|済|し(?!ない)|を実行|完了|も済)|push\s*点\s*\d|保存した|同期した")
# Only the two full tool names are stripped before claim matching
# （手順完了チェッカー, 完了証拠チェッカー — this checker's own family
# names). Inflected 完了 forms are claims wherever they appear; a bare
# noun use (完了監査の手順を参照) may false-positive — loud and cheap,
# declared as a residual rather than an evasion hole (fix-audit r2 #8).
COMPOUND_RE = re.compile(r"手順完了チェッカー|完了証拠チェッカー")
# A fraction is 1-3 digits on both sides with NO spaces around the
# slash, not part of a longer digit or slash sequence — dates, compact
# (2026/12/06) or spaced (2026 / 12 / 06), are not fractions (fix-audit
# r1 #4, r2 #9). An equality (1=1) is not evidence; counts carry a unit.
# A hash token must contain at least one a-f letter — the 8 digits of a
# date inside a house decision ID (Decision-tower-20261206-1) are not a
# hash (fix-audit r3 #8).
EVIDENCE_RE = re.compile(r"(?=[0-9a-f]*[a-f])[0-9a-f]{7,}|(?<![\d/])\d{1,3}/\d{1,3}(?![\d/])|\d+\s*(件|項目|行|本|鏡)|MD5")
# A segment in a date context does not lend fraction evidence.
DATE_CTX_RE = re.compile(r"日付|作業日|\d{4}年|\d{1,2}月\d{1,2}日")
# Plan markers disqualify a SEGMENT as result or evidence: a planned
# count is not a result. The markers name intentions （する予定), not
# the word 予定 itself — 予定どおり (as planned) is a result phrase
# (fix-audit r1 #2/#5, r2 #7/#11).
PLAN_RE = re.compile(r"する予定|実施予定|明日|これから|つもり|来週|今後")
# Negated result keywords are an explicit absence, not a result —
# and never lend evidence either (fix-audit r3 #5).
NEG_RE = re.compile(r"未記入|未実施|未検証|未完了|まだない|結果はまだ|していない|しなかった|できていない|行っていない")
# A deferral record （見送った/しない) is a decision NOT to act, not a
# completion claim (fix-audit r3 #9).
# Deferral markers. Bare しない/しなかった are NOT here: they are
# the negation of the action itself （完了しない), already handled by
# the non-claim inflections — as deferral markers they ate the
# negation and revived the claim (fix-audit r9 #4).
DEFER_RE = re.compile(r"見送|せず|保留")
# A segment that opens as a condition statement （終了条件は… etc.) is
# plan text in prose form (fix-audit r3 #2).
COND_START_RE = re.compile(r"^(目的|柵|終了条件|停止条件)\s*[:：は]")
# Map-element lines are plans (method §4 grammar); they never lend
# evidence to a neighbouring claim (fix-audit r2 #5).
MAP_LABEL_RE = re.compile(r"^\s*-\s*(目的|柵|push 点|終了条件|停止条件)\s*[:：]")


def split_outside_parens(text, seps):
    """Split on separator characters that are not inside a
    parenthetical aside — an aside's own 、 or 。 never creates a
    clause （対象、7項目） (fix-audit r13 #1)."""
    parts, depth, cur = [], 0, ""
    for ch in text:
        if ch in "（(":
            depth += 1
        elif ch in "）)":
            depth = max(0, depth - 1)
        if depth == 0 and ch in seps:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    parts.append(cur)
    return [x for x in parts if x.strip()]


def segments(line):
    # The bullet marker is structure, not text: strip it before
    # splitting, or the first clause of every bullet escapes the
    # anchored matchers (fix-audit r6 #2).
    line = re.sub(r"^\s*-\s*", "", line)
    return split_outside_parens(line, "。")


def eval_segments(line):
    """Segments for evaluation: on a map-labelled line （目的:/柵:/
    push 点：/終了条件：/停止条件：), the first segment IS the map
    element and is dropped; later segments are live text
    (fix-audit r6 #1). A NUMBERED push-point row (push 点2:) is a
    result record in this house's grammar, not a map element — it
    stays live and is itself a claim form (fix-audit r8 #1)."""
    segs = segments(line)
    if segs and MAP_LABEL_RE.match(line) and not re.match(r"^\s*-\s*push\s*点\s*\d", line):
        return segs[1:]
    return segs


def clauses(seg):
    return split_outside_parens(seg, "、")


def strip_date_fractions(seg):
    # Only the fraction adjacent to an explicit date marker （作業日
    # 12/06) is stripped; other fractions in the clause are genuine
    # counts and survive (fix-audit r5 #6).
    return re.sub(r"(?:日付|作業日)\s*[:：は]?\s*\d{1,3}/\d{1,3}", "", seg)


# A secondary predicate — a deferral or a negation form — attached
# to a different action after が does not kill the preceding
# assertion; a secondary predicate attached to the clause's own
# verb does (fix-audit r11 #1, r12 #1).
# Built from the DEFER and NEG patterns — one owner; two hand-kept
# lists drifted once already （できていない missing, fix-audit r13 #2).
# … plus the bare non-performance form しない, which has no other
# owner since it left DEFER (fix-audit r15 #3): liveness decides,
# so 完了しない still dies as a whole clause (no boundary が).
SECONDARY_RE = re.compile(DEFER_RE.pattern + "|" + NEG_RE.pattern + "|しない")


def mask_parens(text):
    """Blank the contents of parenthetical asides (depth-aware, so
    nested asides stay asides), keeping the paren characters and
    every position (fix-audit r15 #1)."""
    out, depth = [], 0
    for ch in text:
        if ch in "（(":
            depth += 1
            out.append(ch)
        elif ch in "）)":
            depth = max(0, depth - 1)
            out.append(ch)
        elif depth > 0:
            out.append(" ")
        else:
            out.append(ch)
    return "".join(out)


def strip_parens(text):
    """Remove parenthetical asides entirely (depth-aware)."""
    out, depth = [], 0
    for ch in text:
        if ch in "（(":
            depth += 1
        elif ch in "）)":
            depth = max(0, depth - 1)
        elif depth == 0:
            out.append(ch)
    return "".join(out)


def clause_live_part(cl):
    """The part of a clause that stands as an assertion. A secondary
    predicate kills its own object: a topic-marked deferral
    （7項目は見送った) makes the whole clause dead, but an
    independent assertion closed by が before the secondary
    predicate （保存した（commit …）が push は見送った / push
    していない) stays live (fix-audit r8 #3, r12 #1; contrast r5 #1)."""
    # Secondary predicates inside parenthetical asides do not count:
    # （読み戻しは未実施） qualifies the readback, not this clause
    # (fix-audit r9 #1, r12 regression). Search a paren-masked copy
    # so match positions stay valid for the original text: the mask
    # keeps the paren characters and blanks only the contents, and
    # the boundary scan below runs on the masked head too — a が
    # inside an aside （決めたが) is blanked there and can never pose
    # as the boundary (fix-audit r14 #1).
    masked = mask_parens(cl)
    m = SECONDARY_RE.search(masked)
    if not m:
        return cl
    head = masked[:m.start()]
    # The live part ends AT the clause-boundary が: the deferred
    # object （7項目の検証は) sits between が and the deferral verb
    # and is dead (fix-audit r10 #1). The boundary が is the one
    # whose preceding character closes a verb phrase (た/済/完了 or
    # a closing paren) — a subject-marker が after a noun （7項目が
    # 対象) is not a boundary (r10 #2), and an adnominal 保存した
    # with no boundary が leaves the whole clause dead (r9 #3a).
    for j, ch in enumerate(head):
        if ch == "が" and j > 0 and (head[j - 1] in "た済了）)"):
            return cl[:j + 1]
    return ""


def clause_has_evidence(cl):
    return bool(EVIDENCE_RE.search(strip_date_fractions(clause_live_part(cl))))


def clause_has_token(cl):
    cl2 = strip_date_fractions(clause_live_part(cl))
    return bool(RESULT_RE.search(cl2) or EVIDENCE_RE.search(cl2))


def clause_is_plan(cl):
    return bool(PLAN_RE.search(cl))


def seg_is_cond(seg):
    """A segment opening as a condition statement （目的/柵/終了条件/
    停止条件 + は・:・：), bullet or not, is plan text."""
    return bool(COND_START_RE.match(seg.strip()))


def clause_is_cond(cl):
    return bool(COND_START_RE.match(cl.strip()))


def clause_is_dead(cl):
    return (clause_is_cond(cl) or NEG_RE.search(cl) or DEFER_RE.search(cl))


def clause_has_claim(cl):
    return bool(CLAIM_RE.search(strip_nonclaims(cl)))


def seg_plan_scoped(seg):
    """A plan clause that precedes every live token/claim clause
    scopes the whole segment as a plan — a time-setting first clause
    （明日の検証では、7項目を確認する) governs what follows
    (fix-audit r5 #4). Dead clauses (condition / negation / deferral)
    are skipped in the walk: a deferral is not the live token that
    un-scopes a following plan (r6 #3). A live token or claim clause
    BEFORE the plan clause keeps the segment live (r3 #6)."""
    for cl in clauses(seg):
        # The walk runs on live parts: an evidenced assertion before
        # a deferral is live material, not a dead clause (r9 #3b).
        live = clause_live_part(cl)
        if not live or clause_is_cond(live) or NEG_RE.search(live):
            continue
        if clause_is_plan(live):
            return True
        if clause_has_token(cl) or clause_has_claim(live):
            return False
    return False


def line_is_cond(line):
    return seg_is_cond(line.lstrip("- ").strip()) or bool(MAP_LABEL_RE.match(line))


def line_is_map(line):
    """Entirely plan text: no segment carries a live result or claim,
    and every segment opens as a condition statement, is plan-scoped,
    or the line is a labelled map element. A mixed line （停止条件は
    差分あり、再検証は7/7 PASS) has a live clause and is not a map
    line, even though it opens with a condition clause."""
    segs = eval_segments(line)
    if not segs:
        return False
    if any(seg_is_result(seg) or seg_is_claim(seg) for seg in segs):
        return False
    return bool(MAP_LABEL_RE.match(line)) or all(
        seg_is_cond(seg) or seg_plan_scoped(seg) for seg in segs)


def line_is_negative_judgment(line):
    """A 陰性判断-labeled row is a judgment record, not a result
    record: it never counts as a wheel result and never lends
    evidence to other lines (fix-audit r16 #2)."""
    # The house also writes numbered / qualified labels
    # （陰性判断1： / 陰性判断（この Loop 内）：) (fix-audit r17 #1),
    # and composite rows where the label opens a later segment
    # （判断点：なし。陰性判断：…) (fix-audit r20 #2).
    if re.match(r"^\s*-\s*陰性判断[^:：]{0,24}[:：]", line):
        return True
    if re.search(r"[。；;]\s*陰性判断[^:：]{0,24}[:：]", line):
        return True
    # An explicit self-declaration — 陰性判断として記録 anywhere, or
    # 陰性判断 inside the row's label (the text before its first
    # colon, e.g. Yes の範囲の設計方針（陰性判断として記録）：)
    # (fix-audit r21 #1).
    if "陰性判断として記録" in line:
        return True
    label = re.split(r"[:：]", line, maxsplit=1)[0]
    return "陰性判断" in label


def seg_dead_tail(seg):
    """Within a segment the final clause carries the predicate: if
    it is dead (a secondary predicate with no boundary-closed
    assertion anywhere in the segment), earlier topic clauses
    （7項目の検証は、実施しない) die with it (fix-audit r16 #1)."""
    cls = clauses(seg)
    if not cls:
        return False
    lives = [clause_live_part(cl) for cl in cls]
    return lives[-1] == "" and not any(lv.endswith("が") for lv in lives)


def lending_clauses(seg):
    """The live parts of a segment's clauses that may lend a result
    or evidence. A pending topic fragment (ends in は, no completed
    action of its own) followed by a dead clause is chain-dead: the
    deferred predicate governs it （保存したが、7項目の検証は、
    見送った — the count belongs to the deferred verification)
    (fix-audit r17 #3)."""
    cls = clauses(seg)
    lives = [clause_live_part(cl) for cl in cls]
    out = []
    for idx, live in enumerate(lives):
        if not live:
            continue
        # The pending test reads the paren-stripped form: an aside
        # after the topic marker （検証は（対象確定）) hides the
        # ending (fix-audit r18 #1); について is a topic ending too.
        base = strip_parens(live).rstrip()
        pending = (base.endswith("は") or base.endswith("について")) and not re.search(
            r"した|済|完了|PASS|MATCH|commit", live)
        if pending and any(lives[k] == "" for k in range(idx + 1, len(lives))):
            continue
        # A bare scope fragment （対象は7項目 — a scope topic plus a
        # count, no outcome anchor, no completed action) is a scope
        # note, never a measurement (fix-audit r18 #2). The anchor
        # must be STRONG — PASS / MATCH / 完了 / commit / hash /
        # fraction: a bare result NOUN inside the scope name
        # （対象：検証対象7項目) names scope, it does not report an
        # outcome (fix-audit r22 #1). Fraction lines （フィクスチャ
        # 7/7) are measurements and do lend.
        if (re.match(r"^(対象|範囲|内訳)\s*(は|[:：])", base.strip())
                and not re.search(r"PASS|MATCH|完了|commit|[0-9a-f]{7,}|\d+\s*/\s*\d+", live)
                and not re.search(r"した|済|完了", live)):
            continue
        out.append(live)
    return out


def seg_is_result(seg):
    if seg_plan_scoped(seg) or seg_dead_tail(seg):
        return False
    return any(clause_has_token(live) and not clause_is_plan(live) and not clause_is_cond(live)
               and not NEG_RE.search(strip_parens(live))
               for live in lending_clauses(seg))


def seg_is_claim(seg):
    """Walk the clauses in order: a live claim that comes before any
    live plan clause stands; a plan clause first scopes the rest as
    plan (fix-audit r8 #2). Inside a clause, evaluation is per
    が-split sub-clause: a deferral or negation attached to a
    DIFFERENT action after が （保存したが push は見送った / push
    していない) does not kill the preceding assertion, while a
    negation of the claim verb itself （完了していない) does
    (fix-audit r7 #2, r11 #1). Parenthetical asides are ignored by
    the negation test (r9 #1)."""
    for cl in clauses(seg):
        if clause_is_cond(cl):
            continue
        # Only the live part can claim: a fully deferred clause's
        # adnominal 保存した (the saved report, whose inspection is
        # deferred) is not a claim (fix-audit r12 #2).
        live = clause_live_part(cl)
        if not live:
            continue
        claimed = False
        for sub in mask_parens(live).split("が"):
            if NEG_RE.search(sub):
                continue
            if clause_has_claim(strip_nonclaims(sub)) and not clause_is_plan(sub):
                claimed = True
                break
            if clause_is_plan(sub):
                break
        if claimed:
            return True
        if clause_is_plan(cl):
            return False
    return False


def seg_lends_evidence(seg):
    if seg_plan_scoped(seg) or seg_dead_tail(seg):
        return False
    return any(clause_has_evidence(live) and not clause_is_plan(live) and not clause_is_cond(live)
               and not NEG_RE.search(strip_parens(live))
               for live in lending_clauses(seg))


def strip_nonclaims(text):
    """未完了 and the negative inflections of 完了 （完了していない/
    完了しなかった/完了しない) are non-completions, never claims
    (fix-audit r5 #2, r8 #4); tool-name compounds likewise."""
    text = COMPOUND_RE.sub("", text)
    text = re.sub(r"完了していない|完了しなかった|完了しない", "未完", text)
    return text.replace("未完了", "未完")


def line_has_result(line):
    if line.startswith("#"):
        return False
    return any(seg_is_result(seg) for seg in eval_segments(line))


def check(text):
    problems = []
    lines = text.split("\n")
    headings = [i for i, l in enumerate(lines) if l.startswith("#")]
    def level(i):
        return len(lines[i]) - len(lines[i].lstrip("#"))
    wheel_heads = [i for i in headings if WHEEL_RE.match(lines[i])]
    for h in wheel_heads:
        # A wheel section ends at the next heading of the same or
        # higher level; nested sub-headings belong to the wheel —
        # except a nested 意図 sub-section, whose content is intent,
        # never the wheel's result (fix-audit r4 #5).
        end = next((x for x in headings if x > h and level(x) <= level(h)), len(lines))
        body = []
        skip_level = None
        for i in range(h + 1, end):
            if lines[i].startswith("#"):
                if skip_level is not None and level(i) > skip_level:
                    continue  # deeper heading inside the skipped intent section
                if "意図" in lines[i] and "結果" not in lines[i]:
                    skip_level = level(i)
                    continue
                skip_level = None
                continue
            if skip_level is None:
                body.append(lines[i])
        if not any(line_has_result(l) and not line_is_map(l)
                   and not line_is_negative_judgment(l) for l in body):
            problems.append(f"line {h + 1}: wheel section has no result-bearing line: {lines[h][:60]}")
    # Claim check: lines under an 意図 heading are the map (prospective by
    # definition in method §4), and map-element lines are plans, not claims.
    intent_ranges = []
    for h in headings:
        if "意図" in lines[h] and "結果" not in lines[h]:
            end = next((x for x in headings if x > h and level(x) <= level(h)), len(lines))
            intent_ranges.append((h, end))
    def in_intent(i):
        return any(a <= i < b for a, b in intent_ranges)
    for i, l in enumerate(lines):
        if in_intent(i) or line_is_map(l):
            continue
        if any(seg_is_claim(seg) for seg in eval_segments(l)):
            # Evidence: lending segments of this line and the next two
            # lines, stopping at a heading; condition lines never lend.
            # A claim on a judgment row is disciplined by its own
            # line only (fix-audit r17 #2).
            window = lines[i:i + 1] if line_is_negative_judgment(l) else lines[i:i + 3]
            found = False
            for off, l2 in enumerate(window):
                if off > 0 and l2.startswith("#"):
                    break
                if line_is_map(l2):
                    continue
                if off > 0 and line_is_negative_judgment(l2):
                    continue  # a judgment record never evidences another line
                if any(seg_lends_evidence(seg) for seg in eval_segments(l2)):
                    found = True
                    break
            if not found:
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

EOF::PSTACK_BACKUP_PROC_CHECK::v002
