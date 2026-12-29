---
title: pstack 原則 foundational-thinking Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/foundational-thinking.md
role: 適応・共鳴注記つき原則の鏡。本命は Muse 内 custom-skills/pstack_principle_foundational_thinking/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_FOUNDATIONAL::v001
---

# Foundational Thinking

> Muse port of pstack `principle-foundational-thinking` (upstream v0.15.49, ported 2026-12-01).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-foundational-thinking/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. No environment-forced adaptations: the upstream text names no Cursor-only tools. One overlap, flagged honestly: the shared-state paragraph's territory is covered in depth by the ported Separate Before Serializing Shared State leaf; this leaf is the short form to cite for the data-shape and scaffold-first moves.

Get the data shape right before writing logic. Define core types early, trace every access pattern, and choose structures that match the dominant paths. DRY the structure, not every line.

Before sharing state between actors, ask what happens if another actor modifies it concurrently. If the answer is not "nothing", isolate.

Scaffold first. Whatever helps every later phase (CI, tests, shared types) goes first, after removing dead code. Keep commits small and single-purpose.

EOF::PSTACK_BACKUP_FOUNDATIONAL::v001
