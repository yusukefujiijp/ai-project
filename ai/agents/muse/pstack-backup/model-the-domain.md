---
title: pstack 原則 model-the-domain Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/model-the-domain.md
role: 適応・共鳴注記つき原則の鏡。本命は Muse 内 custom-skills/pstack_principle_model_the_domain/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_MODEL_DOMAIN::v001
---

# Model the Domain

> Muse port of pstack `principle-model-the-domain` (upstream v0.15.49, ported 2026-12-01).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-model-the-domain/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. No environment-forced adaptations: the upstream text names no Cursor-only tools. Local resonance: the herd cards' state laws (HOME / event / awakening as an explicit state model) were this principle learned from bugs; its own brake — keep boring code when the shape is clear — matches our KISS discipline.

Encode the domain in a data structure instead of scattering it across conditionals. The right structure makes invalid states unrepresentable and deletes branches.

Reach for a state machine instead of scattered booleans or phase checks, a typed model instead of loose parameters, a map, registry, or discriminated union instead of branching spread across files, a reducer instead of ad hoc mutations, and an index, queue, or normalized collection where the access pattern calls for it.

Do not force it. Keep boring code when the shape is clear, local, and unlikely to grow, and distrust an abstraction that adds indirection without removing branches or invalid states.

The sign that you skipped this: a feature that grows an if/else chain by one more branch, or a second boolean that must stay in sync with the first.

EOF::PSTACK_BACKUP_MODEL_DOMAIN::v001
