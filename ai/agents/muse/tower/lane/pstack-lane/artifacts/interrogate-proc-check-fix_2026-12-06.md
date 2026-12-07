---
title: "/interrogate proc_check 修正監査報告（全23ラウンド、production-safe まで）"
version: v001
canonical_path: ai/agents/muse/tower/lane/pstack-lane/artifacts/interrogate-proc-check-fix_2026-12-06.md
role: interrogate report (proc_check fix audit, 23 rounds, 2026-12-06; raw Codex outputs stay local)
status: preserved edition (2026-12-06)
created: 2026-12-06
updated: 2026-12-06
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_LANE_ARTIFACTS_INTERROGATE_PROC_CHECK_FIX::v001
---

# /interrogate — proc_check fix round (2026-12-06)

Attacker: Codex (read-only). Verdict: HOLD PRODUCTION — 6 CONFIRMED
findings against the fix (raw output at codex-output.txt):
1. Compound stripping hides bare claims （手順完了しました passes).
2. A planned count （明日7項目を確認する予定） satisfies the wheel result check.
3. A trivial equality (1=1) counts as claim evidence.
4. A date (2026/12/06) satisfies the fraction pattern (pre-existing).
5. The evidence window borrows counts from following plan lines and
   crosses into 意図 sections.
6. All three changes compose into one false pass.
Ruling: all 6 accepted. The fix traded false positives for false
negatives — the wrong direction for this checker. Fix v2 follows in the
same session: full tool-name compounds only （手順完了チェッカー etc.),
plan markers （予定/明日/これから/つもり） disqualify result/evidence
lines, the evidence window stops at headings, equality-as-evidence is
dropped (count units gain 鏡）, and the fraction pattern is bounded so
dates cannot match. The attacker's cases join the fixture suite.

## Round 2 (fix v2 confirmation) — HOLD again

Original 6 attacks: 5 REJECTED, #5 confirmed in part (a following
map-label line — 終了条件: 7項目 — still lends its count as evidence).
New CONFIRMED: #7 plan markers suppress genuine mixed lines and
予定どおり (as-planned = a result phrase) false-positives; #8 the
完了監査 lookahead is adjacency-fragile both ways; #9 spaced dates and
cross-line fractions count as evidence; #10 a nested ### heading cuts
a wheel section (the code ignored heading levels its docstring states);
#11 unlisted future markers （来週） and negated result keywords
（検証結果は未記入） pass the wheel check.
Rulings: all accepted. Fix v3: segment-wise （。) evaluation for claims,
results and evidence; plan markers refined （する予定|実施予定|明日|
これから|つもり|来週|今後 — 予定どおり no longer matches); negation
markers （未記入|未実施|未検証） disqualify result lines; map-label
lines disqualified as window evidence; the window is evaluated per
line, never as a joined string; the fraction pattern takes no spaces
around the slash; wheel sections end at the next heading of the same
or higher level; compound stripping reduced to the two tool names —
inflected 完了監査 forms are claims, bare noun uses are a declared
loud residual.

## Round 3 (fix v3 confirmation) — HOLD again, holes narrowed

Accepted: the verdict case + #4 (map-label lines and bare sub-headings
count as wheel "results"); #2 (prose condition statements lend
evidence); #5 (negated lines lend evidence; まだない passes as a
result); #6 (comma-joined mixed clauses exempted whole by a plan
marker); #7 （意図 inside a 結果 heading exempts the section); #8 (the
house decision-ID's date digits match the hash pattern — systematic,
must fix; a date fragment 12/06 as fraction evidence — narrowed by a
date-context guard); #9 (a deferral record — push は見送った — flagged
as a claim). #10 (spaced fractions rejected) is the attacker's own
UNKNOWN: house style is compact fractions; declared, not counted.
Fix v4 implements all of the above; the attack cases join the fixtures.

## Round 4 (fix v4 confirmation) — HOLD again; one root cause

