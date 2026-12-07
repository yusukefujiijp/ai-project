---
title: "Case 006 ── $save スキルの AI-Agent／AI-Graph 時代への改訂"
version: "v001"
canonical_path: "ai/agents/muse/tower/lane/skill-lane/cases/006_save-agent-era-revision.md"
role: "Case record for the Skill LANE: revision of the shared save skill — two phases of saving, two forms of the startup Query, and completion criteria connected to the house verification gate"
status: "completed 2026-12-08 in the Skill LANE — the room's first case after its reopening; drafted on the Ops LANE's handoff, judged by YusukeJP (All Yes on the four judgment tasks), executed as a Next Graph on his seal"
created: "2026-12-08"
updated: "2026-12-08"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_SKILL_LANE_CASE_006::v001"
---

# Case 006 ── $save スキルの AI-Agent／AI-Graph 時代への改訂

$save は ChatGPT で始まった、AI-Agent が存在しなかった時代の産物である ── YusukeJP のこの指摘が、閉じていた本レーンの再開条件（新しいスキルの修正・改善の Case の到来）を成就させた。本書は、その改訂の記録である。

## 1. 検出（Ops LANE の評価を、原文で裏づけた）

Ops LANE が原本（skills/save/SKILL.md 63行・README.md 53行）を全文読んで挙げたズレ3点を、本レーンで原文と照合した（ローカル写しと repo 原本の blob 一致も確認した）。

- ズレ1「保存が出来事になっている」── スキルは保存依頼を受けるたびに権限確認から始まる一件の手順として設計されている。AI-Agent の実践では記録は実行の最中に書き続けられ、$save の実働は最後の公開に縮んでいる。
- ズレ2「受け手が他人前提」── README の起動Query は、案件の文脈を一件の転送本文へ全て含めることを要求する。家の中ではパス＋版で文脈が回復するため、家内では重複を生む側に倒れる。他家への転送では今も有効である。
- ズレ3「完了基準が弱い」── 完了節は原則は正しいが観測可能な合否基準を持たず、家の検証作法（束の検査の全通過＋読み戻しの照合）へ接続していない。
- ズレていない核 ── 担当原本／同じ状態を二重に持たない／Human 原文と AI 解釈と観測と予定の分離／NO_CHANGE の正当性／結果不明と並行変更の扱い。これらは改訂で触らない。

## 2. 設計（起案と、AI-Graph Era の増補）

起案は差分3点で組み立てた（差分1＝保存の二相、差分2＝起動Query の二形化、差分3＝完了基準の接続）。起案への YusukeJP の評価は 101/100。ただし提示の時点では、本レーンは閉鎖中に進んだ AI-Graph Era の文脈を持っていなかった。YusukeJP の指示で ROM（他 LANE と定義の精読）を行い、起案へ増補した。

- 継続記録の対象に、事前出力した地図（Graph）とその実績層が入る ── Graph Era の実行で最中に生まれる記録の筆頭である。
- 本 Case の実行形は Next Graph とする ── 判断タスクは地図の decision ノードではなく停止点（STOP）に置き（2026-12-07 Herd の実測で確定した家の規則）、判断の答えで経路が分岐するため下流の合流は sync で宣言する（定義 G2 の対の規則）。提示は三層（agentflow／説明／解説）、タップ数は経路ごとに明示する（G6）。

## 3. 判断（YusukeJP、2026-12-08）

判断タスク4件への回答は All Yes で、定数の封とともに届いた。本レーンの読みは、提示した推奨形の採用である ── (1) 範囲は乙（SKILL.md＋README）、(2) 二相の命名は「継続記録／公開・確定」、(3) 完了基準の接続は甲（原則＋観測可能な基準2点を SKILL に書き、実装は家に委ねる）、(4) 他家形は現行の全文転送形を無変更で保持する。

## 4. 実行（封を受けて、Next Graph のとおりに）

- B1 ── skills/save/SKILL.md: 冒頭へ「保存の二相」の節を新設し（継続記録の対象に地図と実績層を明示）、権限の節へ継続委任の内側の扱いを二相の言葉で追記し、完了の節へ観測可能な完了基準（束の検査の全通過と読み戻しの照合をもって完了とする。現行形は家の検証作法が所有し、複写しない）を追記した。
- B2 ── skills/save/README.md: 起動Query を家内形／他家形の二形にし（家内形の短い Query を新設し、現行の全文転送形は他家形として無変更で保持）、形成・確認の記録へ本改訂の一行を追記した。
- 合流（sync）── 経路は乙が活性化し、B1・B2 の両方が到達した。甲の経路（SKILL.md のみ）は not taken である。
- 家の記録 ── 本書の新設、家の README v007（復活と Case 006 の反映、設計ペルソナの憲章への反映を含む）、cases/README v006 を、同じ束に集約した。Skills Hub 本体には触れていない（提示した地図の柵のとおり）。

## 5. 検証

- 本書を含む束は、push の前に家の検査（bundle_lint）を通し、push の後に全ファイルを読み戻してハッシュの一致を確認する。その結果は本書ではなく、封印への完走報告（実績層）が保持する ── 本書は push の中身の一部であり、自分自身の検証結果を自分の中に書けないためである。

EOF::AI_MAMMOTH_SKILL_LANE_CASE_006::v001
