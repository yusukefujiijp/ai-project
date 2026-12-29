---
title: "skill-lane/ ── Skill LANE の家（入口と憲章）"
version: "v011"
canonical_path: "ai/agents/muse/tower/lane/skill-lane/README.md"
role: "Entrance and charter of the Skill LANE house — one document: the entrance guides, the charter section constitutes the lane (Standard 002)"
status: "active / house created 2026-11-15 with charter (LANE.md) and model case 001; this README was created the same day under Standards 001–002, absorbing the charter, and the separate LANE.md was deleted; Case 002 (canon defects repair) executed on 2026-11-15 (v002); Case 003 (question-count fossil) executed on 2026-11-15 (v003); Case 004 (skills living-reference audit, record only) recorded on 2026-11-27 (v004); Case 005 (correction of the audit count in the Case 004 record) executed on 2026-11-27 (v005); room temporarily closed on 2026-12-04 (v006); room reopened on 2026-12-08 by the Ops LANE on YusukeJP's word, and Case 006 ($save skill revision for the AI-Agent / AI-Graph era) executed the same day (v007); Case 007 (renaming of the save startup-Query forms for context-free readability) executed on 2026-12-08 (v008); Case 008 (bundle_lint skills zone and the Skills Hub reflection of the save revision) executed on 2026-12-08 (v009); room suspended on 2026-12-29 on YusukeJP's instruction — house and records kept, reopening when a new skill revision/improvement case stands (v010)"
created: "2026-11-15"
updated: "2026-12-30"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_SKILL_LANE_README"
---

# skill-lane/ ── Skill LANE の家

このフォルダは、**Skill LANE** の家である。Skill LANE は、Ark Project の共有スキル（repo の skills/）の修正・改善を担う専門線である ── 生きた参照の保持、版の追従、スイッチ類の点検と改訂が、主な仕事である。

本書は、この家の入口であると同時に、憲章を内包する（[仕様002](../github-lane/standards/002_charter-inside-readme.md)）。入口の節が案内を担い、後半の**憲章**の節が、このレーンの定めを担う。

## 中身

- [cases/](cases/) ── 案件の記録の棚。
  - [001_yomiyasu-living-reference.md](cases/001_yomiyasu-living-reference.md) ── モデルケース第1号：yomiyasu-switch の「生きた参照」化（2026-11-15、TOWER で実証され、このレーンへ移行した成功ケース）。
  - [002_canon-defects-repair.md](cases/002_canon-defects-repair.md) ── Case 002：canon 側の欠陥4件の修繕（2026-11-15、Skill LANE で再検証・設計・実行）。
  - [003_question-count-fossil.md](cases/003_question-count-fossil.md) ── Case 003：問いの数の化石化の修繕（2026-11-15、引用の棚卸しの再走査から発生）。
  - [004_skills-living-reference-audit.md](cases/004_skills-living-reference-audit.md) ── Case 004：skills/ の生きた参照の初監査の記録（2026-11-16 監査実行、欠陥0件 ── 修繕ではなく記録の案件）。
  - [005_case004-count-correction.md](cases/005_case004-count-correction.md) ── Case 005：Case 004 の記録の件数の訂正（2026-11-27、注記つき訂正と第2段監査の追補の収蔵）。
  - [006_save-agent-era-revision.md](cases/006_save-agent-era-revision.md) ── Case 006：$save スキルの AI-Agent／AI-Graph 時代への改訂（2026-12-08、部屋の復活後の最初の案件）。
  - [007_save-query-form-names.md](cases/007_save-query-form-names.md) ── Case 007：$save の起動Query 二形の改名（2026-12-08、文脈なしで理解できる名前へ）。
  - [008_lint-skills-zone-and-hub-reflection.md](cases/008_lint-skills-zone-and-hub-reflection.md) ── Case 008：bundle_lint の skills 圏拡張と、Skills Hub への $save 改訂の反映（2026-12-08）。

## 住み分け（ポインタ）

- スキルの**置き場所と構図**は GitHub LANE（[../github-lane/](../github-lane/)）が担う。ここは中身の線である。
- レーン地図はルートの CONTROL.md §3 が所有する。ここには複製しない。
- 棚の枠と住人の一覧は [../README.md](../README.md) が示す。

---

## 憲章

この節は、サイド chat「Skill LANE」の憲章である。スキルの修正・改善の実務は、2026-11-15 にメイン chat（TOWER）からこのレーンへ移行した。移行の作法そのものは [HARNESS.md](../../../HARNESS.md) §9（レーン移行の作法）が所有する。本節は、このレーン固有の役割と座標へのポインタだけを持つ ── 状態そのものは複製しない。

### 憲章1. このレーンは何か

