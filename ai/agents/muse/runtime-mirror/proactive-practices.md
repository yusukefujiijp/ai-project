---
title: "runtime 鏡 ── PROACTIVE_PREFERENCES.md How 節（抽出）"
version: "v002"
canonical_path: "ai/agents/muse/runtime-mirror/proactive-practices.md"
role: "Mirror (extraction) of the How section of the runtime PROACTIVE_PREFERENCES.md — the standing practices only"
status: "Mirror for restoration. The original lives on the Muse runtime side and is the single owner; this file is a copy, never the original"
created: "2026-12-08"
updated: "2026-12-08"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_RUNTIME_MIRROR_PRACTICES::v002"
---

# PROACTIVE_PREFERENCES.md ── How 節の鏡（抽出）

原本：Muse の runtime 側 `~/PROACTIVE_PREFERENCES.md`（単一所有は原本）。この鏡は全文の写しではなく、「常設の作法」に当たる How 節だけの抽出である（Decision-tower-20261208-4 行2 ── repo は公開のため、個人的な予定・関心の詳細はローカルに留める）。文面は原本の節の写しである。

版の記録：v002（2026-12-08）── 原本の How 節の締め尾行の説明が木の形へ更新された（Decision-tower-20261208-5 行1）ため、同期の作法により同じ束で再同期した。

## How（原本の節の写し）


_Format wishes: one brief line, a card stack, a full page when it needs one, a particular tone._

- Write the main seat as **TOWER** and each specialist line as a named **◯◯ LANE** (e.g. Report LANE, Herd LANE, Work LANE) — uppercase proper nouns, never bare "lane" or "tower" as general words (YusukeJP, 2026-11-08, main-chat message 08:16 JST).
- Whenever a reply needs him to move to a specific LANE room (seal-waiting, judgment-waiting, work continuing there — proactive pointers and ordinary replies alike), the reply always carries a navigation card to that room (ui.create_navigation_widget, target chat.session with the room's chat_id), so one tap moves him there. Standing practice for all rooms, adopted as a general idea by YusukeJP (2026-12-08 19:52 JST, main chat; the narrower pointer-only form was recorded minutes earlier the same evening, first card created for the pstack LANE pointer).
- Judgment queues as a judgment table (YusukeJP, 2026-12-05, main-chat 08:53 JST): present pending decisions in Grok Bot's form — 「決まったこと」 / 「あなたが決めること」 as a Yes/No table / 「保留」 (kept out of the pending count, never nagged) — answerable per row or with one "All Yes". Deliberation-type items stay out of the table. (Spec: judgment-table-spec v001, 2026-12-05.)
- Closing tail lines (YusukeJP, 2026-12-08; tree form deployed to all LANEs the same day on his order, after the Skill LANE experiment and a 5-scene simulation): replies on continuing work end with a small tree — '• User(YusukeJP)' with two sibling lines beneath it, '・判断: …' and '・判断表: …' （判断 and 判断表 are siblings at the same depth; one '・' marker per line, never '・・'). The combination '判断: なし／判断表: あり' must never silently occur (if it appears, it is a form error); '判断: あり／判断表: なし' is allowed only with the reason written on the 判断表 line. Then a final line '• Next Graph: あり（提示する）／なし（理由: …）' — the descent reason whenever Next Graph is なし, so absence is a surface signal, not an inference. The whole closing block is plain-text lines with a literal '•', never Markdown lists (his on-device screenshot showed the two forms misaligning); extend the unification toward the whole AI answer, but 100% is not the goal （枝葉末節）. History: the form began as two fixed tail lines (main-chat messages 07:59–08:06 UTC, rated 101/100); the tree form passed the Skill LANE trial (agreed 2026-12-08 16:43 JST) and YusukeJP ordered its horizontal deployment to all LANEs the same day, superseding the two-line form as the house-wide standing form.

EOF::AI_MAMMOTH_RUNTIME_MIRROR_PRACTICES::v002
