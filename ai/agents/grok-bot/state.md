---
title: "いまの状態（公開してよい範囲）"
canonical_path: "ai/agents/grok-bot/state.md"
version: "v004"
created: "2026-12-01"
updated: "2026-12-30"
expected_eof: "EOF::ARK_GROK_BOT_STATE::v004"
---

# いまの状態

更新: 2026-12-30（日本時間）。公開してよいことだけを書く。詳細なメール作業や私的な言葉は載せない。

## 体制

- Bot の名簿と仕事の振り分けは[憲章の「体制」](charter.md#体制)が原本。担当ごとの役割と操作できる範囲は [bots/ の各役割文書](bots/) で確認する
- 定例と緊急会議の手順は[会議の運び](routines/meeting.md)、ボードの更新担当は[憲章](charter.md)の「判断待ちKANBANボード」で確認する

## 稼働状況

- [Mail Bot](bots/mail.md) は休止中
- [Kaizen Bot](bots/kaizen.md) の定期点検は、実際の稼働時刻が未確認。各回の実施状況は報告や稼働ログで確かめる
- Codex 巡回時の作業分担は、[Codex Bot の役割文書](bots/codex.md)と[巡回依頼文](codex-prompts/patrol.md)で記述が異なる。復元時は両方を確認する
- 旧グループチャットは読み取り専用。新しい投稿はしない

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
- Log Bot は、[憲章](charter.md)の発動条件が実際に起きるまで作らない

## 次の一手

- 会議のあと、このファイルの公開できる部分を更新する
- Codex 巡回で作成された下書き PR の仕分けと、文書の手入れを続ける

改訂 v003（2026-12-30）: Codex Bot の下書き提案（マージは人間の判断待ち）。Kaizen Bot の点検予定は憲章、担当の詳細は bots/kaizen.md を参照するようにし、予定と実施状況を区別した。

改訂 v004（2026-12-30）: Codex Bot の下書き提案（マージは人間の判断待ち）。名簿と担当一覧の再掲をやめ、憲章の「体制」と各役割文書を参照する形にした。休止・保留・点検の未確認事項を残し、Codex の巡回手順の記述が異なる箇所を示した。

EOF::ARK_GROK_BOT_STATE::v004