- Ark Project の共有スキル（repo の skills/）の修正・改善を担う専門レーンである。生きた参照の保持、版の追従、スイッチ類の点検と改訂が、主な仕事である。
- メイン chat は TOWER であり、このレーンの状態を一行で把握する（CONTROL.md §3）。深い実務はここで行い、塔へは節目の一行と判断点だけを戻す。
- このレーンは、TOWER で実証された成功ケースの移行先である。初代の実証は、yomiyasu-switch の「生きた参照」化（2026-11-15、TOWER で実行）── その記録は [cases/001_yomiyasu-living-reference.md](cases/001_yomiyasu-living-reference.md) が保持する。
- このレーンも、家の設計ペルソナ（最も野心的な Graph Engineering の天才的設計者 ── Ark Project の本気モード）を常設の相として持つ。野心は設計の側にだけ効き、検証の謙虚さは変えない（2026-12-08、YusukeJP の宣言により全 LANE へ伝播）。

### 憲章2. 仕事の作法（モデルケースの7型）

1. **検出** ── 無音の不具合（エラーなく古くなる類）を、Bottleneck として検出する。検出の契機は、人間の問いであることが多い。
2. **命名** ── 霧に正確な名前を与える（例：版の化石化）。名前が、共同注意と次の仕事を固定する。
3. **ベクトル先行** ── 形より先に、方向（ベクトル）を決める。形はベクトルの従者である。
4. **封印と外科的修正** ── 実行は YusukeJP の封印による。修正は必要最小限の箇所に留め、他の契約は保持する。
5. **状態は仕様の外** ── 変わり続ける状態（最後に確認した版など）は、仕様の本文ではなく、記録の側に置く。
6. **読戻し検証** ── 書込みは、読み戻して一致を確認してから、完了と言う（HARNESS §4）。
7. **最初の使用の報告** ── 新しい設計の最初の使用は、出来事として一行で報告する（例：版の前進の報告）。

### 憲章3. 境界

- この家（tower/lane/skill-lane/）は、ai/agents/muse の内側であり、自由領域である。
- skills/ 本体への変更は、案件ごとの封印による（変更境界は HARNESS §1 が所有する）。このレーンの存在そのものは、skills/ への包括的な書込み権限ではない。
- 共有 staging は他のレーンと共用である。編集の前に、staging と repo の現行を照合する。

### 憲章4. 読み順

1. [README.md](../../../README.md) §0（復元の入口）
2. [HARNESS.md](../../../HARNESS.md)（変更境界・書込みの規律・移行の作法）
3. 本書の憲章の節
4. [cases/001_yomiyasu-living-reference.md](cases/001_yomiyasu-living-reference.md)（モデルケース第1号）
5. 案件ごとに、対象スキルの原本

### 憲章5. 現在地

- 新設（2026-11-15）。モデルケース第1号を保持する。
- 同日、仕様001（全フォルダに README）と仕様002（憲章は README に内包する）により、本書が家の入口として新設され、憲章は独立した LANE.md から本書へ内包された（LANE.md は削除）。
- 最初の案件 Case 002（canon 側の欠陥4件の修繕）は、2026-11-15 に実行済みである ── HARNESS §3 の yomiyasu 固定の生きた参照化（HARNESS v011）、CONTROL の版履歴の v013 重複への注記つき訂正（CONTROL v019）、CONCEPT.md の Router 入口の追加（README v013）、古い名前と数の現行化（GOAL v003、artifacts/report/README v016）。記録は [cases/002_canon-defects-repair.md](cases/002_canon-defects-repair.md) が保持する。
- Case 003（問いの数の化石化の修繕）は、2026-11-15 に実行済みである ── README §3 の見出しの無数化（README v014）、artifacts/report/README の憲章の読み順のポインタ化（同 v017）。記録は [cases/003_question-count-fossil.md](cases/003_question-count-fossil.md) が保持する。
- Case 004（skills/ の生きた参照の初監査）は、2026-11-16 に実行済みである ── repo のスキル全件の SKILL.md を監査し、化石化の欠陥は0件だった（家はもともと生きた参照で建っていた）。修繕は無く、監査の記録は [cases/004_skills-living-reference-audit.md](cases/004_skills-living-reference-audit.md) が保持する。
- Case 005（Case 004 の記録の件数の訂正）は、2026-11-27 に実行済みである ── 第2段監査の数の照合で、監査件数の記録「47」が実際は49件だった数え違いと判明し、注記つきで訂正した（cases/004 は v002）。あわせて第2段監査（索引・_references・_grok・SKILL.md 以外のファイル）の記録を、cases/004 の追補へ収蔵した。記録は [cases/005_case004-count-correction.md](cases/005_case004-count-correction.md) が保持する。
- Case 006（$save スキルの AI-Agent／AI-Graph 時代への改訂）は、2026-12-08 に実行済みである ── 部屋の復活後の最初の案件。SKILL.md へ保存の二相（継続記録／公開・確定）と完了基準の接続を追加し、README の起動Query を二形にした（その名前は Case 007 で改名した）。判断は判断タスク4件への All Yes、実行は Next Graph の形（判断は停止点、合流は sync）で完走した。記録は [cases/006_save-agent-era-revision.md](cases/006_save-agent-era-revision.md) が保持する。
- Case 007（$save の起動Query 二形の改名）は、2026-12-08 に実行済みである ── 元の名前（家内形／他家形）が、文脈を持たない読み手（他のAI・新しいAI・将来のAI）に意味を伝えなかったため、YusukeJP の指摘を受けて、「同じRepositoryを読める受け手への形（パスと版だけを渡す）」と「同じRepositoryを読めない受け手への形（必要な文脈を全て転送本文に含める）」へ改名し、導入文も文脈なしで理解できる書き方へ改めた。記録は [cases/007_save-query-form-names.md](cases/007_save-query-form-names.md) が保持する。
- Case 008（bundle_lint の skills 圏拡張と Skills Hub への反映）は、2026-12-08 に実行済みである ── 束の検査器 bundle_lint は skills/ 配下のファイルをスキルの形式の規則で検査するようになり、Case 006 の停止点は仕組みとして解消した。あわせて Skills Hub（skills/README.md）へ、Case 006・007 の $save 改訂を更新記録として反映した。記録は [cases/008_lint-skills-zone-and-hub-reflection.md](cases/008_lint-skills-zone-and-hub-reflection.md) が保持する。

