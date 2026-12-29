---
title: pstack 原則 experience-first Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/experience-first.md
role: 注記つき原則の鏡。本命は Muse 内 custom-skills/pstack_principle_experience_first/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_EXPERIENCE::v001
---

# Experience First

> Muse port of pstack `principle-experience-first` (upstream v0.15.49, ported 2026-12-01).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-experience-first/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. No environment-forced adaptations: the upstream text names no Cursor-only tools. Local resonance: YusukeJP's standing demands — 5W1H presentation at minimum cognitive load, deliverables linked in the reply, mobile-first cards with generous margins — are this principle applied to reports and artifacts. Its last paragraph pairs it with foundational-thinking (sequence vs target); both are now ported. 'The engineer who maintains the code next is a user too' includes the cold-start agent who will read our records.

When implementation convenience conflicts with user delight, choose delight.

- Every feature, control, and option must be justified
- Ship less, ship better (polished experience with three features beats rough one with ten)
- Prototype before committing (design decisions are cheaper in throwaway HTML than production code)
- Get the details right (transitions, alignment, spacing, feedback, error states)
- Tighten the core loop (every feature should serve the central workflow or get out of the way)

The user is whoever consumes the work. For a UI that is the end user. For a library or an internal API it is the colleague who imports it. The engineer who maintains the code next is a user too. Weigh their experience the same way, and explain impact from their perspective.

Foundations should serve the experience. Foundational thinking governs the *sequence* of work. This principle governs the *target*.

EOF::PSTACK_BACKUP_EXPERIENCE::v001
