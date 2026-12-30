---
title: "Grok Bot — Ark Projectチームの復元入口"
canonical_path: "ai/agents/grok-bot/README.md"
version: "v007"
created: "2026-12-01"
updated: "2026-12-30"
role: "Grok Bot team save/restore after unexpected box reset"
expected_eof: "EOF::ARK_GROK_BOT_HOME::v007"
---

# Grok Bot

箱がリセットされても、[Botチーム](charter.md#体制)が文脈を取り戻すための入口。
Ark全体の意味は [ARK.md](../../../ARK.md) と [Home](../../../README.md)、共通の判断契約は [AGENTS.md](../../../AGENTS.md)、Grok本体の庭は [platforms/grok](../../platforms/grok/README.md) が所有する。ここはGrok Botチームの運用だけを持つ。

## なぜ公開か

このフォルダは、意図して公開リポジトリに置く。GitHubに接続できないAIへ情報を渡す Bridge だからである。公開してよい運用と決まりだけを書く。

## リセット後に読む順

1. このREADME（置いてはいけないものと、なぜ公開かを確認する）
2. [charter.md](charter.md) で目的・関所・Ark Loop を読み、[憲章の名簿](charter.md#体制)で自分の担当を確認する
3. [state.md](state.md) で現在の担当と稼働状態、判断待ちと次の一手を確認する
4. [bots/](bots/) から自分の担当に該当する役割文書を読み、操作できる範囲を確認する。該当する文書がなくても、別のBotの権限は使わない
   - 会議の手順が必要なら [routines/meeting.md](routines/meeting.md) を読む
5. 憲章スキルと会議ルーチンを、この原本から箱へ戻す
6. 私的な情報（メールアドレスなど）が要るときは、箱の中のローカル専用ファイルを使う。中身はGitHubに無い
7. 旧「Ark Project 会議室」へは投稿しない（読み取り専用・廃止の流れ）

Grok（grok.com）は [state.md](state.md) を最初に読み、次に [bridge/](bridge/README.md) の `from-grok-bot/` 今月分の末尾を読む。

## ファイル

| 原本 | 持つもの |
|---|---|
| このREADME | 入口、復元手順、なぜ公開か、置いてはいけないもの |
| [charter.md](charter.md) | チーム憲章（現行ルールと変更履歴） |
| [state.md](state.md) | いまの状態（公開してよいことだけ） |
| [bots/](bots/) | Botごとの役割と操作できる範囲 |
| [crew/](crew/README.md) | Crew Bot の控え：働き方の決まり・巡回・台帳ひな形・作業記録 |
| [chief/](chief/README.md) | Chief Bot の控え：働き方の決まり・その日の決定・記録 |
| [slack/](slack/README.md) | Slack Bot の手順書：#ark-codex での Codex Cloud 連携と読み取り試験 |
| [routines/meeting.md](routines/meeting.md) | 毎日18:00の会議の運び |
| [bridge/](bridge/README.md) | Grok（grok.com）との通り道。書き手別・月別の追記 |
| [references/success-cases/](references/success-cases/README.md) | Grok Botチームの成功事例（想定内化 ほか） |
| [Grokのカスタム指示](../../platforms/grok/instructions.md) | 正本はGrokの庭。ここはリンクだけ |

## 後から足す場所（今は作らない）

- 会議やカイゼンが溜まったら `log/`（月ごとのファイル、追記専用。将来の Log Bot の受け皿）
- 公開してよい原本資料が出てから `raw/`（LLMは書き換えない）
- 新しい公式Botは、関所を通してから `bots/` に1ファイル

## 置いてはいけないもの

- メール本文、配信停止の対象一覧、個人のメールアドレス
- パスワード、鍵、トークン、ワンタイムコード
- ユーザーの私的な言葉のそのままの引用
- カード・銀行・行政など機微な記録
- キャンバスのURLや内部ID、Botの内部ID

ボット向けの私的な情報は、箱の中の分かりやすい名前のローカル専用ファイルにだけ置く。その中身はGitHubに書かない。

書き方は短い箇条書きと表。KISS / DRY / YAGNI / Lean / SRP。

改訂 v003（2026-12-29）: Codex Bot の下書き提案（マージは人間の判断待ち）。復元手順とファイル一覧のリンクを `bots/` に直し、担当と稼働状態を確認してから自分の役割文書を読む手順を明記した。

改訂 v004（2026-12-30）: ファイル一覧に `crew/`（Crew Bot の控え：働き方の決まり・巡回・台帳ひな形・作業記録）を足した。`crew/` は main にまだ無いので、リンク切れにならないよう文字で書いた。

改訂 v005（2026-12-30）: Codex Bot の下書き提案（マージは人間の判断待ち）。ファイル一覧に `chief/` を追加した。

改訂 v006（2026-12-30）: ファイル一覧に `slack/` を追加し、Slack 連携の手順書の場所を示した。

改訂 v007（2026-12-30）: Codex Bot の下書き提案（マージは人間の判断待ち）。ファイル一覧の `crew/`・`chief/`・`slack/` から各フォルダの README へ直接リンクした。

EOF::ARK_GROK_BOT_HOME::v007
