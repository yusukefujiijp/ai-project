---
title: pstack 原則 redesign-from-first-principles Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/redesign-from-first-principles.md
role: 注記つき原則の鏡。本命は Muse 内 custom-skills/pstack_principle_redesign_from_first_principles/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_REDESIGN::v001
---

# Redesign From First Principles

> Muse port of pstack `principle-redesign-from-first-principles` (upstream v0.15.49, ported 2026-12-01).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-redesign-from-first-principles/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. No environment-forced adaptations: the upstream text names no Cursor-only tools. Local resonance: the repo address migration (every reference rewritten, no bolted-on redirects), Standard 002 (the charter folded into the README instead of a new file), and the yomiyasu v003 redesign all ran on this principle before it had a local name.

When integrating a change, don't bolt it onto the existing design. Redesign as if the requirement had been a foundational assumption from the start.

- Read all affected files and understand the current design
- Ask: "if we were writing this from scratch with this new requirement, what would we build?"
- Propagate the change through every reference: types, docs, examples, rationale sections
- Think about the whole redesign, then deliver it incrementally

This is the method for preserving option value when integrating changes into an existing design.

EOF::PSTACK_BACKUP_REDESIGN::v001
