---
title: "Next Graph ── Ops LANE「較正集計・初回の発火」v001"
version: "v001"
canonical_path: "ai/agents/muse/tower/lane/ops-lane/artifacts/tally-launch-graph_v001.md"
role: "Graph unit record: the launch of the first calibration tally, running the tally graph v002 as a sub-graph; collated PASS with zero findings; sealed and completed 2026-12-08, with actuals layer"
status: "executed / COMPLETED 2026-12-08"
created: "2026-12-08"
updated: "2026-12-08"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_OPS_TALLY_LAUNCH_GRAPH::v001"
---

# Next Graph ── Ops LANE「較正集計・初回の発火」v001

- 出自: YusukeJP の指示（2026-12-08）── 直前の Next Step（「地図は照合を通り、封を待つ状態。発火すれば較正集計の初回が Graph の単位として回る」）を Step-By-Step に分割し、Next Graph 化したもの
- 内側の単位: 「較正集計・第1週」Graph v002（照合 PASS 済み）を部分グラフとして実行する
- 状態: 照合（AI-Graph LANE、2026-12-08）で **全て PASS・指摘ゼロ**（paircheck／layercheck／reader 両経路 COMPLETED、証拠は agentflow-exp/probe21-check-results.json）。これを受けて、本書を封へ提示した

## Step-By-Step（Next Step の分割）

- Step 1: 発火タイミングの判断 ── 判断表 Decision-ops-20261208-1（この文書の末尾）で先に裁く
- Step 2: 封の受領と言い返し（部屋名つき ── 実験2の形）
- Step 3: 対象期間の固定（Step 1 の判断に従う）
- Step 4: 較正集計 Graph v002 の実行（部分グラフとして）
- Step 5: 結果の分類（COMPLETED／部分到達）
- Step 6: 実績層の記録（v002 の記録へ重ねる）
- Step 7: 完走（または部分到達）の報告

## 第1層 ── agentflow

```mermaid
agentflow TB
  fire["Seal received and restated"]@{ shape: task, instruction: "Receive the seal for this graph. Restate the target with the room name (Ops LANE no kono tatemono toshite): the launch of the first calibration tally. If the target is not unique, do not fire; return the seal." }
  period["Fix the target period"]@{ shape: task, instruction: "Fix the tally period according to the decision table: if fired now, the period is the baseline of 2026-12-05 to the firing date, recorded as a shortened first run if the table's row 2 is Yes." }
  tally["Run the calibration tally graph v002"]@{ shape: task, instruction: "Execute the collated graph 'Week 1 calibration tally' v002 as a sub-graph, inside its own fence. Its internal stops (stopj) and branches are its own." }
  verdict["Classify the sub-graph result"]@{ shape: decision, instruction: "Classify the sub-graph's outcome in the reader's words: COMPLETED, or stopped / partially arrived (HALTED_BY_FAILURE, DEADLOCK, UNKNOWN, or a stop at its judgment point). The agent's own branch on the recorded result, not a judgment point." }
  record["Record the actuals layer"]@{ shape: task, join: "sync", instruction: "Wait only for the activated predecessor: the COMPLETED exit or the STOPPED / PARTIAL exit of the verdict. Append the actuals layer (execution order, result classification, not taken) to the v002 record." }
  close["Report the launch"]@{ shape: task, instruction: "Report in this room: the tally's numbers if it completed, or the reached range and the stopped branch if it stopped, as a partial-arrival report. Include the mirror-difference statement when the sub-graph took its recurrence path." }
  stopm["Stop: to judgment"]@{ shape: stop, instruction: "A judgment item arising in this graph itself (for example, a question about the meaning of the period) stops here and is raised to the human. A stop point, not a decision node." }
  fire --> period
  period --> tally
  period --x stopm
  tally --> verdict
  verdict -->|COMPLETED| record
  verdict -->|STOPPED / PARTIAL| record
  record --> close
```

## 第2層 ── 説明層（忠実な核）

