---
title: "振り分け表（動詞 → 持ち主の Bot）"
canonical_path: "ai/agents/grok-bot/bots/_routing-table.md"
version: "v001"
created: "2026-12-30"
updated: "2026-12-30"
expected_eof: "EOF::ARK_GROK_BOT_ROUTING_TABLE"
---

# 振り分け表（動詞 → 持ち主の Bot）

- 仕事の動詞ごとに、持ち主の Bot を1つだけ書く
- 根拠は、いまの `bots/*.md` に書いてあることだけ。書いていないことは足さない
- 2つ以上の Bot が同じ動詞を持つように読めるものは、持ち主を決めずに「重なり（要判断）」に置く
- 出どころ：本人の Yes（Chief Bot のチャットのカード t550s2887、2026-12-30 10:03 JST「実装に進める」）
- Bot の名簿の原本は [charter.md](../charter.md) の「体制」。この表は名簿ではなく、動詞と持ち主の対応だけを持つ

## 動詞と持ち主

| 動詞 | 持ち主の Bot | 根拠 |
|---|---|---|
| 受付・判断・カード | Chief Bot | [chief.md](chief.md)「役割（2026-12-30 から）：受付・判断・カード・振り分けと、12:00 と 18:00 のまとめ照合」 |
| 振り分け | Chief Bot | [chief.md](chief.md) 同じ行と「振り分け」の節。[crew.md](crew.md)「しないこと：判断・承認・振り分け（Chief Bot の仕事）」 |
| 照合（12:00・18:00） | Chief Bot | [chief.md](chief.md)「12:00 と 18:00 のまとめ照合」。[crew.md](crew.md)「照合は Chief Bot が 12:00 と 18:00 にまとめて行う」 |
| 手作業・下書き PR（指示あり） | Crew Bot | [crew.md](crew.md)「唯一の仕事：…臨時の働き手を起動して片付け、成果を下書き PR か記録に残して…」「Crew Bot＝指示があったときに片付ける」 |
| 定時の整理整頓パトロール | Codex Bot | [codex.md](codex.md)「唯一の仕事：OpenAI Codex CLI で … 整理整頓し、下書き PR を開く」。[crew.md](crew.md)「Codex Bot＝定時の整理整頓パトロール」 |
| マージ | PR-Merge Bot | [pr-merge.md](pr-merge.md)「唯一の仕事：…PR を … マージまで運ぶ」。[chief.md](chief.md)「マージ｜PR-Merge Bot」 |
| 会議記録 | Scribe Bot | [chief.md](chief.md)「会議の記録｜Scribe Bot」。[crew.md](crew.md)「緊急会議の記録（Scribe Bot）」。Scribe Bot の役割文書は `bots/` にない |
| 運用監査 | Kaizen Bot | [kaizen.md](kaizen.md)「第三者の目で、Ark Project の進め方を読み取り専用で点検する」。[crew.md](crew.md)「運用監査（Kaizen Bot）」 |
| Bot 設計 | Egg Bot | [egg.md](egg.md)「Bot設計係」 |
| PR 庭師 | samwise | [pr-merge.md](pr-merge.md)「samwise：自分で見つけた雑草の PR を、自分で回す」。samwise の役割文書は `bots/` にない |
| 使用枠の収穫 | Harvest Bot | [harvest.md](harvest.md)「唯一の仕事：…余剰枠を成果物に変えて YusukeJP へ届ける」 |
| メール | Mail Bot | [mail.md](mail.md)「メール専任。メールの判断は、すべて Mail Bot のチャットで行う」 |

## 重なり（要判断）

| 動詞 | かかわっている Bot | 根拠 | なぜ重なりに見えるか |
|---|---|---|---|
| Codex 起動 | Codex Bot／Crew Bot | [codex.md](codex.md)「道具：Codex CLI」。[crew.md](crew.md)「仕分けの決まり：Crew Bot が … runner.py を … 直接起動する」 | Codex Bot は Codex CLI で定時パトロールをし、Crew Bot も指示の仕事で runner.py を直接起動する。chief.md は「Codex への直接の指示は、Codex Bot に移した」と書く |
| 下書き PR（きっかけを問わない） | Codex Bot／Crew Bot／PR-Merge Bot | [codex.md](codex.md)「下書き PR は開いてよい」。[crew.md](crew.md)「直したら下書き PR にする」。[pr-merge.md](pr-merge.md)「PR を作るとき」 | crew.md は Codex Bot と Crew Bot の境目を「中身ではなく、きっかけ（定時か、本人のカードIDつきの指示か）」とする。きっかけで分ければ持ち主は分かれるが、動詞だけでは1つに決まらない |
| リポジトリの監査 | Kaizen Bot／Harvest Bot | [kaizen.md](kaizen.md)「読み取り専用のプロセス監査」。[harvest.md](harvest.md) 待機メニュー「②リポジトリ・運用監査（…事後レッドチーム監査も、この②に収まる）」 | Harvest Bot の余剰枠メニューにも監査がある。Kaizen Bot の運用監査と範囲が重なるかは、文書だけでは決まらない |

## この文書の扱い

- `bots/` の文書は権限文書。この文書の変更は、必ず人のカードで決めてからマージする

EOF::ARK_GROK_BOT_ROUTING_TABLE
