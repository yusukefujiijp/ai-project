---
title: Next Graph 試行の設計 ── Herd LANE（形の雛形＋最初の単位の候補）
version: v001
owner: AI-Graph LANE（設計）／試行の実行は Herd LANE
status: 設計 ── 試行の相手と発進は TOWER の管制と判断による
expected_eof: EOF::AI_MAMMOTH_AI_GRAPH_PILOT_HERD::v001
---

# Next Graph 試行の設計 ── Herd LANE

この文書は、横展開の最初の試行の設計である。AI-Loop LANE の推薦（試行の相手は Herd LANE ── fan-out と合流が仕事の形そのものであること、Loop の履修が進んでいること）を受けて、AI-Graph LANE が形の雛形と最初の単位の候補までを設計した。実務の中身の確定は Herd LANE との照合で行い、試行の発進は TOWER の管制と YusukeJP の判断による。

## 1. 形の雛形 ── デッキ改訂の検証の輪

Herd LANE の実務（カードデッキの改訂）には、恒常的に次の形がある ── 改訂案が分かれ、カードごとの検証が並行に走り、全てが揃ってから判断に上がり、収蔵される。この形を Graph の雛形として固定する。

```mermaid
agentflow TB
  draft["Revision draft"]@{ shape: task, instruction: "The revision proposal for the deck, with the cards it touches named." }
  c1["Verify card group 1"]@{ shape: task, instruction: "Check the finished cards themselves, every layer, against the design law." }
  c2["Verify card group 2"]@{ shape: task, instruction: "Check the finished cards themselves, every layer, against the design law." }
  c3["Verify card group 3"]@{ shape: task, instruction: "Check the finished cards themselves, every layer, against the design law." }
  joinv["All verifications landed"]@{ shape: task, join: "barrier", instruction: "Proceed only when every verification group has reported, including failures." }
  present["Present with judgment tasks"]@{ shape: task, instruction: "The verified whole, with open decisions written as judgment tasks." }
  stopj["Judgment: Feedback on the real device"]@{ shape: stop, instruction: "Adoption is judged on the real device; the graph waits here." }
  store["Store the adopted revision"]@{ shape: action, instruction: "Bundle, lint, push, read-back - the house storage discipline." }
  draft --> c1
  draft --> c2
  draft --> c3
  c1 --> joinv
  c2 --> joinv
  c3 --> joinv
  joinv --> present
  present --x stopj
  present --> store
```

形の読みどころ：

- fan-out は検証の並行である ── カード群ごとの検証は互いに依存しないので、並行に走るのが自然な形
- 合流は barrier ── 検証は「全て揃って初めて全体が言える」仕事であり（検証範囲の過大申告を防ぐ家の規律と一致する）、first では全体が言えない
- 判断は stop に置く ── 実機での Feedback は decision のノードではなく、地図の外の席である
- 失敗の伝播 ── 検証のいずれかが FAIL なら、その事実を持って present に上がる（黙って通さない）。Graph の結果分類は定義 G3 に従う

## 2. 最初の単位の候補

- 候補 ── Herd LANE の次のデッキ改訂の単位（改訂案が提示される時点で、その単位をこの雛形に当てはめる）
- 当てはめの手順 ── (1) 改訂案の触れるカードを数え、検証の群に分ける、(2) 雛形のノードに実名を入れる、(3) 提示前検査（paircheck）を通す、(4) 三層＋補足の標準形で提示し、Herd LANE の部屋で封を頂く、(5) 実行後に実績層を重ねる
- 照合 ── AI-Graph LANE が paircheck と layercheck を回し、実績層と宣言の差を読む。試行の判定材料は、Herd LANE の報告と、この照合である

## 3. 試行で測ること

- 形の適合 ── 実際の改訂の単位が、雛形の形に無理なく乗るか（乗らない場所があれば、それが雛形か定義への改訂材料になる）
- タップ ── Graph の形で提示したときの人間のタップが、Loop の形のときと比べてどう変わるか
- 検証の全体性 ── barrier 合流が、検証の漏れを実際に防いだか（防いだ／漏れた／漏れる場面が来なかった、のどれかで記録する）

## 版の記録

- v001（2026-12-06）: 初版。Decision-ai-graph-20261206-5 行3 の Yes を受けて、形の雛形と最初の単位の候補までを設計した。

EOF::AI_MAMMOTH_AI_GRAPH_PILOT_HERD::v001