- ノードは7個 ── fire（封の受領と言い返し）／period（対象期間の固定）／tally（較正集計 Graph v002 の実行）／verdict（結果の分類）／record（実績層の記録）／close（報告）／stopm（停止点 ── 判断へ）
- fire から period へ1本の辺が出る
- period から tally へ1本の辺が出る。period から stopm へ停止の辺（--x）が出る ── この地図自身の中で判断事項が現れた場合はここで止まる。stopm は decision のノードではなく停止点である
- tally から verdict へ1本の辺が出る。tally は部分グラフ（v002）の実行であり、その内側の分岐と停止は v002 自身が持つ
- verdict は分岐点であり decision の形を持つ ── 部分グラフの結果の記録による AI の側の分岐であって、判断事項の分岐ではない。verdict への入辺は tally からの1本だけであり、合流ではない
- verdict からはラベルつきの分岐が2本出る ── 「COMPLETED」は record へ、「STOPPED / PARTIAL」は record へ
- record への入辺は2本（verdict の2つの出口）であり、record は合流点である ── 合流の宣言: record は `join: "sync"`（前任者は verdict の排他分岐の出口であり、どちらか一方だけが活性化する。活性化された前任者だけを待つ。対応する分岐は地図の中で特定できる）
- record から close へ1本の辺が出る。close がこの地図の終端である
- 目的: 較正集計の初回が、判断表で固定された期間について発火・実行され、その結果が分類・記録され、この部屋で報告された状態にする（この地図の目的は「発火と記録のパイプライン」であり、部分グラフ自身の完走はその結果として分類される）
- 柵: ~/workspace/ops-lane/calibration-tally-graph_v002.md（実績層の追記）／~/workspace/ops-lane/calibration-log.md と ~/AGENTS.md（部分グラフ v002 の柵の内側でのみ）／この部屋での報告。repo への push はしない
- 経路ごとのタップ:
  - 経路A（部分グラフが COMPLETED）: 判断表への回答＋封1回＋承認0回
  - 経路B（部分グラフが停止・部分到達）: 判断表への回答＋封1回＋承認0回。停止した判断への応答は、この地図のタップに数えない
  - 経路C（period で判断事項が現れ stopm で停止）: 判断表への回答＋封1回＋承認0回
- 終了条件: 部分グラフの結果分類と実績層が v002 の記録に重ねられ、完走または部分到達の報告がこの部屋に置かれていること
- 停止条件: 終了条件の達成／stopm での停止（この地図自身の判断事項）／UNKNOWN（未宣言の合流が実行時に見つかった場合を含む）／人間の STOP
- 補足 ── Step 1 の判断表は地図の外の席に置いた ── 発火タイミングは地図の意味を決める判断であり、decision のノードにはしない（G4 の形どおり）
- 補足 ── 部分グラフがその内側の stopj で止まった場合、その判断は既に人間に上がっている ── この地図は verdict で「STOPPED / PARTIAL」と分類し、実績層と部分到達の報告で閉じる（二重に判断を上げない）

## 第3層 ── 解説層

- なぜこの形か ── 直前の Next Step は一文でしたが、その中身は「判断（タイミング）→発火→実行→分類→記録→報告」の鎖です。一文のままでは、どこで判断が座り、どこで止まるかが見えません。Step に割って Graph にすると、判断は地図の外（判断表）に、実行は照合済みの部分グラフに、結果の扱いは分類と実績層に、それぞれ住所ができます
- 合流は1つだけ（record の sync）── verdict の排他分岐の両出口が record に集まるためで、ここに barrier を置くと選ばれなかった出口を待ち続けて行き詰まります。sync が正しい対です
- この地図の目的を「発火と記録のパイプライン」と置いた理由 ── 部分グラフの完走そのものを目的にすると、部分グラフが判断で止まった時に地図全体が「失敗」に見えます。実際には、止まること自体が設計どおりの結果であり、分類・記録・報告までがこの単位の仕事です（G8 の部分到達の報告の形）
- 読みどころ ── 小さい地図です。ただし「照合を通った Graph を、別の Graph のノードとして実行する」という入れ子の最初の実例であり、部分グラフの結果分類（G3 の4語）を親の側でどう受けるかの標本になります

## 判断表 ── Decision-ops-20261208-1

| # | 決めること | Yesで許すこと |
|---|---|---|
| 1 | 較正集計の初回を、この地図の封をもって直ちに発火するか（週の閉じ・2026-12-12頃まで待たないか） | 対象期間を baseline（2026-12-05）から発火日までとして、較正集計 Graph v002 を発火させる |
| 2 | 初回の期間が1週間に満たない場合の、記録上の名前 | 較正ログに「初回（短縮）」と記録し、以降の満ちた1週間を第1週として数える（満たない期間を「第1週」とは呼ばない） |

Yesが許すのは、この表のこの行に書いた範囲だけです。表の提示、過去のYes、Next Queryの提示は許しではありません。No・未回答は何も動かしません。

- 結果（2026-12-08）: **All Yes**（行1・行2 ともに Yes）

## 実績層（2026-12-08 実行）

- 実行順序: fire（言い返し ── Ops LANE の「較正集計・初回の発火」として実行）→ period（対象期間を 2026-12-05 → 2026-12-08 の「初回（短縮）」に固定）→ tally（部分グラフ v002 を実行）→ verdict（COMPLETED と分類）→ record → close
- 結果分類: **COMPLETED**
- not taken: period → stopm の停止の辺（この地図自身の判断事項は現れなかった）
- タップの実績: 判断表への回答（All Yes）＋封1回＋承認0回 ── 地図の提示どおり
- 部分グラフの結果: COMPLETED（経路は「PASS / no recurrence」、rollback と repair と stopj は not taken）。実績の本体は v002 の実績層と較正ログの「初回（短縮）」の記録

EOF::AI_MAMMOTH_OPS_TALLY_LAUNCH_GRAPH::v001