All 5 CONFIRMED findings are a single class: the guards were applied
at inconsistent granularity across the three checks — the date guard
stripped the fraction for the token test but the evidence branch
re-matched the raw segment (verdict case); the condition-statement
guard missed the bulleted prose form; DEFER exempted a whole sentence
including a separate claim clause; a later plan clause discarded a
whole sentence's evidence; a nested ### 意図 inside a wheel lent its
prospective count as the wheel's result. 教訓の局所化 inside one file:
every guard must live at the same granularity — the comma clause — in
every check. Fix v5 rebuilds the evaluation on one clause-level core
(token / evidence / live-clause) shared by the claim, result and
evidence checks, and excludes nested 意図 sub-sections from wheel
bodies. #7 is the attacker's own RESIDUAL (form cannot prove truth).

## Round 5 (fix v5 confirmation) — HOLD again

Accepted: DEFER missing from result/evidence liveness (verdict case);
未完了 read as a claim; condition handling segment-level instead of
clause-level (both directions); plan scope spanning a comma from a
time-setting first clause; intent ranges ending at ANY deeper heading
in both the wheel scan and the claim exemption; the date guard
stripping genuine fractions in the same clause. Fix v6: DEFER dead for
all purposes; 未完了 stripped before claim matching; condition
detection per clause; a segment is plan-scoped when a plan clause
precedes every token clause; intent ranges end at the next heading of
the same or higher level; date-fraction stripping narrowed to the
marker-adjacent span （作業日 12/06), leaving other fractions intact.
A bare dateless N/N remains accepted as a fraction — declared residual.

## Round 6 (fix v6 confirmation) — HOLD again

Accepted: (1) a `push 点:` map entry's contents are evaluated as live
before the label can exclude them — the label must drop the line's
first segment in every evaluation; (2) the condition matcher misses
the first clause of a bulleted line — segments must be taken from the
bullet-stripped line; (3) plan-scope's "token before plan" test
ignored claim tokens and treated a dead deferral clause as the live
token that un-scopes the segment — dead clauses are skipped in the
walk, and claim tokens count; (4) the date-marker strip missed the
は form （日付は12/06). Fix v7 implements all four.

## Round 7 (fix v7 confirmation) — HOLD again, three small holes

(1) MAP_LABEL_RE accepted only the ASCII colon while the house also
writes push 点： (full-width) — the regex now takes [:：]. (2) A claim
joined to a deferral in one clause （保存したが push は見送った) was
suppressed whole: for CLAIMS, the clause is truncated at the deferral
marker and the head is evaluated (the save stands); for RESULT and
EVIDENCE the deferral still kills the whole clause (a deferred count
is not a result — round 5). The asymmetry is semantic: a deferral
negates its own object, not a preceding independent claim. (3) The
negation list missed inflections （実施していない） — broadened to
していない|しなかった|できていない|行っていない and the 未-forms.

## Round 8 (fix v8 confirmation) — HOLD again

Finding 1 is the round's real catch, against the REAL log's grammar:
a numbered result row `push 点2:` stripped of its evidence passed
silently — the label-drop treated a result record as a map element.
Grammar ruling: unnumbered map labels （目的/柵/push 点/終了条件/停止
条件） drop their first segment everywhere; a NUMBERED push 点N row
is a result record — live, and itself a claim form. Also accepted:
plan-scope must not gate the claim walk (a claim clause before the
plan clause stands, dead clauses skipped); a deferral's live part is
its head only when the head is an independent assertion closed by
が （保存した（commit …）が push は見送った), while a topic-marked
deferral object （7項目は見送った) keeps the whole clause dead;
完了していない/完了しなかった join the non-claim inflections.

## Round 9 (fix v9 confirmation) — HOLD again

Accepted: (1) the claim walk's negation test must ignore
parenthetical asides — （読み戻しは未実施） qualifies the readback,
not the push; (2) the numbered-row exception must anchor at the
line's own label, not any mention in the line; (3a) the live-part
test needs the clause-boundary が — an adnominal 保存した (the saved
report) is not an independent assertion; (3b) plan-scope's walk must
run on live parts, so an evidenced assertion before a deferral is
not skipped as dead; (4) DEFER's bare しない/しなかった swallowed
the negation of 完了 itself — removed from DEFER (the non-claim
inflections already handle those forms). Fix v10 implements all.

## Round 10 (fix v10 confirmation) — HOLD again

