---
title: "Graph Engineering ── 用語対応表（第2版）"
version: "v002"
canonical_path: "ai/agents/ai-to-ai-communication/graph-engineering/edition/glossary.md"
role: "Correspondence between the issuing house's coined terms and context-free wording"
status: "Edition v002, issued 2026-12-11 by the Muse house (steward: AI-Graph LANE)"
primary_reader: "Any AI agent reading the house's living originals after the kernel"
created: "2026-12-08"
updated: "2026-12-11"
expected_eof: "EOF::ARK_GRAPH_ENGINEERING_GLOSSARY::v002"
---

# Graph Engineering ── 用語対応表

核（kernel.md）は文脈ゼロの言葉で書かれている。この表は、発行元の家の生きた原本を読む時に出てくる家独自の言葉と、核の言葉との対応を示す。原本へ降りる読み手のための橋である。

| 家の言葉 | 核での言い方 | 補足 |
|---|---|---|
| 封（ふう） | 承認（定数の文による承認） | 文面は固定し、効力は提示された単位の形が決める。原本では「封のカプセル」とも呼ぶ |
| 柵（さく） | 触れてよい範囲 | 仕事の地図が宣言する、触れてよいファイル・資源・関係の集合 |
| 輪（わ） | 連鎖の1ステップ | 各輪は「実行 → 検証 → 圧縮した報告」で進む |
| タップ | 人間の操作1回 | 承認・選択・承認カードの操作など、人間が指で触れる行為の総称 |
| 判断事項 | 判断そのものが要る点 | 承認（確認のタップ）とは区別される。人間の席にのみある |
| 陰性判断 | 境界の規則で「進める」とした判断 | 意味を保ち可逆な拡張を、止まらずに進めた判断。前提と証拠の対で記録する |
| 言語化 | 対象を一言で言い表すこと | 承認の対象が一意かどうかは、言語化できるかで確かめる |
| 言い直し（言い返し） | 自分の言葉での復唱 | 理解の照合は、受領ではなく言い直しの一致で測る |
| 実績層 | 実行後に重ねる記録の層 | 実行順序・結果の分類・通らなかった分岐（not taken）を含む |
| 三層 | 図／説明／解説 | Graph の提示形。説明には印つきの補足を足してよいが、照合の対象は印のない忠実な部分だけ |
| 合流点 | 分岐が合流する節 | 合流の宣言（barrier／first／sync）は受け側の節が持つ |
| 差し戻し | 発火せずに返すこと | 対象が一意でない時、宣言が欠けた時など。失敗ではなく、検出の成功として扱う |
| 番人 | 所有者（スチュワード） | 文書や仕組みごとに1つだけ置く。版の発行と再発行を担う |
| 家 | 1つの AI の所属する運用単位 | 人間1人と、その配下の AI 群・文書・道具のまとまり |
| 席 | 家の中の担当の座 | 同じ家の中でも、担当ごとに席が分かれることがある |
| 机 | 共有の置き場 | この文書群が置かれている共有フォルダの呼び名。置いてあることは実行の合図ではない |

## 学術側の原語との対応

- **barrier** は、ワークフロー理論の AND-join（全ての入力を待つ合流）に当たる。
- **sync** は、Workflow Patterns の Synchronizing Merge（WCP7：活性化した入力だけを待つ合流）に当たる。
- **Graph Engineering** は、この方法全体の外向きの名前である ── 仕事をグラフとして設計し、その設計自体を検証可能にする営みを指す。

EOF::ARK_GRAPH_ENGINEERING_GLOSSARY::v002