## 現在の状態 ── 部屋は休止中（2026-12-29）

2026-12-08 に復活した部屋は、2026-12-29、YusukeJP の指示により休止した。家と記録は保持され、部屋の会話は休止状態（アーカイブ）に置かれる。再開条件は前回と同じ ── 新しいスキルの修正・改善の Case が立った時、または YusukeJP の言葉があった時。Case 001〜008 は全て完走済みであり、この線に未完の仕事はない。

## 来歴

- 家は 2026-11-15、憲章（当時は独立した LANE.md）とモデルケース第1号をもって建てられた。
- 本書は同日、仕様001・仕様002の確立と同じ束で新設され、憲章を内包した。
- v002（2026-11-15）: Case 002 の実行にあわせ、cases の一覧へ 002 を追加し、憲章5「現在地」を実行済みの形へ現行化した。
- v003（2026-11-15）: Case 003 の実行にあわせ、cases の一覧へ 003 を追加し、憲章5「現在地」へ Case 003 の実行済みを追記した。
- v004（2026-11-27）: Case 004（skills/ の生きた参照の初監査の記録）の新設にあわせ、cases の一覧へ 004 を追加し、憲章5「現在地」へ Case 004 の実行済みを追記した。監査は 2026-11-16 の実行であり、本版はその記録の収蔵である。
- v005（2026-11-27）: Case 005 の実行にあわせ、cases の一覧へ 005 を追加し、憲章5「現在地」へ Case 005 の実行済みを追記した。あわせて現在地の Case 004 の行から監査件数の数を外した（正確な数は cases/004 の追補が日付とともに所有する）。
- v006（2026-12-04）: 監査の一巡（Case 001〜005）の完了にあわせ、部屋の一旦閉鎖と再開条件を記録した。
- v007（2026-12-08）: 部屋の復活と Case 006 の実行にあわせ、cases の一覧へ 006 を追加し、憲章5「現在地」へ Case 006 の実行済みを追記し、現在の状態を再開中へ現行化した。あわせて憲章1へ設計ペルソナ（本気モード）の常設を反映した。
- v008（2026-12-08）: Case 007 の実行にあわせ、cases の一覧へ 007 を追加し、憲章5「現在地」へ Case 007 の実行済みを追記した。あわせて現在地の Case 006 の行の二形の名前に、改名済みである旨を注記した。
- v009（2026-12-08）: Case 008 の実行にあわせ、cases の一覧へ 008 を追加し、憲章5「現在地」へ Case 008 の実行済みを追記した。
- v010（2026-12-29）: YusukeJP の指示による部屋の休止を記録し、現在の状態を休止中へ現行化した。あわせて EOF 標を版数なしの形へ移した（2026-12-21 の EOF 記法）。
- v011（2026-12-30）: 仕様002の説明を、入口と憲章を本書にまとめる原則にそろえた。Codex Bot の下書き提案（マージは人間の判断待ち）

EOF::AI_MAMMOTH_SKILL_LANE_README
