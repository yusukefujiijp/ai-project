---
title: "STR-030 — 判断表の指示文（どのAIにも貼れる）"
canonical_path: "control-center/changes/STR-030-decision-answers-prompt.md"
version: "v001"
created: "2026-12-05"
updated: "2026-12-05"
date_basis: "Asia/Tokyo (JST); commit references follow GitHub"
role: "Adoption record for a paste-ready instruction that teaches the shared decision-answers convention v002"
expected_eof: "EOF::STR_030_DECISION_ANSWERS_PROMPT::v001"
---

# STR-030 — 判断表の指示文（どのAIにも貼れる）

対象は `yusukefujiijp/ai-project`。基準 commit は `060822acb67ec762f974e1d48bc96334cfec6e71`。変更はブランチ上の PR であり、マージは差分確認の後に Chief が行う。

## 意図・訂正・承認

判断表の共通書式（decision-answers v002）を、リポジトリを読めない AI にも渡せる指示文として置く。Current Human は判断表 Decision-chief-20261205-15 の #1 を Yes とした（2026-12-05）。許された範囲は、新しいファイル1つを PR で追加し、差分を確かめてから Chief がマージすること。原本 `decision-answers.md` v002 は変えない。棚の索引と変更記録は、リポジトリの既存の約束に合わせて更新する。

## 変更と所有

| 範囲 | 変更・保持 |
|---|---|
| `ai/agents/ai-to-ai-communication/conventions/decision-answers-prompt.md` | 新規。どの AI にも貼れる指示文 v001。本文は指示文を枠で囲み、そのままコピーできるようにする |
| `ai/agents/ai-to-ai-communication/conventions/README.md` | 一覧に指示文を1行追加。version と expected_eof を v002 へ |
| `control-center/github/README.md` | 索引の patch 行と STR 一覧に本記録を1行。version と expected_eof を v0.2.13 へ |
| `ai/agents/ai-to-ai-communication/conventions/decision-answers.md`、AGENTS.md、各家の文書、CURRENT.md | 変更しない |

## 置き場所

指示文は共通書式の棚 `ai/agents/ai-to-ai-communication/conventions/` に、原本の隣へ置いた。指示文は書式の複製ではなく、原本を先に読むことと、読めないときの動かし方を書いた貼り付け用の文である。原本と食い違うときは原本に従う。

## 適用した原本

- 基準 commit の `ai/agents/ai-to-ai-communication/conventions/decision-answers.md` v002、同棚 README v001、`control-center/github/README.md` v0.2.12。
- [STR-028](STR-028-decision-answers-convention.md)：共通書式そのものの採用記録。

## 確認

- 公開前: 変更は上の表の範囲に限る。各ファイルの version と、宣言された expected_eof が実末尾と一致することを、PR の説明に書く。指示文の枠内は提示された本文を変えていない。原本 v002 は差分に含まれない。
- 公開後: マージ後に main から原本を再取得して照合する。その照合はこのブランチの作成時点では未了である。指示文を何も知らない AI に貼って確かめることは、この記録の範囲外である。

EOF::STR_030_DECISION_ANSWERS_PROMPT::v001
