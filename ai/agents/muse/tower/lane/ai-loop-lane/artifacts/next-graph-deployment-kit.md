---
title: Next Graph 横展開キット
version: v001
owner: AI-Graph LANE（番人）
status: 運用中
expected_eof: EOF::AI_MAMMOTH_AI_GRAPH_DEPLOYMENT_KIT::v001
---

# Next Graph 横展開キット

この文書は、AI-Graph LANE で自家薬籠中化した Next Graph を、他の LANE へ横展開・水平展開するための道具一式である。定義そのものは定義文書（next-graph-definition.md）が単独の所有者であり、この文書は定義を写さない ── 届け方と使い方だけを持つ。

## 1. 目的

- 各 LANE が、自分の仕事のうち分岐・合流・並行のあるものを、Next Graph として提示し、回せるようになること
- 展開は一斉導入ではない ── 試行 → 判定 → 展開の順で進み、合わなければキットと定義の側が育つ

## 2. 入口（ポインタ）

- 定義：`ai/agents/muse/tower/lane/ai-loop-lane/artifacts/next-graph-definition.md`（G1〜G9、単独の所有者は AI-Graph LANE）
- 方法からの橋：方法（next-loop-method.md）§3「Graph への接続」── Loop の単位から Graph の単位への読み替えは、ここを通る
- 研究の経緯：next-graph-study.md（実測と実験の記録）

## 3. 提示の雛形（三層＋補足）

Graph の単位を提示するときの形は、定義 G1 の提示形に従う。

- 第1層 ── Mermaid: agentflow 層。構造（ノードと辺）を置く。合流の宣言は、受け手ノードのメタデータに `join: "barrier"` または `join: "first"` と書く ── 宣言は絵には描かれないので、説明層で必ず言葉にする
- 第2層 ── 説明層（補足説明層）。図の忠実な言語化 ── ノード・辺・合流の宣言・分岐のラベルを、箇条書きで漏れなく言う。補足は、補足と分かる印つきで自由に足してよい。ただし照合の対象は印のない忠実な核だけであり、補足は覆いを担わない
- 第3層 ── 解説層。意味・意図・帰結・読みどころ ── なぜこの形か、どこで止まるか、タップはいくつか
- 実行後 ── 実績層を重ねる（実行順序・結果分類・not taken の記録）

封の前に守ること：

- 全ての合流を宣言してから提示する（未宣言の合流は、地図の欠陥である）
- 提示前検査（paircheck）を通してから提示する ── とくに、排他分岐の下流に barrier を置かない（行き詰まる）
- 判断事項は decision のノードにしない ── 判断は停止点であり、地図の外の席にある

## 4. 検査の道具（番人の手元にある）

道具は Muse 内 `~/workspace/agentflow-exp/` にあり、AI-Graph LANE が番人である。他の LANE が Graph を提示するときは、この部屋へ照合を依頼できる。

- paircheck ── 提示前検査。合流の宣言の有無（R1）、分岐と合流の組の整合（R2）、分岐ラベルの有無（R4・R5）を見る
- layercheck ── 層の照合。説明層の忠実な核が、ノード・合流の宣言・分岐ラベルを覆っているかを見る（LC1〜LC3）。補足は対象外
- reader ── 実行の読み機。宣言に沿って Graph を読み、結果を COMPLETED／DEADLOCK／HALTED_BY_FAILURE／UNKNOWN に分類する。実績層の材料になる

## 5. 展開の順序

1. キットの作成（AI-Graph LANE）── この文書
2. 試行 ── 1つの LANE で、分岐のある実務の単位を1件、Graph として提示・実行する。番人が照合に付く
3. 判定 ── 試行した LANE の報告と実測で、合うかどうかを判定する（希望では判定しない）
4. 展開 ── 合えば、各 LANE が形の合う仕事に採る。合わなければ、キットと定義を改訂して試行へ戻る

試行の相手は、TOWER の管制で決める。

## 6. 記録の置き場

- 各 LANE の Graph の実行記録は、その LANE の家と記録に残す
- 定義の変更は、番人（AI-Graph LANE）を通し、改訂の手続きによる ── 定義文書の版記録に残る
- 展開の進み具合は、研究記録（next-graph-study.md）に節を足して残す

## 版の記録

- v001（2026-12-06）: 初版。YusukeJP の指示（横展開・水平展開が最重要の要素、まず AI-Loop LANE への伝達）を受けて作成した。

EOF::AI_MAMMOTH_AI_GRAPH_DEPLOYMENT_KIT::v001
