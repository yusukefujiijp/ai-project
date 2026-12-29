---
title: "STR-031 — 判断表スキル（decision-answers）の共有入口"
canonical_path: "control-center/changes/STR-031-decision-answers-skill.md"
version: "v001"
created: "2026-12-05"
updated: "2026-12-05"
date_basis: "Asia/Tokyo (JST); commit references follow GitHub"
role: "Adoption record for a portable Agent Skills entrance to the shared decision-answers instruction"
expected_eof: "EOF::STR_031_DECISION_ANSWERS_SKILL::v001"
---

# STR-031 — 判断表スキル（decision-answers）の共有入口

対象は `yusukefujiijp/ai-project`。基準 commit は `85568226c0c643f53d47bb703054b1342ec198d2`。変更はブランチ上の PR であり、マージは差分確認の後に Chief が行う。

## 意図・訂正・承認

判断表を出す・読むときに使う、薄い共有Skillを `skills/decision-answers/` へ置く。Current Human は判断表 Decision-chief-20261205-18 の #1 を Yes とした（2026-12-05）。ルール本文はスキルへ複製しない。入口から指示文と書式原本を読みに行く。書式原本 `decision-answers.md` と指示文 `decision-answers-prompt.md` は変えない。

## 変更と所有

| 範囲 | 変更・保持 |
|---|---|
| `skills/decision-answers/SKILL.md` | 新規。Agent Skills 形式の薄い入口。name と description のみの frontmatter。手順は複製しない |
| `skills/decision-answers/README.md` | 新規。使い方・起動Query・形成記録の入口。version と expected_eof は v001 |
| `skills/decision-answers/agents/openai.yaml` | 新規。表示名と標準起動文 |
| `skills/README.md` | 一覧に1行追加。掲載を49件へ。version と EOF を v0.60.0 へ |
| `control-center/github/README.md` | 索引の patch 行と STR 一覧に本記録を1行。version と expected_eof を v0.2.14 へ |
| `ai/agents/ai-to-ai-communication/conventions/decision-answers.md`、`decision-answers-prompt.md`、export-manifest.json、AGENTS.md | 変更しない |

## 置き場所

共有Skillsの棚 `skills/decision-answers/` に置いた。既存のトップレベルSkillと同じく、SKILL.md・README.md・agents/openai.yaml を揃える。指示文と書式原本は conventions/ に残し、スキル側は入口だけを持つ。

## 適用した原本

- 基準 commit の `skills/README.md` v0.59.0、`control-center/github/README.md` v0.2.13、既存Skill（`next-step`、`goal`、`ai-graph-mode`）の入口構成。
- [STR-030](STR-030-decision-answers-prompt.md)：どの AI にも貼れる指示文の採用記録。
- [STR-021](STR-021-per-skill-readme-query-migration.md)：各SkillのREADMEが用途・Query・形成記録を所有する方針。

## 確認

- 公開前: 変更は上の表の範囲に限る。version と宣言された expected_eof が実末尾と一致することを、PR の説明に書く。SKILL.md は手順を複製していない。
- 公開後: マージ後に main から原本を再取得して照合する。その照合はこのブランチの作成時点では未了である。個人登録と実利用は未確認のままである。

EOF::STR_031_DECISION_ANSWERS_SKILL::v001
