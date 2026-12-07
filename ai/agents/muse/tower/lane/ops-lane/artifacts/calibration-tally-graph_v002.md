---
title: "Next Graph ── Ops LANE「較正集計・第1週」v002"
version: "v002"
canonical_path: "ai/agents/muse/tower/lane/ops-lane/artifacts/calibration-tally-graph_v002.md"
role: "Graph unit record: the weekly calibration tally drawn as a Next Graph; collated PASS; executed 2026-12-08 as a sub-graph, with actuals layer"
status: "executed / COMPLETED 2026-12-08"
created: "2026-12-07"
updated: "2026-12-08"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_OPS_CALIBRATION_TALLY_GRAPH::v002"
---

# Next Graph 試行 ── Ops LANE「較正集計・第1週」v002

- 位置づけ: Next Graph 横展開（Decision-tower-20261207-3 行4 の Yes、展開順序 (2) Ops LANE）による、本レーン最初の Graph 単位。定義は next-graph-definition.md v003、使い方は横展開キット v005（どちらも AI-Loop LANE artifacts が正本。本書は複製しない）
- 状態: 照合1回目で paircheck の指摘2件を受けて修正した版。再照合を AI-Graph LANE へ依頼済み ── PASS の確認後に封へ提示する

## 段2 ── 定義の言語化（Ops LANE の言葉で）

- G1: Next Graph は、仕事を「ノード（Loop や単位）」と「辺（依存と合流の条件）」の図として先に描き、図全体を1つの封で発火させる形。構造は図に、契約（目的・柵・タップ・終了・停止）は文章に置き、提示は図・説明・解説の三層＋印つき補足で出す
- G2: 合流は、受け手のノードに join として宣言する ── 全員を待つ barrier／最初の到達で進む first／活性化した枝だけを待つ sync の3種。宣言は分岐の種類と対でなければならず、排他分岐の下流に barrier を置くと合流が永遠に揃わず行き詰まる。未宣言の合流は欠陥であり、黙って直さず差し戻す
- G3: 失敗は下流にだけ伝わり、合流点で止まって言語化される。他の分岐は止まらない。読み手の報告は COMPLETED／DEADLOCK／HALTED_BY_FAILURE／UNKNOWN の4語で分類する
- G4: 判断事項が分岐の中で出たら、止まるのはその分岐だけ。ただし判断の結果がグラフ全体の意味を変えるなら、境界 v2 が優先して全体が止まる。判断は地図の中の decision にせず、停止点に置く
- G5: 実行中の経路変更は、宣言されたノードの型と条件の内側だけ。新種の仕事の出現は意味の変更として止める
- G6: タップ数は経路ごとに数えて提示の時点で確定させ、完走報告で実際に通った経路の実績を示す
- G7: ノードへ任せる範囲の段階（信頼の梯子）は定義の外 ── 運用の文書（learning-ladder.md）が持つ
- G8: 完走は全ての終端ノードへの到達。一部が止まったままの到達は完走ではなく、到達／停止／not taken（通らなかった枝）を分けて報告する
- G9: 発火は既存の定数の封による。Graph 専用の第2の封は作らない

## 第1層 ── agentflow

```mermaid
agentflow TB
  start["Week 1 calibration tally: start"]@{ shape: task, instruction: "Open the first weekly calibration tally. Period: since the baseline of 2026-12-05. The population limits are those recorded in the calibration log." }
  colrules["Collect: rule-table changes"]@{ shape: task, instruction: "Read the AGENTS.md rule table: new registrations and effect-state changes in the period, with their evidence." }
  colcorr["Collect: observed corrections"]@{ shape: task, instruction: "Collect corrections by YusukeJP observed within the range this lane can read: TOWER handoffs and this room's record. Anything outside that range is not counted." }
  colrep["Collect: completion reports"]@{ shape: task, instruction: "Inventory this lane's completion reports in the period, and whether each carries re-checkable trace evidence." }
  tally["Compute the tally"]@{ shape: task, join: "barrier", instruction: "Proceed only when all three collections have landed. Compute the first-detector ratio and the calibration ratio. Count unattributable cases as UNKNOWN; never guess attribution." }
  verify["Verify the tally"]@{ shape: decision, join: "first", instruction: "Reconcile every number in the tally against the primary sources: the rule table itself and the reports themselves. The PASS exit splits on whether a recurrence was observed. This is the agent's own branch on verification results, not a judgment point: judgment stops at stopj." }
  repair["Repair and re-verify"]@{ shape: task, instruction: "Fix implementation defects only (miscounts, transcription gaps) and return to verification. Defects touching meaning or premises do not ride this path." }
  rollback["Roll back effect states"]@{ shape: task, instruction: "For each class with an observed recurrence, return its effect state in AGENTS.md to unmeasured, and prepare the statement of the widened rule-table.md mirror difference for the report." }
  report["Record and report"]@{ shape: task, join: "sync", instruction: "Wait only for the activated predecessor: the recurrence branch or the no-recurrence branch. Append the tally to the calibration log and report in this room." }
  stopj["Stop: to judgment"]@{ shape: stop, instruction: "A FAIL touching meaning or premises, and any judgment item, stops here and is raised to the human. This is a stop point, not a decision node: the graph waits." }
  start --> colrules
  start --> colcorr
  start --> colrep
  colrules --> tally
  colcorr --> tally
  colrep --> tally
  tally --> verify
  verify -->|PASS / recurrence| rollback
  verify -->|PASS / no recurrence| report
  verify -->|FAIL / implementation| repair
  repair --> verify
  rollback --> report
  verify --x stopj
```

