---
title: Next Graph 横展開キット
version: v002
owner: AI-Graph LANE（番人）
status: 運用中
expected_eof: EOF::AI_MAMMOTH_AI_GRAPH_DEPLOYMENT_KIT::v002
---

# Next Graph 横展開キット

この文書は、AI-Graph LANE で自家薬籠中化した Next Graph を、他の LANE へ横展開・水平展開するための道具一式である。定義そのものは定義文書（next-graph-definition.md）が単独の所有者であり、この文書は定義を写さない ── 届け方と使い方だけを持つ。

## 1. 目的

- 各 LANE が、自分の仕事のうち分岐・合流・並行のあるものを、Next Graph として提示し、回せるようになること
- 展開は一斉導入ではない ── 試行 → 判定 → 展開の順で進み、合わなければキットと定義の側が育つ
- 届いたかどうかは、配布ではなく各部屋の言語化と実践で測る（§7 の履修の接続が、その物差しになる）

## 2. 入口（ポインタ）

- 定義：`ai/agents/muse/tower/lane/ai-loop-lane/artifacts/next-graph-definition.md`（G1〜G9、単独の所有者は AI-Graph LANE）
- 方法からの橋：方法（next-loop-method.md）§3「Graph への接続」── Loop の単位から Graph の単位への読み替えは、ここを通る
- 研究の経緯：next-graph-study.md（実測と実験の記録）

## 3. 提示の雛形（層の形）

層の形には、最小形と標準形がある ── 混同しないこと。

- 最小形（二層）── 方法 §3 の橋が要求する形。agentflow 層＋自然言語層。Loop の単位を Graph に読み替える入口は、まずこの形で足りる
- 標準形（三層＋補足）── 定義 G1 の提示形。agentflow 層／説明層（補足説明層）／解説層の三層に、実行後は実績層を重ねる。封じて回す単位は、原則として標準形で提示する

標準形の各層：

- 第1層 ── Mermaid: agentflow 層。構造（ノードと辺）を置く。合流の宣言は、受け手ノードのメタデータに `join: "barrier"` または `join: "first"` と書く ── 宣言は絵には描かれないので、説明層で必ず言葉にする
- 第2層 ── 説明層（補足説明層）。図の忠実な言語化 ── ノード・辺・合流の宣言・分岐のラベルを、箇条書きで漏れなく言う。補足は、補足と分かる印つきで自由に足してよい。ただし照合の対象は印のない忠実な核だけであり、補足は覆いを担わない
- 第3層 ── 解説層。意味・意図・帰結・読みどころ ── なぜこの形か、どこで止まるか
- 実行後 ── 実績層を重ねる（実行順序・結果分類・not taken の記録）

自然言語の層には、契約の要素を欄として必ず入れる（方法 第2条の要求を担う層である）：

- 目的：
- 柵：
- 経路ごとのタップ：（経路ごとに、承認点とタップ数を数える）
- 終了条件：
- 停止条件：

封の前に守ること：

- 全ての合流を宣言してから提示する（未宣言の合流は、地図の欠陥である）
- 提示前検査（§4）を通してから提示する ── とくに、排他分岐の下流に barrier を置かない（行き詰まる）
- 判断事項は decision のノードにしない ── 判断は停止点であり、地図の外の席にある

## 4. 検査の使い方

道具は Muse 内 `~/workspace/agentflow-exp/` にあり、AI-Graph LANE が番人である。他の LANE が Graph を提示するときは、AI-Graph LANE へ照合を依頼できる。fail-closed の規則 ── **未宣言の合流が1つでもあれば、地図は差し戻し**である（黙って直さない）。

- paircheck（提示前検査）── 合流の宣言の有無（R1）、分岐と合流の組の整合（R2 ── 排他分岐の下流の barrier は違反）、分岐ラベルの有無（R4・R5）を見る。PASS でなければ提示しない
- layercheck（層の照合）── 説明層の忠実な核が、ノード・合流の宣言・分岐ラベルを覆っているかを見る（LC1〜LC3）。補足（印つき）は照合の対象外であり、覆いを担わない

## 5. 実例（注釈つき）

研究記録 §16 の回顧 Graph（この部屋自身の Loop の鎖を、終わった後に Graph として描いたもの）から、合流の部分を抜粋する。全文は研究記録 §16 にある。

