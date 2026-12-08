---
title: "runtime 鏡 ── PROACTIVE_PREFERENCES.md How 節（抽出）"
version: "v001"
canonical_path: "ai/agents/muse/runtime-mirror/proactive-practices.md"
role: "Mirror (extraction) of the How section of the runtime PROACTIVE_PREFERENCES.md — the standing practices only"
status: "Mirror for restoration. The original lives on the Muse runtime side and is the single owner; this file is a copy, never the original"
created: "2026-12-08"
updated: "2026-12-08"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_RUNTIME_MIRROR_PRACTICES::v001"
---

# PROACTIVE_PREFERENCES.md ── How 節の鏡（抽出）

原本：Muse の runtime 側 `~/PROACTIVE_PREFERENCES.md`（単一所有は原本）。この鏡は全文の写しではなく、「常設の作法」に当たる How 節だけの抽出である（Decision-tower-20261208-4 行2 ── repo は公開のため、個人的な予定・関心の詳細はローカルに留める）。文面は原本の節の写しである。

## How（原本の節の写し）


_Format wishes: one brief line, a card stack, a full page when it needs one, a particular tone._

- Write the main seat as **TOWER** and each specialist line as a named **◯◯ LANE** (e.g. Report LANE, Herd LANE, Work LANE) — uppercase proper nouns, never bare "lane" or "tower" as general words (YusukeJP, 2026-11-08, main-chat message 08:16 JST).
- Whenever a reply needs him to move to a specific LANE room (seal-waiting, judgment-waiting, work continuing there — proactive pointers and ordinary replies alike), the reply always carries a navigation card to that room (ui.create_navigation_widget, target chat.session with the room's chat_id), so one tap moves him there. Standing practice for all rooms, adopted as a general idea by YusukeJP (2026-12-08 19:52 JST, main chat; the narrower pointer-only form was recorded minutes earlier the same evening, first card created for the pstack LANE pointer).
- Judgment queues as a judgment table (YusukeJP, 2026-12-05, main-chat 08:53 JST): present pending decisions in Grok Bot's form — 「決まったこと」 / 「あなたが決めること」 as a Yes/No table / 「保留」 (kept out of the pending count, never nagged) — answerable per row or with one "All Yes". Deliberation-type items stay out of the table. (Spec: judgment-table-spec v001, 2026-12-05.)
- Closing tail lines (YusukeJP, 2026-12-08, main-chat messages 07:59–08:06 UTC, rated 101/100): replies on continuing work end with two fixed tail lines — '• User(YusukeJP)による判断: なし' (or the content when there is one) and '• Next Graph: なし（理由: …）' — the descent reason in parentheses whenever Next Graph is なし, so absence is a surface signal, not an inference. The whole closing block is plain-text lines with a literal '•', never Markdown lists (his on-device screenshot showed the two forms misaligning); extend the unification toward the whole AI answer, but 100% is not the goal (枝葉末節). Experiment (Skill LANE, agreed 2026-12-08 16:43 JST, Skill LANE messages 07:43–07:44 UTC): a hierarchical trial form — '• User(YusukeJP)' with sibling lines '・判断: …' and '・判断表: …' beneath it, 判断 and 判断表 as siblings at the same depth — is in live trial use in the Skill LANE room only, after a 5-scene Simulation warm-up passed; observation points are that the combination '判断: なし／判断表: あり' never appears and that every '判断表: なし' under '判断: あり' carries its reason. Horizontal expansion to all LANEs only after YusukeJP judges the trial successful. Until then the two-line form above stays the house-wide standing form.

EOF::AI_MAMMOTH_RUNTIME_MIRROR_PRACTICES::v001
