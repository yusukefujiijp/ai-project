---
title: "Crew Bot の控え — 台帳の形"
canonical_path: "ai/agents/grok-bot/crew/ledger.md"
version: "v001"
created: "2026-12-30"
updated: "2026-12-30"
expected_eof: "EOF::ARK_GROK_BOT_CREW_LEDGER"
---

# 台帳の形

原本は箱の中の `/workspace/crew-logs/ledger.json`。ここには形だけを置く。ひな形は [ledger.template.json](ledger.template.json)。

## 全体

| 項目 | 型 | 意味 |
|---|---|---|
| `version` | 数 | 台帳の形の版。いまは 1 |
| `updated_at` | 文字列 | 最後に更新した時刻（日本時間、オフセットつき） |
| `open_orders` | 配列 | 受けたが、まだ始めていない指示 |
| `running_workers` | 配列 | いま動いている働き手 |
| `failures_unreported` | 配列 | Chief Bot へまだ返していない失敗 |

3つの配列がすべて空なら、巡回は何もせず無音で終える。

## open_orders の1件

| 項目 | 意味 |
|---|---|
| `card_id` | 本人が答えたカードの ID |
| `goal` | 目的（1行） |
| `deadline` | 期限 |
| `write` | 書き込み：なし／下書きPR |
| `received_at` | 指示を受けた時刻 |
| `verified` | Chief Bot のチャット記録で承認を確かめたか |
| `ask_id` | 指示が届いたときの ask の ID（なければ空） |
| `waits_on` | 始める前に待つもの（例：ある PR のマージ）。なければ空 |

## running_workers の1件

| 項目 | 意味 |
|---|---|
| `card_id` | どの指示の働き手か |
| `worker` | 働き手の種類（Codex CLI、サブエージェント、ブラウザ係） |
| `started_at` | 起動した時刻 |
| `timeout_at` | 時間切れの時刻（目安30分、指示に期限があればそちら） |
| `retries` | 再試行した回数（1回まで） |

## failures_unreported の1件

- 返す予定の `CREW-FAIL` の1行と、そのカードIDを持つ

EOF::ARK_GROK_BOT_CREW_LEDGER