## 第2層 ── 説明層（忠実な核）

- ノードは10個 ── start（集計の開始）／colrules（ルール表の収集）／colcorr（訂正の観測の収集）／colrep（完了報告の棚卸し）／tally（集計）／verify（検証）／repair（修復と再検証）／rollback（効果状態の差し戻し）／report（記録と報告）／stopj（停止点 ── 判断へ）
- start から colrules・colcorr・colrep へ3本の辺が出る（fan-out、並行）
- colrules・colcorr・colrep の3本は tally に入る ── 合流の宣言: tally は `join: "barrier"`（3つの収集が全て到達するまで進まない。前任者はいずれも無条件の並行タスクであり、分岐の下流ではない）
- tally から verify へ1本の辺が出る。verify への入辺は合計2本（tally からと、repair からの戻り）であり、verify は合流点でもある ── 合流の宣言: verify は `join: "first"`（tally からの到着でも repair からの戻りでも発火する）
- verify は分岐点であり decision の形を持つ ── これは検証結果による AI の側の分岐であって、判断事項の分岐ではない（判断は stopj にのみ置く）
- verify からはラベルつきの分岐が3本出る ── 「PASS / recurrence」は rollback へ、「PASS / no recurrence」は report へ、「FAIL / implementation」は repair へ
- repair から verify へ戻る辺がある（修復の経路 ── 実装の欠陥だけを運び、再検証へ戻す）
- rollback から report へ1本の辺が出る ── 合流の宣言: report は `join: "sync"`（前任者は verify の直行と rollback の2つで、その手前は排他分岐「PASS / recurrence」「PASS / no recurrence」によりどちらか一方だけが活性化する。活性化された前任者だけを待つ）
- verify から stopj へ停止の辺（--x）が出る ── 意味・前提に触れる FAIL と判断事項はここで止まる。stopj は decision のノードではなく停止点である
- 目的: 較正ログの第1週の集計（baseline の次の集計）が、原資料と照合済みの数値で記録され、この部屋で報告された状態にする
- 柵: ~/AGENTS.md の規則表（読み取り。再発時の効果状態の差し戻しのみ書き込み）／~/workspace/ops-lane/calibration-log.md（追記）／この部屋での報告。repo への push はしない
- 経路ごとのタップ:
  - 経路A（PASS・再発なし）: 封1回＋承認0回 ＝ 1回
  - 経路B（PASS・再発あり）: 封1回＋承認0回 ＝ 1回（AGENTS.md の差し戻しはローカル編集で、承認カードは無い）
  - 経路C（FAIL・実装の欠陥 → 修復 → 再検証）: 経路AまたはBへ合流する。タップは変わらず1回
  - 経路D（意味・前提の FAIL、または判断事項 → stopj で停止）: タップ1回。停止の後の判断への応答は、この地図のタップには数えない
- 終了条件: 第1週の2指標が原資料との照合を通過した数値で較正ログに記録され、この部屋で報告されていること
- 停止条件: 終了条件の達成／stopj での停止（判断事項・意味と前提に触れる FAIL）／UNKNOWN（未宣言の合流が実行時に見つかった場合を含む）／人間の STOP
- 補足 ── 集計の母集団の限定（本レーンが読める範囲のみ、範囲外は数に入れない）は baseline の記録どおりであり、この地図でも colcorr の指示に明記した
- 補足 ── rollback が作る「ミラー差分の拡大の明記」は、運用モデル表の置き場を巡る相談 Loop の結論（2026-12-05）で必須とされた申告であり、経路Bの報告に含める

