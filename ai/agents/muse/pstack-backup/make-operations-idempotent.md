---
title: pstack 原則 make-operations-idempotent Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/make-operations-idempotent.md
role: 適応・共鳴注記つき原則の鏡。本命は Muse 内 custom-skills/pstack_principle_make_operations_idempotent/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_IDEMPOTENT::v001
---

# Make Operations Idempotent

> Muse port of pstack `principle-make-operations-idempotent` (upstream v0.15.49, ported 2026-12-01).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-make-operations-idempotent/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. No environment-forced adaptations: the upstream text names no Cursor-only tools. Local resonance: this principle is the general form of our restore doctrine — check the repo state before repeating a push, allocate file versions as max+1 with a non-existence assert, and rehearse restores from a cold start.

Design every state-changing operation to converge to the correct state however many times it runs and wherever the previous run stopped.

Derive each step from the state that exists, not from what the previous run meant to do. Read the current state, compare it to the goal, and apply only the difference.

Anything a run leaves behind (a lock, a temporary file, a half-written record, a claimed job) must be recognizable as stale by the next run, by evidence that holds wherever the previous run could have stopped. Write to a temporary path and rename it into place.

The test: what happens if this runs twice? What if the previous run crashed at every possible point? If the answer depends on what was left behind, add a reconciliation step.

EOF::PSTACK_BACKUP_IDEMPOTENT::v001
