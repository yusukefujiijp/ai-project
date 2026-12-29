---
title: "Grok Bot — 判断表の家の層"
canonical_path: "ai/agents/grok-bot/decision-table.md"
version: "v002"
created: "2026-12-05"
updated: "2026-12-29"
change_record: "../../../control-center/changes/STR-028-decision-answers-convention.md"
role: "Grok Bot house layer for the shared human decision format"
expected_eof: "EOF::ARK_GROK_BOT_DECISION_TABLE::v002"
---

# 判断表（Grok Bot）

判断表の書式、タップカードの添え方、未回答を含む答えの読み方は、共通の正本 [human-decisions.md](../ai-to-ai-communication/conventions/human-decisions.md) に従う。

Grok Bot の家では、次だけを足す。

- 表と本文は日本語にする。
- チャットには、普通のテキスト表で出す。
- 出し手の名前は、bot ごとの短い名前にする（chief など）。
- [会議](routines/meeting.md) で未決を古い順に載せるときも、この書式を使う。

改訂 v002（2026-12-29）: Codex Bot の下書き提案（マージは人間の判断待ち）。共通書式の参照先を統合後の正本に切り替え、旧版の指定を外した。

EOF::ARK_GROK_BOT_DECISION_TABLE::v002
