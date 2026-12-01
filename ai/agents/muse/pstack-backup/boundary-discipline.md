---
title: pstack 原則 boundary-discipline Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/boundary-discipline.md
role: 注記つき原則の鏡。本命は Muse 内 custom-skills/pstack_principle_boundary_discipline/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_BOUNDARY::v001
---

# Boundary Discipline

> Muse port of pstack `principle-boundary-discipline` (upstream v0.15.49, ported 2026-12-01).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-boundary-discipline/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. No environment-forced adaptations: the upstream text names no Cursor-only tools. One translation, stated plainly: her boundary is where data crosses (CLI, config, APIs); this workspace also runs an authority boundary (the ai/agents/muse change boundary and YusukeJP's seal) with the same shape — concentrate the checks at the crossing (read-back verification on repo writes), and trust the inside instead of re-verifying at every step.

Validate, narrow types, and handle errors where data crosses a system boundary (CLI args, config files, external APIs, network). Inside, trust the types: no re-validation and no redundant nil checks. Parse raw data into domain types at the boundary, and keep transport and framework types out of the public surface. Business logic lives in pure functions with no framework dependencies. The shell that calls them is thin.

Two tests. Is this data crossing a boundary right now? If not, the validation is redundant. Can this be a pure function the shell just calls? If yes, extract it.

EOF::PSTACK_BACKUP_BOUNDARY::v001
