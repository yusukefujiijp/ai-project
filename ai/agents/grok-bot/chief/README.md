---
title: "Chief Bot の控え — 入口"
canonical_path: "ai/agents/grok-bot/chief/README.md"
version: "v001"
created: "2026-12-30"
updated: "2026-12-30"
role: "Chief Bot の決まり・今日決めたこと・記録の控えの入口"
expected_eof: "EOF::ARK_GROK_BOT_CHIEF_FOLDER"
---

# Chief Bot の控え

Chief Bot の決まりと記録を、箱がリセットされても戻せるように置いておく控え。2026-12-30 09:32 JST に、YusukeJP 本人が Chief Bot のチャットで、Chief Bot が深化・進化したので GitHub の Chief Bot 用バックアップも修正・改善するよう頼んだことによる（本人の発言 t528u）。

## 原本と控え

- 役割の正本は [bots/chief.md](../bots/chief.md)。役割・権限の正本はそちらで、このフォルダは写しと記録を持つ
- 振り分けの方向と Bot の名簿の原本は [charter.md](../charter.md) の「体制」
- 正本と控えが食い違ったら、正本に従う

## 中身

| ファイル | 持つもの |
|---|---|
| [rules.md](rules.md) | 働き方の決まり。役割、振り分け、マージの頼み方、カード、報告の受け方 |
| [decisions-2026-12-30.md](decisions-2026-12-30.md) | 2026-12-30 に本人が決めたことと、その出どころの時刻 |
| [logs/2026-12-30.md](logs/2026-12-30.md) | 2026-12-30 の記録 |

## 置き場所の考え

- 兄弟の Bot は、役割を [bots/](../bots/chief.md) に1ファイルずつ持つ
- Bot ごとの控えフォルダは、Crew Bot の控え `ai/agents/grok-bot/crew/`（下書き PR #254。main にまだ無いので、ここでは文字で書く）と同じ形にした
- [Grok Bot README](../README.md) の一覧には、まだこのフォルダを載せていない。README は開いている PR #180 が編集中なので、先着優先で触っていない

## 置かないもの

- [Grok Bot README](../README.md#置いてはいけないもの) に従う。トークン、鍵、Bot の内部ID、本人の言葉のそのままの引用は置かない
- リポジトリの clone は置かない

EOF::ARK_GROK_BOT_CHIEF_FOLDER
