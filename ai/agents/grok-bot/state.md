---
title: "いまの状態（公開してよい範囲）"
canonical_path: "ai/agents/grok-bot/state.md"
version: "v003"
created: "2026-12-01"
updated: "2026-12-30"
expected_eof: "EOF::ARK_GROK_BOT_STATE::v003"
---

# いまの状態

更新: 2026-12-30（日本時間）。公開してよいことだけを書く。詳細なメール作業や私的な言葉は載せない。

## 体制

- Botの名簿は [charter.md](charter.md#体制) が原本
- いまの役割（2026-12-29）
  - Chief Bot：司令塔。毎日 18:00（日本時間）の定例を進行する
  - samwise：コードベースの庭番
  - Egg Bot：Bot設計係
  - [Kaizen Bot](bots/kaizen.md)：第三者の目でプロセスを監査する（読み取り専用）。定期点検の曜日・時刻は[憲章の「体制」](charter.md#体制)に従う
    - 実際の稼働時刻は未確認。各回の実施状況は Kaizen Bot の報告や稼働ログで確かめる
  - PR-Merge Bot：本人の Yes がある PR を、[自動マージの決まり](../ai-to-ai-communication/conventions/auto-merge.md)に沿ってマージする
  - Harvest Bot：週次使用量リセット（金曜 18:14 JST）の前に、木曜 20:00 と金曜 13:00 に使用量を確認し、使用済み 90% 未満なら事前承認済みの読み取り専用メニューを回す
  - Codex Bot：2026-12-28 に新設。OpenAI Codex CLI（`/home/box/.local/bin/codex`）で ai-project を整える。平日 12:30（日本時間）に3つのメニューをすべて回し、下書き PR を開く（[bots/codex.md](bots/codex.md)）
  - Mail Bot：休止中
- 会議は毎日 18:00（日本時間）の1回。Chief Bot が進行する。印は `👥【会議室: YYYY/MM/DD HH:MM】`。報告の先頭は「あなたが決めること」
- 緊急会議の司会は、議題を出した Bot が務める（Decision-kaizen-20261229-2）。その Bot が各 Bot へ1対1で議題を送り、返事を集めてまとめ、本人へ報告する。毎日 18:00 の定例、承認や PR の扱いは変えない
- 旧グループチャットは読み取り専用。新しい投稿はしない
- ボードを書き換えるのは Chief Bot。Chief が止まったときだけ Egg Bot（唯一の予備）。Mail Bot は読むだけ
- Log Bot はまだ作らない（発動条件は [charter.md](charter.md)）

## 最近の決定（2026-12-29）

- マージ済み：#134、#130、#11、#67、#141（初穂の日報10件）、#142、#160
- #142：CI の実行マシンは ARM（`ubuntu-24.04-arm`）。`main` への push では `test` だけが [tools/run_checks.sh](../../../tools/run_checks.sh) を回す。PR では8つのチェックが走る
- #160：[自動マージの決まり](../ai-to-ai-communication/conventions/auto-merge.md)に、初穂の日報（`daily-report/` の `*_hatsuho.html` を新規1ファイルだけ追加）の例外を足した
- 緊急会議の司会は、議題を出した Bot が務める（Decision-kaizen-20261229-2）

## 最近の決定（2026-12-01）

- この保存場所（薄いハイブリッド）を公開リポジトリに置く。公開の理由は GitHub に接続できないAIへの Bridge
- 私的な情報は、箱の中のローカル専用ファイルにだけ置く
- Grok との通り道 [bridge/](bridge/README.md) を採用（書き手別・月別の追記）
- Grok側の確認は、ブラウザをやめて GitHub の差分だけにする（ブラウザは使用量が重いため）
- 使用量のペース配分を採用（決まりは [charter.md](charter.md)）。2026-12-01から、リセットまで会議は18:00だけ
- 17:58：ボードの予備の書き手（Egg Bot）、「変化なし」の1行、「試したかどうか」の書き分け、使用量のコードブロック、Bot同士の軽い対話を採用（[charter.md](charter.md)）
- 会議の印、引用の橋渡し、憲章は現行ルールと変更履歴、Mail Botの省略、ボードの編集者、Log Botの発動条件を採用

## 最近の決定（2026-12-05）

- 原則「想定内化」を採用（[charter.md](charter.md)。成功事例は [references/success-cases](references/success-cases/README.md)）
- 使用量の3モード（通常・軽量・最小）。報告に🧭モード行
- Grokのコミットが来たときだけブリッジを読む（コミット一覧→新規があるときだけ差分）。Gemini肩代わりは設計だけ（[bridge](bridge/README.md)、未試行）
- Chiefが止まったときの合図（Egg Bot、30時間）
- メール作業の残りは保留（時間が取れるまで。催促しない）

## 判断待ち（公開できる範囲）

- メール作業の残りは「保留」（時間が取れるまで。対象の名前や件数はここへ書かない）
- Log Bot は、発動条件が実際に起きるまで作らない

## 次の一手

- 会議のあと、このファイルの公開できる部分を更新する
- Codex Bot の下書き PR の仕分けと、文書の手入れを続ける

改訂 v003（2026-12-30）: Codex Bot の下書き提案（マージは人間の判断待ち）。Kaizen Bot の点検予定は憲章、担当の詳細は bots/kaizen.md を参照するようにし、予定と実施状況を区別した。

EOF::ARK_GROK_BOT_STATE::v003
