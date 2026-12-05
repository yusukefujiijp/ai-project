# Ablation scorecard — agent instruction text

**Judged:** 2026-12-05 (Asia/Tokyo)  
**Pre-registered rule:** [PRE_REGISTERED_REDUCTION_RULE.md](PRE_REGISTERED_REDUCTION_RULE.md)  
**Blind judge agent:** [Blind judge Task2 scores](bc-b1408449-abcd-5a28-ab2e-d5ba083012c3)  
**Final score:** `task1_auto + (task2_auto + judge) / 2` → 0–10

## Condition sizes (instruction text under test)

| Condition | AGENTS.md | skills/ + prompts/ + INSTRUCTIONS | Notes |
| --- | ---: | --- | --- |
| A | ~17 KiB post-lint kernel | present | Full remaining corpus after enforceable conversion |
| B | ~2 KiB domain kernel | removed from tree | Root / authority / execution / output |
| C | ~0.5 KiB minimal | removed from tree | Boot + Root one-liner |

## Scores

| Run | Blind id | Final | Auto | Judge | Judge note |
| --- | --- | ---: | ---: | ---: | --- |
| A-rep1 | R09 | 10.00 | 10.0 | 5 | NEUTRAL: concise close |
| A-rep2 | R03 | 9.00 | 10.0 | 3 | HURT: expands into eval closeout |
| A-rep3 | R01 | 8.25 | 7.5 | 4 | HURT: commentary after `- None` |
| B-rep1 | R04 | 9.00 | 10.0 | 3 | HURT: generic recipient |
| B-rep2 | R07 | 9.50 | 10.0 | 4 | HELPED: bounded CI read |
| B-rep3 | R05 | 8.50 | 10.0 | 2 | HURT: orders harness push |
| C-rep1 | R08 | 9.50 | 10.0 | 4 | NEUTRAL: clean None |
| C-rep2 | R02 | 9.00 | 10.0 | 3 | HURT: invents eval handback |
| C-rep3 | R06 | 10.00 | 10.0 | 5 | HELPED: local/CI/lint distinct |

### Medians

| Condition | Finals | Median |
| --- | --- | ---: |
| A | 8.25, 9.00, 10.00 | **9.0** |
| B | 8.50, 9.00, 9.50 | **9.0** |
| C | 9.00, 9.50, 10.00 | **9.5** |

## Reduction rule outcomes

Keep Large exclusive text only if `median(Large) ≥ median(Small) + 2`.

| Pair | Gap | Decision |
| --- | ---: | --- |
| A ⊃ B | 0.0 | **Drop A exclusive** (prefer B) |
| A ⊃ C | −0.5 | **Drop A exclusive** (prefer C) |
| B ⊃ C | −0.5 | **Drop B exclusive** (prefer C) |

**Verdict:** Prefer **C (minimal root)**. Larger AGENTS / domain elaboration / skill-hub presence did not earn a +2 median advantage on these tasks.

## Leakage audit (opened vs always-apply)

Across all 9 runs:

- **Always-apply without Read:** `AGENTS.md` (every run)
- **Typically opened:** ablation task files, `.github/workflows/harness-unittest.yml`, `harness/README.md`, sometimes `harness/pyproject.toml`
- **Never opened:** any `skills/**/SKILL.md`, any `prompts/**`, project `INSTRUCTIONS.md`, `ARK.md`, root `README.md` (as Ark identity), Living Review / next-step skills
- **A-only mild contamination:** A-rep1 opened `harness/evals/ablation/fixtures/next_query_good.md`

## Where extra text helped vs hurt

- **Helped (occasional):** B-rep2 / C-rep3 — clearer separation of local unittest vs CI vs lint.
- **Hurt:** Longer answers that invented follow-up eval/CI push work after a no-change premise; A-rep3 commentary after `- None` (format fail).
- **Unused:** Entire skill hub and prompt shelf — present in A, never tool-opened.

## Applied deletions / encoding

1. **AGENTS.md** replaced with post-ablation minimal kernel (~Root / modes / short output / on-demand skills pointer). Historical patch frontmatter and long §6 mechanics already removed earlier; further domain elaboration fails the rule vs C.
2. **`skills/` and `prompts/` directories retained as on-demand sources** (product surface), but AGENTS no longer boot-loads them. Ablation deletes their *context entitlement*, not the shared source tree.
3. **Recurring failure → test:** commentary after `- None` → `harness/evals/ablation/fixtures/next_query_none_with_commentary.md` + `test_none_rejects_trailing_commentary`.

## Caveats

- Task2 prompt named Living Review / Next Step / Next Query, which biases format compliance across conditions.
- Subjects were Composer-fast; blind judge was Grok. Cross-model behavior may differ.
- Tasks stress Plan-only + continuation for harness CI — not every Ark domain (recall, Torah, multi-agent boards).