## 第3層 ── 解説層

- なぜこの形か ── 集計は「集める」仕事が3つに分かれ、どれが欠けても数値が意味を持たない。だから収集は並行に走らせ、合流は barrier で全員を待つ。逆に集計の後は「再発があったか」で世界が2つに分かれる排他分岐であり、ここに barrier を置くと永遠に揃わない（家の実測した行き詰まりそのもの）── だから報告の合流は sync にした。この非対称が、この単位の Graph としての核である
- 修復の経路を地図の内側に宣言した ── 数え間違いのような実装の欠陥は、止まらずに直して再検証へ戻る。ただし意味や前提に触れる欠陥は修復に乗せず、停止点へ送る（キット §3 の上限どおり）
- 判断は地図の外の席に置いた ── stopj は「AI が選ぶ分岐」ではなく「人間へ上げる停止」であり、decision のノードにはしていない。対して verify が decision の形を持つのは、検証結果（照合の合否と欠陥の種類）による AI の側の分岐だからであり、判断事項の分岐ではない ── この2つを混同しないことが、照合1回目の指摘で精密になった
- 読みどころ ── この単位は本レーンの定常業務（較正集計）の最初の1回を Graph で描いたもので、大きさは小さい。分岐と合流の対の規則が実務の形で正しく噛むかを見る試行として、ちょうど良い大きさである

## 照合と修正の記録

- v001 の自己点検（描いた本レーン）: R1・R2・R4・R5／LC1〜LC3 は通過の見立てだった
- 照合1回目（AI-Graph LANE、2026-12-07）: layercheck は **PASS**。paircheck は **FAIL（2種）** で差し戻し
  - LABEL_ON_NON_BRANCH ×3 ── verify の出口3本にラベルがあるのに verify が task の形だった。ラベルは分岐の辺に付くもので、分岐点は decision の形でなければならない（自己点検の R4・R5 は「ラベルの有無」までで、「分岐点の形」を見ていなかった）
  - JOIN_UNDECLARED ── verify への入辺は2本（tally からと repair からの戻り）で、修復の輪の戻り先が verify 自身を合流点にしていた（自己点検の R1 の数えから漏れていた）
  - reader は UNKNOWN（未宣言の合流で fail-closed に停止）
- v002 の修正（2点）: verify を decision の形にし、`join: "first"` を宣言した（AI-Graph LANE が同形で paircheck PASS を検証済み）。説明層にも verify の合流宣言と decision の意味（AI の側の分岐であり判断ではない）を反映した
- 照合で分かった検査器側の事実: report の sync は定義 v003 の意図どおりの使い方だった。一方 reader v0.3 は活性化をノード単位で計算していたため経路B（再発あり）を DEADLOCK と誤読した ── 活性化を辺単位に精密化した reader v0.4 で再検査され、経路A・B ともに COMPLETED（証拠は agentflow-exp/probe16-*.json と reader4.py）
- 再照合（AI-Graph LANE、2026-12-07）: paircheck **PASS**／layercheck **PASS**／reader v0.4 で経路A・経路B ともに **COMPLETED**（not taken の記録も正しい）。証拠は agentflow-exp/probe19-check-results.json。これを受けて、本書を封へ提示した

## 実績層（2026-12-08 実行）

- 実行の形: 親 Graph「較正集計・初回の発火」の部分グラフとして発火（対象期間は判断表 Decision-ops-20261208-1 行2 により「初回（短縮）」2026-12-05 → 2026-12-08）
- 実行順序: start → colrules／colcorr／colrep（並行）→ tally（barrier ── 3収集とも到達）→ verify → 「PASS / no recurrence」の出口 → report
- 結果分類: **COMPLETED**（全ての終端ノードに到達）
- not taken: 「PASS / recurrence」→ rollback の経路／「FAIL / implementation」→ repair の経路／stopj への停止の辺 ── いずれも通らなかった。再発による差し戻しの対象は無かった（「効果確認済み」のクラスが存在しないため）
- 数値: 指標1 は期間内 2/2（累積の帰属可能分 6/6、UNKNOWN 2件）、指標2 は期間内 2/2（累積 5/5）。較正ログの「初回（短縮）」の記録が本体

EOF::AI_MAMMOTH_OPS_CALIBRATION_TALLY_GRAPH::v002
