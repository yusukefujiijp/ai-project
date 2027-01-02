---
title: "振り分け表（動詞 → 持ち主の Bot）"
canonical_path: "ai/agents/grok-bot/bots/_routing-table.md"
version: "v006"
created: "2026-12-30"
updated: "2027-01-02"
expected_eof: "EOF::ARK_GROK_BOT_ROUTING_TABLE"
---

# 振り分け表（動詞 → 持ち主の Bot）

- 仕事の動詞ごとに、持ち主の Bot を1つだけ書く
- 根拠は、いまの `bots/*.md` に書いてあること。役割文書が `bots/` にない Bot は、ほかの Bot の役割文書の記述を根拠にし、「bots/*.md なし・他文書から」と書く
- 同じ仕事に2つ以上の Bot がかかわるように読めるものは、きっかけや中身で動詞を分けて、それぞれ持ち主を1つにする
- 出どころ：本人の Yes（Chief Bot のチャットのカード t550s2887、2026-12-30 10:03 JST「実装に進める」）
- Bot の名簿の原本は [charter.md](../charter.md) の「体制」。この表は名簿ではなく、動詞と持ち主の対応だけを持つ

## 動詞と持ち主

| 動詞 | 持ち主の Bot | 根拠 |
|---|---|---|
| 受付・判断・カード | Chief Bot | [chief.md](chief.md)「役割（2026-12-30 から）：受付・判断・カード・振り分けと、12:00 と 18:00 のまとめ照合」 |
| 振り分け | Chief Bot | [chief.md](chief.md) 同じ行と「振り分け」の節。[crew.md](crew.md)「しないこと：判断・承認・振り分け（Chief Bot の仕事）」 |
| 照合（12:00・18:00） | Chief Bot | [chief.md](chief.md)「12:00 と 18:00 のまとめ照合」。[crew.md](crew.md)「照合は Chief Bot が 12:00 と 18:00 にまとめて行う」 |
| 大きな仕事を部下の Bot に分けて渡す | Engineering Lead Bot | [engineering-lead.md](engineering-lead.md)「呼ぶとき」。部下の Bot が2体以上要る仕事、PR が2本以上に分かれる仕事、または本人が「Lead へ」と言った仕事を Chief Bot から受ける |
| 手作業（指示あり） | Crew Bot | [crew.md](crew.md)「唯一の仕事：…臨時の働き手を起動して片付け…」「Crew Bot＝指示があったときに片付ける」 |
| 頼まれ仕事の起動 | Crew Bot | [crew.md](crew.md)「仕分けの決まり：Crew Bot が … runner.py を … 直接起動する」 |
| 頼まれ仕事の下書きPR | Crew Bot | [crew.md](crew.md)「成果を下書き PR か記録に残して」「Crew Bot＝指示があったときに片付ける」 |
| 定時の整理整頓パトロール | Codex Bot | [codex.md](codex.md)「唯一の仕事：Codex の起動係。OpenAI Codex CLI を起動して … 整理整頓し、下書き PR を開く」。[crew.md](crew.md)「Codex Bot＝定時の整理整頓パトロール」 |
| 巡回の起動 | Codex Bot | [codex.md](codex.md)「道具：Codex CLI」「平日 12:30 JST：読み取り専用の整理整頓メニュー3つをすべて回す」 |
| 巡回で見つけた直しの下書きPR | Codex Bot | [codex.md](codex.md)「下書き PR は開いてよい」。[crew.md](crew.md)「実行役 runner.py が Codex CLI で直して、下書き PR まで出す」 |
| PR レビュー（既定） | Codex Bot | [codex.md](codex.md) の Codex（runner の `--mode audit`） |
| PR レビュー（本人か Chief Bot が samwise を名指ししたときだけ） | samwise（bots/*.md なし・他文書から） | [codex.md](codex.md) |
| 承認済みの一覧のマージ | Codex Bot | [Chief Bot](chief.md#マージの頼み方) が `merge-queue` に置いた一覧を [Codex Bot](codex.md#権限) が `merge_approved.py --apply` で回す |
| 指定された内容での PR 作成 | PR-Merge Bot | 指示元 Bot から[所定の作業指示](pr-merge.md#作業指示5行の定型)を受けたときだけ、本人と指示元 Bot が決めたファイルと文面をそのまま使う。作成条件は [pr-merge.md「PR を作るとき」](pr-merge.md#pr-を作るとき)を参照 |
| マージで止まった PR の手作業と例外 | PR-Merge Bot | 作業指示だけではマージせず、[pr-merge.md「マージの承認は自分で確かめる」](pr-merge.md#マージの承認は自分で確かめる)に従う |
| 会議記録 | Scribe Bot（bots/*.md なし・他文書から） | [chief.md](chief.md)「会議の記録｜Scribe Bot」。[crew.md](crew.md)「緊急会議の記録（Scribe Bot）」 |
| 週次の第三者監査 | Kaizen Bot | [kaizen.md](kaizen.md)「第三者の目で、Ark Project の進め方を読み取り専用で点検する」「週1回の定期点検」。[crew.md](crew.md)「運用監査（Kaizen Bot）」 |
| Bot 設計 | Egg Bot | [egg.md](egg.md)「Bot設計係」 |
| PR 庭師 | samwise（bots/*.md なし・他文書から） | [pr-merge.md](pr-merge.md)「samwise：自分で見つけた雑草の PR を、自分で回す」 |
| 使用枠の余りで待機メニューを回す | Harvest Bot | [harvest.md](harvest.md)「唯一の仕事：…事前承認済みの読み取り専用「待機メニュー」から作業を選んで余剰枠を成果物に変えて…」。監査ではない |
| メール | Mail Bot | [mail.md](mail.md)「メール専任。メールの判断は、すべて Mail Bot のチャットで行う」 |
| 使用量・クレジット・ダッシュボード | Usage Bot | [usage.md](usage.md)「唯一の仕事：Grok Bot の週の使用率、Codex の残量、ChatGPT のクレジットを毎晩見張ってダッシュボードを更新し…」 |
| Slack との橋渡し | Slack Bot | [slack.md](slack.md)「Slack（arkprojecttalk）の耳と口として、Codex への依頼を `#ark-codex` に投稿し、返ってきた結果を Chief Bot へ、Bot たちの報告を `#ark-board` へ、それぞれ1行で橋渡しする」 |
| 残作業の状態の管理 | Digest Bot（bots/*.md なし・他文書から） | [charter.md「体制」](../charter.md#体制)「Ark Project 全 Bot の残作業の「状態」の持ち主として、毎晩の締めで未分類ゼロにし、残作業を翌日に持ち越さない」 |
| pstack と @poteto の研究 | pstack Bot（bots/*.md なし・他文書から） | [charter.md「体制」](../charter.md#体制)「Lauren Tan（@poteto）さんの発信と pstack の更新を深く読み、Ark Project に当てはめて、採り入れるかどうかの案を推薦度つきで Chief Bot へ返す」 |

## この文書の扱い

- `bots/` の文書は権限文書。この文書の変更は、必ず人のカードで決めてからマージする

改訂 v002（2026-12-30）: Codex Bot の下書き提案（マージは人間の判断待ち）。PR-Merge Bot の担当を、所定の作業指示に基づく指定内容の PR 作成と、承認済みの既存 PR のマージに分けた。

改訂 v003（2026-12-30）: PR レビューの既定と承認済み一覧のマージを Codex Bot に移し、例外を分けた（本人カード t594s3143、19:47 JST）。

改訂 v004（2026-12-30）: Engineering Lead Bot の担当と呼ぶ条件を追加した（本人 t130u・Chief t638s3320）。

改訂 v005（2027-01-02）: 本人カード t718s3802 により、「使用量・クレジット・ダッシュボード」の持ち主を Usage Bot とする行を足し、Codex Bot の根拠の文を合わせた。

改訂 v006（2027-01-02）: 本人カード t732s3873 により、Slack Bot、Digest Bot、pstack Bot の行を足した。

EOF::ARK_GROK_BOT_ROUTING_TABLE