```mermaid
agentflow TB
  twofork["Two forks open"]@{ shape: task, instruction: "The agentflow experiment line and the Muse x Grok research line proceed in parallel." }
  afexp["agentflow experiments complete"]@{ shape: task, instruction: "Join convention, reader, paircheck - the experiment line lands." }
  grokres["Grok research complete"]@{ shape: task, instruction: "The integration research report lands." }
  transfer["Transfer received"]@{ shape: task, instruction: "The integration line moves to the AI-Loop LANE by the user's decision." }
  cont["Continuation instruction"]@{ shape: task, join: "barrier", instruction: "Proceed only when both forks have landed." }
  twofork --> afexp
  twofork --> grokres
  grokres --> transfer
  afexp --> cont
  transfer --> cont
```

注釈：

- fan-out ── twofork から2つの仕事が並行に走る。Graph らしさは、まずここに現れる
- barrier 合流 ── cont のメタデータに `join: "barrier"` と宣言されている。afexp と transfer の両方が揃うまで、継続は発火しない ── 実際の時刻でも、継続の指示は両者の決着の後だった（実績層で確認できる）
- 宣言は絵に描かれない ── 上の図を描画しても barrier の文字は絵に出ない。だから説明層で「合流の宣言 ── cont は barrier」と言葉にすることが、提示の義務になる

## 6. 封についての1行

封は定数のままである ── Graph は単位の形であり、カプセルは方法のものを使う。部屋ごとに封を発明しない。

## 7. 履修の接続

横展開の進み具合は、履修の梯子で測る。台帳は CURRENT の履修行に Graph の段を並べて書く（新しい台帳は作らない）。各段の自己申告は「段・証拠・日付」の形で書く。

- 段1（読む）── 証拠：定義文書を読んだことの申告
- 段2（言語化）── 証拠：G の核を自分の言葉で言い換えた文（ずれゼロで照合を通ること）
- 段3a（実践・回顧形）── 証拠：終わった仕事を Graph に描いた図（§5 の実例が標本）
- 段3b（実践・前向き、検査の輪つき）── 証拠：提示前検査を通した前向き Graph で回した単位
- 段3c（実践・単独の実単位）── 証拠：宣言した柵の中で単独に回した実単位
- 段4（伝播）── 証拠：別の LANE に教え、その段2 が通ったこと

## 8. 入れないもの

この キットに意図的に入れていないもの ── 理由は、いずれもポインタで足りるからである。

- 定義の全文（単一所有を保つため、§2 のポインタで届ける）
- 研究の経緯（研究記録へのポインタで足りる）
- reader の実装の詳細（番人の実験室の装備であり、各部屋が要るのは §4 の検査の方である）

## 9. 展開の順序

1. キットの作成（AI-Graph LANE）── この文書
2. 試行 ── 1つの LANE で、分岐のある実務の単位を1件、Graph として提示・実行する。番人が照合に付く
3. 判定 ── 試行した LANE の報告と実測で、合うかどうかを判定する（希望では判定しない）
4. 展開 ── 合えば、各 LANE が形の合う仕事に採る。合わなければ、キットと定義を改訂して試行へ戻る

試行の相手は、TOWER の管制で決める。

## 10. 記録の置き場

- 各 LANE の Graph の実行記録は、その LANE の家と記録に残す
- 定義の変更は、番人（AI-Graph LANE）を通し、改訂の手続きによる ── 定義文書の版記録に残る
- 展開の進み具合は、研究記録（next-graph-study.md）に節を足して残す

## 版の記録

- v001（2026-12-06）: 初版。YusukeJP の指示（横展開・水平展開が最重要の要素、まず AI-Loop LANE への伝達）を受けて作成した。
- v002（2026-12-06）: AI-Loop LANE の照合への応答で指定された要素を反映した ── 層の最小形（二層）と標準形（三層＋補足）の切り分け、契約の欄（目的／柵／経路ごとのタップ／終了条件／停止条件）、検査の fail-closed の規則、注釈つき実例（§16 の抜粋）、封の1行、履修の接続（段と証拠）、入れないものの明記。

EOF::AI_MAMMOTH_AI_GRAPH_DEPLOYMENT_KIT::v002
