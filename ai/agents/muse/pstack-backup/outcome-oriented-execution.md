---
title: pstack 原則 outcome-oriented-execution Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/outcome-oriented-execution.md
role: 必須の適応注記つき原則の鏡。本命は Muse 内 custom-skills/pstack_principle_outcome_oriented_execution/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_OUTCOME::v001
---

# Outcome-Oriented Execution

> Muse port of pstack `principle-outcome-oriented-execution` (upstream v0.15.49, ported 2026-12-01).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-outcome-oriented-execution/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. MANDATORY adaptation for this workspace, read before applying: 'intermediate breakage is acceptable' holds ONLY inside preparation — staging directories, drafts, local working files. A delivered state (the repo's main, YusukeJP's files, anything he has been shown as finished) is never left broken. The 'explicit phase boundaries' in the guardrails are, on Muse, YusukeJP's seals: a phase ends at a seal or a verified delivery, and the full verification at plan completion is our read-back check against the real artifact.

Optimize for the intended, verifiable end state rather than preserving smooth intermediate states.

**Why:** Keeping every intermediate step fully stable often creates temporary compatibility code that becomes long-lived debt. Converge on the target architecture and prove correctness at explicit verification boundaries.

**Core rule:**
- Prioritize end-state integrity over transitional stability
- Intermediate breakage is acceptable when it is planned, scoped, and reversible

**Guardrails:**
- Use this for planned rewrites and migrations with explicit phase boundaries
- Declare where temporary breakage is acceptable
- Keep high-signal checks for actively touched areas while migrating
- Require full static and runtime verification at plan completion

EOF::PSTACK_BACKUP_OUTCOME::v001