Accepted: the live part must END at the boundary が — the deferred
object sits between が and the deferral verb and was leaking into
the live text; the boundary が is identified by its preceding
character (verb-final た/済/完了 or a closing paren), so a subject
marker が after a noun （7項目が対象) is not a boundary; and
CLAIM_RE's bare し alternative matched the し of しない — it now
carries a negative lookahead. Fix v11 implements all three.

## Round 11 (fix v11 confirmation) — HOLD again

Accepted: (1) a negation attached to a DIFFERENT action after が
（保存したが push していない) must not kill the save claim — the
claim walk now evaluates が-split sub-clauses, negation applying per
sub-clause; (2) the boundary-が set gains the ASCII paren; (3) the
evidence/result negation test ignores parenthetical asides, as the
claim walk already did. Fix v12 implements all three. This is the
last fix round in this chain: what remains after it is declared as
residual in the mirror prose, per the method audit's own lesson —
remaining holes classifiable as definitional residuals with known
directions are a landing, not a failure.

## Round 12 (fix v12 confirmation) — HOLD again

Both findings are the same unfinished unification: the が-boundary
live-part rule existed for deferrals and (separately) in the claim
walk, but result/evidence liveness still applied negation to the
whole clause, and the claim walk never applied the live-part rule —
so an adnominal 保存した inside a fully deferred clause raised a
spurious claim (a defect my own fixture P52 had been masking: it
asserted only that the expected warning appeared). Fix v13:
clause_live_part generalizes to secondary predicates (deferral OR
negation forms) — the live part ends at the boundary が before a
secondary predicate — and the claim walk evaluates only live parts.
P52's fixture is also tightened to assert the absence of the claim
warning.

## Round 13 (fix v13 confirmation) — HOLD again

All three findings are one class — splitting and testing still
happen on unmasked, whole-clause text in places: (1) clause
splitting cuts inside a parenthetical aside （対象、7項目）, freeing
the deferred count as a "clause"; (2) SECONDARY_RE and NEG_RE are
two hand-maintained lists and had drifted （できていない missing) —
one owner now: SECONDARY is built from the DEFER and NEG patterns;
(3) the result/evidence checks tested plan markers against the
original clause instead of its live part — all their tests now run
on the live part. Fix v14 implements all three.

## Round 14 (fix v14 confirmation) — HOLD again

One CONFIRMED, the same unification class at the last seam: the
secondary search ran on paren-masked text but the boundary-が scan
ran on the original, so a が inside an aside （決めたが) became the
boundary. Fix v15: the mask preserves the paren characters and
blanks only their contents (positions unchanged), and the boundary
scan runs on the masked head too.

## Round 15 (fix v15 confirmation) — HOLD again

Four CONFIRMED, three roots: (1) the paren mask is regex-flat —
nested asides reopen the round-14 failure; masking and stripping
become depth-aware functions. (2) The claim walk split at が before
masking, so an aside's だが cut a sub-clause open and its 未実施
suppressed the claim — the walk now masks first, then splits.
(3) Non-performance had no owner after しない left DEFER: it joins
SECONDARY (safe now that liveness, not the marker alone, decides),
and 完了 joins RESULT_RE so a bare completion statement is
result-bearing uniformly, as the declared design states. Fix v16.

## Round 16 (fix v16 confirmation) — HOLD again

Two CONFIRMED, one root named by the attacker: row-label scope.
(1) A 、-split leaves the topic clause （7項目の検証は) live while
the non-performance sits in the next clause — within a segment,
the final clause carries the predicate: if the last clause is dead
and no clause holds a boundary-closed assertion, the segment lends
nothing. (2) A 陰性判断-labeled row's scope count （対象は7項目)
lent result/evidence — a negative-judgment record is a judgment
record: its lines never count as wheel results and never lend
evidence to other lines (its own claims still use its own line).
Fix v17 implements both.

## Round 17 (fix v17 confirmation) — HOLD again

Three CONFIRMED: (1) the house writes numbered/qualified judgment
labels （陰性判断1： / 陰性判断（この Loop 内）：) — the matcher now
accepts any short qualifier before the colon; (2) a judgment row's
own claim borrowed the next row's evidence — the brief's same-line
rule is now enforced for claims on judgment rows; (3) a boundary
assertion disabled the dead-tail guard wholesale — liveness is now
per-clause with chain-death: a pending topic fragment followed by a
dead clause lends nothing. Fix v18 implements all three.

