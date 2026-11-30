---
title: pstack Explain the Number 原則 Muse 移植（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/explain-the-number.md
role: 適応つき移植の鏡。本命は Muse 内 custom-skills/pstack_principle_explain_the_number/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_EXPLAIN_THE_NUMBER::v001
---

# Explain the Number

> Muse port of pstack `principle-explain-the-number` (upstream v0.15.48, ported 2026-11-27).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-explain-the-number/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified, except for one flagged reference: the last paragraph points at the `benchmark-checklist` skill, which is not ported yet; treat that pointer as an upstream reference, not a local skill.
> Apply before you measure, and before you trust, report, or act on a number you measured: a speedup, a regression, a throughput, a latency, or an eval result. Find what limits it, and rule out that it measured something other than the work you think.

- **Write the decision before you run.** Name the result that would change it, and the noise floor. Stop when the run-to-run spread is larger than the effect.
- **Ask "why not double?"** Name the resource or code path that bounds the result, from a profile or counters taken during a run. A guess from reading the code is not a limiter.
- **List what else the number could be measuring** (errors, skipped or cached work, code that never ran, an untuned side, noise, a piece too small to matter) and rule out each one with evidence.
- **Keep the run count, the spread, and the limiter with the number.**

For a performance number, run the [benchmark-checklist](../benchmark-checklist/SKILL.md) skill. For an eval result, ask whether every run did the task, whether the gap holds across trials and models, and whether the scenario matters.

EOF::PSTACK_BACKUP_EXPLAIN_THE_NUMBER::v001
