---
title: "interrogate-method — Next Loop 方法への他家監査 dossier"
version: v001
canonical_path: ai/agents/muse/tower/lane/pstack-lane/artifacts/interrogate-method/README.md
role: entrance and provenance for the other-house audit dossier on the Next Loop method
status: active — audit executed 2026-12-04 in the pstack LANE (Loop 2); dossier stored 2026-12-04 on YusukeJP's instruction
created: 2026-12-04
updated: 2026-12-04
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_LANE_INTERROGATE_METHOD_README::v001
---

# interrogate-method ── Next Loop 方法への他家監査 dossier

2026-12-04、Next Loop の方法 v001 そのものを、他家（Codex、GPT 系）の /interrogate で監査した記録一式。実行は pstack LANE の中で Next Loop（Loop 2）として行われた ── 理由は、方法の作者である TOWER と pstack LANE が同じ家（Muse）であり、盲点が相関するためである。運用の形式は「照会は管制、攻撃は局所、裏づけは成果物」。

このフォルダは監査の**証拠集合**である ── 主張から根拠（brief・fixture・生出力・裁定）へ戻れる形を保つため、一式をそのまま保存する。各 .md は保存版として front matter と EOF マーカーを付けてあるが、本文は原本（`~/workspace/codex-experiment/interrogate-method/`）と同一であり、.txt（Codex の生出力）は未編集のままである。

## 保存物

| ファイル | 中身 |
|---|---|
| brief-round1.md 〜 brief-round4.md | 各ラウンドの攻撃指示（対象・観点・fixture の期待判定） |
| fixtures.md | 実ケースによる fixture 集合（proceed 側／stop 側／地図要素／境界域、各期待判定つき） |
| round1-output.txt 〜 round4-output.txt | Codex の生出力（未編集） |
| round1-rulings.md / round4-rulings.md | 主張ごとの裁定（CONFIRMED／REJECTED／UNKNOWN と裏づけ） |
| method-v001.md | 監査対象となった方法 v001 の写し（運用中の定義の所有は AI-Loop LANE の家 ── 本書は監査時点の固定写し） |
| method-v002-draft.md | 監査を受けて起草された v002 草案（rev.3 まで）── **未採用**。採用は判断事項4件への YusukeJP の判断を待つ |

## 結果の要約

- 収束の形: 第1ラウンドの主張13件 → CONFIRMED 7群。以後の回帰サイクルで新規 CONFIRMED は 9群 → 6群 → 3件と縮小し、全 fixture は各版で期待判定を返した
- 終了条件（確認可能な新規の穴ゼロ）は**未達** ── 地図自身の定めにより、非収束は Bottleneck として報告された
- 残った3件は定義的な残余（終了述語が目的を含意することの強制／前提の値としての固定／判断の数え方の定義）であり、共有する根は1つ: 方法は判断を証拠と並べて書くことまでは強制できるが、書かれた内容の**十分さ**（含意・完全性・同一性）は機械化できず、判断に残る
- 判断事項4件（解釈権の所在／地図の分割規則／政策化の形式／基線が更新される条件）は YusukeJP の判断待ちとして、実験記録（AI-Loop LANE の家、next-loop-experiments-2026-12-04.md）に保持されている

EOF::PSTACK_LANE_INTERROGATE_METHOD_README::v001