## Round 18 (fix v18 confirmation) — HOLD again

Two CONFIRMED at the lending seam: (1) the pending-fragment test
read the raw fragment — an aside after は （検証は（対象確定）) hid
the topic ending; the test now reads the paren-stripped form and
also accepts について as a topic ending. (2) A bare scope count
（対象は7項目) after a non-performance clause lent evidence — a
count lends only when anchored in the same live part by a result
token or a completed action; an unanchored count is a scope note.
Before applying (2), every lending line of the real chain log was
checked for an anchor (all carry MATCH / commit / PASS / 完了).
Fix v19 implements both.

Correction to the round-18 note, recorded before applying: the
anchor rule as first drafted would break the real log — fraction
lines （フィクスチャ 7/7) are the house's genuine unanchored
evidence form (verified by listing every lending clause of the
real log). The applied rule is narrower: a live part that is only
a scope fragment （対象は/範囲は/内訳は + count, no result token,
no completed action) never lends; measurements are not scope
notes. The pending test reads the paren-stripped form and accepts
について as a topic ending. Fix v19.

## Round 19 (fix v19 confirmation) — HOLD again

One CONFIRMED: a single ASCII space after 、 leaves the scope
fragment's clause with a leading space and the ^-anchored scope
matcher misses it. The scope test now matches on the stripped
form. Fix v20.

## Round 20 (fix v20 confirmation) — HOLD again

Two CONFIRMED, both attested house label forms: (1) the scope
label also takes a colon （対象：7項目, attested in herd-cards
judgment-tasks) — the scope matcher accepts は or a colon; (2) a
composite row （判断点：なし。陰性判断：…) carries the judgment
label at a later segment — the judgment-row test now recognizes
the label at any segment head. Fix v21 implements both.

## Round 21 (fix v21 confirmation) — HOLD again

One CONFIRMED: a row whose label declares （陰性判断として記録）
— an explicit self-declaration inside the label's aside — escaped
the judgment-row rules. The test now also treats any line carrying
陰性判断として記録 (or 陰性判断 inside its label portion) as a
judgment record: the declaration is the row's own statement of
what it is. Fix v22.

## Round 22 (fix v22 confirmation) — HOLD again

One CONFIRMED: a scope fragment whose content names a result noun
（対象：検証対象7項目) passed the scope filter because RESULT_RE
matched the noun inside the scope name. A scope fragment is a
fragment — label + noun phrase + count, no outcome. The filter now
asks for a STRONG outcome anchor (PASS / MATCH / 完了 / commit /
hash / fraction) instead of any result noun: a bare 検証/結果 noun
names scope, it does not report an outcome. Fix v23.

## Round 23 (fix v23 confirmation) — PRODUCTION-SAFE

Verdict: production-safe on the supplied evidence. The round-22
rule is confirmed: a scope fragment naming a result noun carries
no strong outcome anchor and remains a note. The attacker this
round judged from the report and source rather than re-running
the suite (their note: independent confirmation of the
implementation remains open); the reproduction evidence stands on
the orchestrator's own direct runs at the final state — fixtures
88/88, the real chain log ALL PASS, both executed against the v23
script in this session. Declared residuals stand as recorded:
bare dateless N/N counts as a fraction; bare noun uses of
完了-compounds may false-positive (loud); evidence truth and
token attribution beyond the stated rules are beyond a form check;
deeper Japanese scope syntax is a definitional residual.

## Saga closure (2026-12-06 night)

proc_check.py is PRODUCTION-CLEARED at fix v23: 23 attack rounds
(1 initial + 22 fix confirmations), fixtures grown 4 → 88, the real
chain log ALL PASS at every accepted state. The completion audit's
wheel-4 numbers (fixtures 4/4, original checker) describe the
pre-audit checker; this report and the chain-log addendum carry
the correction, per the house's annotated-correction convention.

EOF::PSTACK_LANE_ARTIFACTS_INTERROGATE_PROC_CHECK_FIX::v001
