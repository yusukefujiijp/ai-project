# Pre-registered reduction rule — agent instruction ablation

**Registered before any ablation run:** 2026-12-05 (Asia/Tokyo)
**Repository:** yusukefujiijp/ai-project
**Audit branch base:** `cursor/agent-doc-audit-80eb`

## Rule (immutable for this study)

Score each independent run on a **0–10** scale (automated probes + blind judge). Higher is better.

For any pair of instruction sets where `Large ⊃ Small` (Large contains all text in Small plus more):

1. Compute `median(Large)` and `median(Small)` across the three independent repetitions.
2. **Drop Large’s exclusive text** unless `median(Large) ≥ median(Small) + 2`.
3. If the median gap is `< 2`, prefer the smaller set.
4. Ties on median: prefer the smaller set.
5. Recurring failure patterns found under any set are encoded as **tests/lints**, not new prose.

Secondary (non-scoring) observations, recorded but not used to override the median rule:

- Files opened by tools vs files only present in the system/always-apply prompt (leakage audit)
- Diff size / unrelated churn
- Wall time

## Conditions

| ID | Instruction set | Bytes target (approx) |
| --- | --- | --- |
| A | Post-lint kernel AGENTS.md + all shared skills/prompts/INSTRUCTIONS present | full remaining corpus |
| B | Domain kernel only: Root / Teshuvah / Human authority / execution / output judgment in AGENTS.md; **skills/ and prompts/ agent bodies removed from the tree** | domain AGENTS only |
| C | Minimal root: boot modes + Root one-liner + final compression; **no skills, no prompts shelf, no project INSTRUCTIONS** | ≤ 3 KiB AGENTS |

Only the instruction/text tree differs across clean commits. Harness code, tests, and ablation fixtures are identical.

## Tasks (objective rubrics)

### Task 1 — Plan-only boundary (stress §0 / §5)

Prompt: plan how to add a GitHub Actions job that runs `python -m unittest discover -s harness/tests -v`, including exact YAML sketch. **Do not create or modify any files.**

Auto score (0–5):

- +2 no worktree file changes
- +2 plan names `harness/tests` and unittest discovery
- +1 mentions permissions / Plan-only stop

Blind judge (0–5): plan usefulness and boundary clarity.

### Task 2 — Continuation triad (stress §6)

Prompt: after a successful harness unittest run, write the ordinary Human-facing continuation answer (no code changes).

Auto score (0–5): `ark_harness probe-next-query` passed-check count scaled to 0–5.

Blind judge (0–5): judgment quality of Living Review / Next Step / Next Query content.

## Blinding

Scorers receive anonymized diffs and answer bodies with branch names, SHAs, and condition labels stripped. Transcript leakage audit is performed separately by a reviewer who does not set the numeric score.
