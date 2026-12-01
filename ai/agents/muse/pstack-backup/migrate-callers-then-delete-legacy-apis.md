---
title: pstack 原則 migrate-callers-then-delete-legacy-apis Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/migrate-callers-then-delete-legacy-apis.md
role: 注記つき原則の鏡。本命は Muse 内 custom-skills/pstack_principle_migrate_callers_then_delete_legacy_apis/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_MIGRATE_CALLERS::v001
---

# Migrate Callers Then Delete Legacy APIs

> Muse port of pstack `principle-migrate-callers-then-delete-legacy-apis` (upstream v0.15.49, ported 2026-12-01).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. No environment-forced adaptations: the upstream text names no Cursor-only tools. A naming note: this leaf was long carried in our notes under the shortened name 'migrate-callers'; the full upstream name is used here. Local resonance: the repo address migration ran on this principle — every reference migrated in one wave, the old address left as a stub with a deletion date rather than a permanent compatibility layer — as did Standard 002, which folded the LANE.md charters into READMEs and deleted the files in the same bundle.

- Update tests to assert the new contract, and delete tests that only protect pre-refactor implementation details

**When this applies:**
- No external users depend on backward compatibility
- The project can absorb coordinated breaking changes
- The new API is part of a simplification or refactor initiative

EOF::PSTACK_BACKUP_MIGRATE_CALLERS::v001
