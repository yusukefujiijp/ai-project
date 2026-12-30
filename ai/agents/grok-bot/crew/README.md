---
title: "Crew Bot の控え — 入口"
canonical_path: "ai/agents/grok-bot/crew/README.md"
version: "v001"
created: "2026-12-30"
updated: "2026-12-30"
role: "Crew Bot の決まり・ルーティン・台帳・作業記録の控えの入口"
expected_eof: "EOF::ARK_GROK_BOT_CREW_FOLDER"
---

# Crew Bot の控え

Crew Bot の設定と記録を、箱がリセットされても戻せるように置いておく控え。2026-12-30 09:17 JST に、YusukeJP 本人が Crew Bot のチャットで、記憶・記録と、GitHub へのバックアップを頼んだことによる（本人の発言 t7u）。

## 原本と控え

- 役割の正本は `ai/agents/grok-bot/bots/crew.md`（下書き PR #251。main にまだ無いので、ここでは文字で書く）。役割・権限の正本はそちらで、このフォルダは写しと記録を持つ
- 台帳の原本は、箱の中の `/workspace/crew-logs/ledger.json`。ここには形（ひな形）だけを置く
- 作業ごとの記録の原本は、箱の中の `/workspace/crew-logs/<カードID>/`。ここには日ごとの要約を置く
- 正本と控えが食い違ったら、正本に従う

## 中身

| ファイル | 持つもの |
|---|---|
| [rules.md](rules.md) | 働き方の決まり。承認の確かめ方、指示と報告の1行、報告をすぐ渡す決まり |
| [routine.md](routine.md) | 定期ルーティン「Crew 照合前の片付け巡回」の時刻と本文 |
| [ledger.md](ledger.md) | 台帳の項目の説明 |
| [ledger.template.json](ledger.template.json) | 台帳のひな形（空の状態） |
| [logs/2026-12-30.md](logs/2026-12-30.md) | 2026-12-30 の作業記録 |
| [research/2026-12-30-shogi-ai-candidate-ui.md](research/2026-12-30-shogi-ai-candidate-ui.md) | t520u の調査記録（将棋 AI の候補手の見せ方） |

## 置き場所の考え

- 兄弟の Bot は、役割を [bots/](../bots/chief.md) に1ファイルずつ持ち、Bot ごとのフォルダはまだ無い
- 控えの置き場としては、Muse の [runtime-mirror](../../muse/runtime-mirror/README.md)（runtime 側の文書の鏡）が近い形なので、それにならって README を入口にした
- [Grok Bot README](../README.md) の一覧には、まだこのフォルダを載せていない。README は開いている PR #180 が編集中なので、先着優先で触っていない

## 置かないもの

- [Grok Bot README](../README.md#置いてはいけないもの) に従う。トークン、鍵、Bot の内部ID、本人の言葉のそのままの引用は置かない
- リポジトリの clone や、調査で集めた元ページの写しは置かない

EOF::ARK_GROK_BOT_CREW_FOLDER
