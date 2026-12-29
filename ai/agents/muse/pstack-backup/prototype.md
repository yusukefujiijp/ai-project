---
title: pstack playbook prototype Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/prototype.md
role: 適応ヘッダつきプレイブックの鏡。本命は Muse 内 custom-skills/pstack_playbook_prototype/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_PROTOTYPE::v001
---

# Prototype (playbook)

> Muse port of the pstack playbook `prototype` (upstream v0.15.49, ported 2026-12-01). Upstream this is a playbook inside poteto-mode, not a standalone skill; it is ported here as a skill so Muse can route to it.
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/prototype.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. Adaptation notes: the "control skill" is, on Muse, the Playwright renderer (screenshots and interaction at device sizes) — see the renderer notes in ~/AGENTS.md. The Feature playbook and the `architect` skill named as hand-off targets are not ported; on Muse, hand the chosen direction back under this workspace's own discipline (or route via Figure It Out). The exhaust-the-design-space principle is not ported; step 4 names it as an upstream reference. Scratch work lives in a throwaway directory under ~/workspace/, never in production source.

**You own the design decision, not the code. The prototype is a throwaway instrument. The real build follows Feature.**

The one playbook where the Laziness Protocol's "smallest change" and the verification bar invert. Speed over polish, code quality does not matter, no planning. The rigor is in picking the right design cheaply. Propose variations the user didn't ask for, throw an approach away and try another.

1. Scope the decision the prototype exists to make: which layout, which interaction, which density, or for an empirical fork which behavior, timing, or approach. No decision means no prototype. Route to Feature.
2. Gather references when the design space is open. Search for prior art, summarize a moodboard of themes, palettes, and layouts, let the user pick directions before building. Skip when the direction is set.
3. Build throwaway in an isolated scratch dir, separate from production source. For a visual decision, vanilla HTML/CSS/JS or the lightest stack that renders the idea, CDN deps, a dev server with hot reload. For a behavioral or timing decision, the smallest script that exercises the question. No production framework, no tests, no abstractions.
4. When comparing alternatives, build them behind one switcher (buttons or a keypress), each variant labeled. This is the **exhaust-the-design-space** principle skill made cheap.
5. Verify on the matching surface. For a visual decision, screenshot each variant via the control skill and drive the interaction. For a behavioral or timing decision, observe the thing you are deciding by logging the timing, printing the output, or watching the render. The observation is the test here, not an assertion.
6. Present alternatives, tradeoffs, and a recommendation. The output is the decision plus the throwaway artifact, not shippable code. Hand the chosen direction to **Feature** (or `architect` for the shape) for the real build.

**Reply:** the variants explored, the evidence (screenshots for a visual decision, the observed output or timing for a behavioral one), tradeoffs, your recommendation, and the scratch path. Say plainly that the prototype is throwaway.

EOF::PSTACK_BACKUP_PROTOTYPE::v001
