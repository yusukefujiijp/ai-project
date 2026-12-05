---
title: "STR-027 — q 短縮入力規約の引退"
canonical_path: "control-center/changes/STR-027-q-keybindings-retirement.md"
version: "v001"
created: "2026-12-05"
updated: "2026-12-05"
date_basis: "Asia/Tokyo (JST); commit references follow GitHub"
role: "Retirement record for the q shorthand convention — living routes removed, historical records frozen, stub kept at the old path"
expected_eof: "EOF::STR_027_Q_KEYBINDINGS_RETIREMENT::v001"
---

# STR-027 — q 短縮入力規約の引退

対象は `yusukefujiijp/ai-project`。基準 commit は `54d16512fc2ca8314eed22f5ff6987af45c33a97`。変更はブランチ上の PR であり、main へのマージは Human が行う。

## 意図・訂正・承認

keybindings/（q 短縮入力の規約 v001）を引退する。理由は、自然言語の依頼の方が回答品質が良く、q は実運用でほぼ使われなかったため。Current Human は判断表 Decision-chief-20261205-11 を All Yes とし、このブランチ PR を承認した。マージは Human が行う。

過去の記録に出てくる q は、当時の意味（v001）のまま読む。新しい意味で読み替えない。v001 の本文は git 履歴と固定 commit `54d16512fc2ca8314eed22f5ff6987af45c33a97` から辿る。

## 変更と所有

| 範囲 | 変更・保持 |
|---|---|
| `keybindings/README.md` | v001 本文を引退案内 v002 に置換。ファイルは削除しない。過去の handoff が `blob/main` のこのパスを指しているため |
| `keybindings/examples.md` | 削除。v001 の判定例は同じ固定 commit から辿る |
| `AGENTS.md` | 起動時の必読を引退の1行に置換。アンカー `ark-keybindings` は残す。Role Map の行と、短縮入力で Next Query を採用する文を削除。front matter は v004.21-candidate。過去の patch 記録は不変 |
| `README.md` | 起動時に原本へ進む文と、発見表の keybindings 行を削除。過去の `keybindings_entry_addition` は不変 |
| `ark-project/ark100-199/ark114_harness/INSTRUCTIONS.md` | 文脈復元時にキーバインディング原本へ進む1文だけを削除。版と EOF は v001 のまま |
| `control-center/github/README.md` | 索引の patch 行と STR 一覧に本記録を1行追加 |
| HISTORICAL 53行、`control-center/github/PLAN.md`、`skills/`、`prompts/`、`ai/agents/ai-to-ai-communication/` | 変更しない |

## 棚卸し（根拠）

基準 commit で、`keybindings` 文字列と、q 短縮入力に意味として触れる行を全数確認した。分類は LIVING 9／SELF 2／HISTORICAL 53／UNKNOWN 0。偽陽性 174（herd-cards の base64 が 160、質問 id の `q-` が 14）。この PR が書き換えるのは LIVING 9 と SELF 2 だけである。HISTORICAL は凍結する。

次の2点を、文書の変更と実設定の変更として分ける。

- (a) `skills/next-step/SKILL.md` と `skills/plan-mode/SKILL.md` の本文は変えない。両者が参照する AGENTS §6.2 から、短縮入力で Next Query を採用する経路は消える。
- (b) ark114 の指示文が外部サービスの Project 設定に貼られている場合、その設定は repo の変更では変わらない。貼り替えは Human の手作業が別途必要である。

後続予定: 判断表の書式を `ai/agents/ai-to-ai-communication/conventions/` に新設する作業は、別 PR である。

## 適用した原本

- 基準 commit の AGENTS.md、root README.md、keybindings/README.md v001、keybindings/examples.md v001、ark114 の INSTRUCTIONS.md。
- [STR-026](STR-026-board-consolidation-into-ai-to-ai-communication.md)：旧住所を案内だけ残し、歴史的参照は書き換えない先例。

## 確認

- 公開前: 変更は上の表の範囲に限る。HISTORICAL の本文、PLAN、skills、prompts、ai-to-ai-communication は差分に含めない。各変更ファイルの version と、宣言された expected_eof が実末尾と一致することを、PR の説明に書く。
- 公開後: Human のマージ後に、main から引退案内・STR-027・索引の1行を再取得して照合する。その照合はこのブランチの作成時点では未了である。外部 Project 設定への貼り替えも未了である。

EOF::STR_027_Q_KEYBINDINGS_RETIREMENT::v001
