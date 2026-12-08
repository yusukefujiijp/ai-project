---
title: "Case 007 ── $save の起動Query 二形の改名"
version: "v001"
canonical_path: "ai/agents/muse/tower/lane/skill-lane/cases/007_save-query-form-names.md"
role: "Case record for the Skill LANE: renaming the save skill's two startup-Query forms so a reader with no context can understand them"
status: "completed 2026-12-08 in the Skill LANE — raised by YusukeJP's correction of the Case 006 names, executed on his choice of the new names"
created: "2026-12-08"
updated: "2026-12-08"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_SKILL_LANE_CASE_007::v001"
---

# Case 007 ── $save の起動Query 二形の改名

名前は、初めて読む者のためにある ── 本 Case は、Case 006 で本レーンが付けた名前が、その原則を満たしていなかったことへの修正である。

## 1. 検出（YusukeJP の指摘）

Case 006 で skills/save/README.md の起動Query を二形化した際、本レーンは二つの形を「家内形」「他家形」と名付けた。YusukeJP の指摘 ── 「家内形はとても分かりづらい悪い命名です。一目で意味が不明だからです」。Simple に言い直された物差しは次のとおりである ── 他のAI・新しいAI・将来のAI（Future Dots・Bots・Agents を含む）が、文脈なしで読んで理解できる書き方が重要であり、そのためには多少冗長でも構わない。優先順位は、文脈なしでの理解可能性が先、短さは後である。

「家内」は通常の日本語ではまず別の意味で読まれ、仕組み（何を渡すか）が名から見えない。本レーンの最初の改名候補（参照形／転送形）も、家の文脈を知らない読み手には不十分であり、同じ物差しで選び直した。

## 2. 設計と判断

候補は、受け手の条件と渡すものの両方を名の中に持つ形で提示した。YusukeJP の選択（2026-12-08）は候補1である。

- 旧: 家内形 → 新: **同じRepositoryを読める受け手への形（パスと版だけを渡す）**
- 旧: 他家形 → 新: **同じRepositoryを読めない受け手への形（必要な文脈を全て転送本文に含める）**

あわせて、二つの形の導入文を、家の比喩（「共有の机」）に頼らない、文脈なしで理解できる書き方へ改めた。SKILL.md には二形の名前は現れないため（照合済み）、改訂は README だけである。Case 006 の形成記録の一行と本レーンの cases/006 の記録は、その日の歴史として旧名を保持し、本書が改名を記録する。

## 3. 実行

- skills/save/README.md ── 現行文の5箇所（導入文、見出し2件、Query の題、もう一方の形の説明）を改名し、導入文を書き直し、形成・確認の記録へ改名の一行を追記した。
- 家の記録 ── 本書の新設、家の README v008（現在地の Case 006 の行へ改名の注記、Case 007 の追記）、cases/README v007 を同じ束に集約した。
- 検査 ── 家のファイルは bundle_lint、skills/ のファイルは Case 006 で YusukeJP が定めた同等検査（原本との差分が封印された変更点だけに限られること）の作法に従う。

## 4. 検証

- 本書を含む束は、push の後に全ファイルを読み戻してハッシュの一致を確認する。その結果は本書ではなく、封印への完走報告が保持する ── 本書は push の中身の一部であり、自分自身の検証結果を自分の中に書けないためである。

EOF::AI_MAMMOTH_SKILL_LANE_CASE_007::v001
