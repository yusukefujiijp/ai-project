---
title: pstack 原則 type-system-discipline Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/type-system-discipline.md
role: 注記つき原則の鏡。本命は Muse 内 custom-skills/pstack_principle_type_system_discipline/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_TYPE_SYSTEM::v001
---

# Type System Discipline

> Muse port of pstack `principle-type-system-discipline` (upstream v0.15.49, ported 2026-12-01).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-type-system-discipline/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. The typescript-best-practices skill named at the end is not ported; treat it as an upstream reference. Local resonance: most of our work is untyped text, so this leaf fires less often here — but its third rule is our single-owner discipline in type form (derive from the authoritative schema; never hand-roll a parallel shape), and its second rule is the parse-at-the-boundary half of the ported Boundary Discipline. Where our scripts pass IDs, paths, and hashes as bare strings, the branding rule applies as written.

Make the compiler reject impossible states, mismatched primitives, and unhandled variants.

- **Brand semantic primitives.** If two arguments share a primitive type but mean different things, give each its own type. Validate once at creation.
- **External data is untyped until parsed.** JSON, RPC payloads, CLI args, config, environment variables, and database rows go through a parse function at the boundary that returns the typed model.
- **Derive types from authoritative schemas.** When a schema file owns a shape, derive the type from it instead of hand-rolling a parallel one.

For TypeScript syntax, see the **typescript-best-practices** skill.

EOF::PSTACK_BACKUP_TYPE_SYSTEM::v001
