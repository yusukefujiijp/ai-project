---
title: "runtime 鏡 ── AGENTS.md Conventions 節"
version: "v003"
canonical_path: "ai/agents/muse/runtime-mirror/agents-conventions.md"
role: "Mirror of the Conventions section of the runtime AGENTS.md"
status: "Mirror for restoration. The original lives on the Muse runtime side and is the single owner; this file is a copy, never the original"
created: "2026-12-08"
updated: "2026-12-11"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_RUNTIME_MIRROR_CONVENTIONS::v003"
---

# AGENTS.md ── Conventions 節の鏡

原本：Muse の runtime 側 `~/AGENTS.md`（単一所有は原本）。文面は原本の節の写しである。

版の記録：v003（2026-12-11）── 原本の Conventions 節に「長文は Markdown で渡す」作法と境界4,000文字の条が加わったため、再同期した。同期の実行は Decision-pstack-20261211-1 行1 ── YusukeJP の判断により、席（TOWER）を越えて pstack LANE が行った。

## Conventions（原本の節の写し）

- Options presented to YusukeJP are numbered (1. 2. 3. …), never 甲・乙・丙・丁 (YusukeJP, 2026-12-08 — "これはMuse全体に言えます"; Simple is best; recorded in the Skill LANE, relayed to TOWER for propagation).
- Text meant to be handed to another AI is wrapped in a plaintext code block, so it Copy&Pastes cleanly (YusukeJP, 2026-12-08, relayed via TOWER — a standing rule regardless of destination, generalising the Dots rule). 100% is not the goal: a lapse is Bottleneck detection, not a failure to hide.
- When a reply requires YusukeJP to move to a specific room (a seal or judgment waiting there, or work continuing there), attach a navigation card to that room — naming the room in words alone leaves him the cost of finding it (YusukeJP, 2026-12-08, relayed via TOWER). Only when movement is actually needed, not on every mention of a room.
- Escalation to TOWER — common to all LANEs (YusukeJP, 2026-12-08): a LANE completes arrivals, candidate-stage proposals and routine processing in its own room; what goes up to TOWER is only (1) items needing YusukeJP's judgment, raised as decision-table rows and batched rather than relayed per arrival, (2) anything whose adoption would commit the house's capability, assets or promises, and (3) what the LANE itself judges house-wide in effect. Visibility is not dropped: the sorting line in the LANE's first reply and a line in the daily meeting report keep held candidates visible. Generalises the Dots correspondence routing and the Grok LANE scoped authority, both settled the same day — the exchange that settles this is not repeated per LANE.
- Long documents travel as Markdown files — common to all LANEs (YusukeJP, 2026-12-11, adopted in the Dots LANE in his own words: 「長文は Markdown で渡す作法を、全 LANE 共通事項として採用」): when text handed to another AI or another room is long, it goes as a Markdown file; a plaintext code block is used only for short handover/cover texts. This refines the code-block convention above — the block is the vehicle for short texts, the file for long ones. Origin: the Graph Engineering briefing handover (2026-12-10), where a long document presented in code blocks drew his 「長文の場合 Markdownで下さい！」. Boundary (YusukeJP, 2026-12-11, Dots LANE): **4,000 characters** — over 4,000 characters goes as a Markdown file; at or under 4,000 a code block is fine. Characters = Unicode character count including newlines; the sender measures and states the count in one line with the handover (e.g. 「全文 ○○文字 ── 基準を超えるためファイルで渡します」). This line is the single owner of the number 4,000 for this convention. Measured grounds (Dots LANE, 2026-12-11): briefing v002 = 12,791 chars / three-layers prompt v001 = 9,566 / sleep prompt v001 = 8,528 (all correctly files); trilogy guide v001 = 1,294 (correctly a code block) — 4,000 separates the past correct cases, and matches the X-post standard's unit (≤4,000).

EOF::AI_MAMMOTH_RUNTIME_MIRROR_CONVENTIONS::v003
