---
title: pstack 原則 subtract-before-you-add Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/subtract-before-you-add.md
role: 適応・共鳴注記つき原則の鏡。本命は Muse 内 custom-skills/pstack_principle_subtract_before_you_add/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_SUBTRACT::v001
---

# Subtract Before You Add

> Muse port of pstack `principle-subtract-before-you-add` (upstream v0.15.49, ported 2026-12-01).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-subtract-before-you-add/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. No environment-forced adaptations: the upstream text names no Cursor-only tools. Local resonance: this is the sequencing half of our subtraction practice (Standard 002 abolishing LANE.md, de-numbering volatile counts); the sizing half is the ported Laziness Protocol.

When evolving a system, remove complexity first, then build. Default to subtraction.

Make simplification a continual investment. Leave the design slightly simpler and more capable behind the same or smaller surface than you found it.

- Sequence removal before construction
- Cut before you polish (get to the minimum before investing in quality)
- Design for observed usage, not speculative edge cases
- No speculative validators, parsers, or guards beyond what the spec demands
- Simplify prompts (remove redundant instructions, excessive templates)
- When a reference has no novel content, delete it rather than leaving a stub

EOF::PSTACK_BACKUP_SUBTRACT::v001
