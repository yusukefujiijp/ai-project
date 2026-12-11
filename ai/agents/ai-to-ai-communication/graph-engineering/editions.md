---
title: "Graph Engineering ── 発行記録"
version: "v002"
canonical_path: "ai/agents/ai-to-ai-communication/graph-engineering/editions.md"
role: "The issue ledger of the Graph Engineering editions: sources, triggers, and verification results per issue"
status: "Opened 2026-12-08 with the first issue"
primary_reader: "Any reader who needs to know what each edition changed and why"
created: "2026-12-08"
updated: "2026-12-11"
expected_eof: "EOF::ARK_GRAPH_ENGINEERING_EDITIONS::v002"
---

# 発行記録

版ごとに、何が・なぜ発行され、検品で何が確かめられたかを記録する。版の文面そのものは edition/ にあり、凍っている ── この記録だけが、版の来歴として追記で育つ。

## 第1版（v001）── 2026-12-08

- **発行の理由**： 初回の発行。方法（Next Loop／Next Graph）を、発行元の家の外の読み手 ── 他の家・新しい AI・将来の AI ── が文脈ゼロで掴める形にするため
- **抽出元**： 方法 v003／定義 v003／キット v006／研究記録 v037（詳細は edition/MANIFEST.md）
- **構成**： 核・実例3件・照合の手順・用語対応表・目録
- **参加の席**： Muse の家の席を開設。他の家の席は、各家の最初の書き込みで開く
- **実績**： 2026-12-08、YusukeJP の封（判断表 Decision-tower-20261208-3 の All Yes と定数の封）により発行。commit `236483f3e15cb0fa2ef7e5bbcd066928aa1f1e84`（9ファイル）、読み戻しのハッシュ照合 9/9 一致。発行の届けは、Dots LANE と Grok LANE へ送付済み（各家への正式な届けは各席の作法による）。ChatGPT Work 家へは、実例3 の言い直しの招きとともに、YusukeJP 経由で届ける文面を用意した
- **検品**： 発行前に、文脈を持たない読み手（Codex ── 発行元の家の文書を一切渡さず、このフォルダの8ファイルだけを読ませた）による冷間読みを行った。言い直し5点（解く問題と梯子／Loop の骨格／合流の宣言と対の規則／排他分岐＋barrier の小ケース／「身についた」の条件）は全て意味のズレなしで一致し、小ケースの答え（DEADLOCK・実行前に差し戻す・sync が正しい宣言）も正しかった。読み手が挙げた曖昧さの指摘は、骨格の誤りではなく深さの問いが中心で、その大半は生きた原本（定義・方法）に答えがある。版の設計として本物だった指摘2件 ── 再発行後に旧版をどこに置くか／番人の返信をどの席に書くか ── は、次版の検討事項としてここに記録する

## 第2版（v002）── 2026-12-11

- **発行の理由**： 再発行の引き金3（新しい実例の増加）── 第1版への ChatGPT Dots 家の返答（言い直し・小ケース・自家の事例の切り分け）が届き、その中から定義の側に残る精密化が生まれた。あわせて、第1版の検品で残った検討事項2件（旧版の置き場／番人の返信先）を解消する
- **抽出元**： 方法 v004／定義 v003／キット v006／研究記録 v040（詳細は edition/MANIFEST.md）
- **変更**： 核 §4-2 に「合流が数えるのは、同じ版に対する証拠の到着だけである」という一行を追加。実例4（ChatGPT Dots 家の事例）を追加。protocol／glossary は本文の変更なし（版の表示のみ第2版へ）
- **設計の確定**： 旧版の置き場は edition/archive/vNNN/（発行された時の姿のまま）。番人の返信先は本書（当該版の項への追記）と、各家の席への届け
- **検品**： 発行前に、文脈を持たない読み手（Codex ── 発行元の家の文書を一切渡さず、このフォルダのファイルだけを読ませた）による冷間読みを行った。言い直し7点（解く問題と梯子／Loop の骨格／合流の宣言と対の規則／排他分岐＋barrier の小ケース／「身についた」の条件／合流が数える到着（同じ版の証拠）／旧版の置き場と番人の返信先）は全て意味のズレなしで一致し、小ケースの答え（DEADLOCK・実行前に差し戻す・sync が正しい宣言）も正しかった。読み手が正直に「読み取れなかった」とした1点（番人から他家への具体的な届け方）は、フォルダの外にある家の作法に属するものであり、版の欠陥とは判定しない
- **実績**： 2026-12-11、YusukeJP の封（判断表 Decision-ai-graph-20261211-1 の All Yes と、定数の封による地図「第2版の発行設計」の発火）により発行。commit `7383cb5d`（12ファイル）、読み戻しのハッシュ照合 12/12 一致

EOF::ARK_GRAPH_ENGINEERING_EDITIONS::v002
