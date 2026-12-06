---
title: "/interrogate 第6ラウンド報告（check_mirrors、reply-lint/proc-check 項目追加）"
version: v001
canonical_path: ai/agents/muse/tower/lane/pstack-lane/artifacts/interrogate-check-mirrors-round6_2026-12-06.md
role: interrogate report (check_mirrors round 6, 2026-12-06; raw Codex output stays local)
status: preserved edition (2026-12-06)
created: 2026-12-06
updated: 2026-12-06
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_LANE_ARTIFACTS_INTERROGATE_CM_R6::v001
---

# /interrogate round 6 — check_mirrors (reply-lint + proc-check items) — 2026-12-06

Trigger: check_mirrors.py changed again (audit step-2 chain, wheel 4 push
preparation) — two more check_fence items (reply-lint, proc-check).
Attacker: Codex (read-only); brief at brief.md, raw output at codex-output.txt.
Orchestrator regression: full fixture harness, 37 PASS lines over the
extended 35-item fixture world, run before the attack.

## Findings and rulings

1. Fence round-trip of the two real scripts — REJECTED as a risk:
   byte-exact extraction for both (3,868 / 3,681 bytes; zero backticks,
   zero fence-like lines; Japanese text, emoji and regex backslashes
   all preserved).
2. Coverage / RESULT / exit code across all 16 state combinations of
   the two new items — REJECTED: contributions add independently;
   no state escapes RESULT or yields a wrong exit code.
3. Unicode / regex mutation swallowing — REJECTED: an invalid-UTF-8
   mutation in the reply-lint mirror and a regex mutation in the
   proc-check mirror both report DRIFT, exit 1.
4. CONFIRMED, pre-existing and out of this change's scope: local_body()
   decodes with the platform default encoding; under a forced ASCII
   locale it raises UnicodeDecodeError → the item reports UNKNOWN
   (loud, never a false MATCH). It affects every item equally and the
   round-5 originals behave identically. Ruling: declare it as a known
   limitation in the check-mirrors mirror prose (v007) and bundle the
   explicit-UTF-8 fix with the NEXT check_mirrors change, audited then.
   The production environment is UTF-8 (all live runs to date).

## Verdict

No regression from this change; no fixes required before the push.
The /interrogate trigger for this change is discharged.

EOF::PSTACK_LANE_ARTIFACTS_INTERROGATE_CM_R6::v001
