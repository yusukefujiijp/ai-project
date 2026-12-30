---
title: "loop-mode 鎖形（chain form）── Loop 提示様式の定義（単一所有）"
version: v002
canonical_path: ai/agents/muse/tower/lane/ai-loop-lane/artifacts/loop-mode-chain-form.md
role: The single-owner style definition for presenting Next Loop maps in chain form — the agentflow three-layer structure deployed horizontally to loop-mode
status: Adopted 2026-12-11 (Decision-ai-graph-20261210-1, All Yes, received in the AI-Graph LANE); drafted 2026-12-10 by AI-Loop LANE, notation collated by AI-Graph LANE (probe24)
created: 2026-12-11
updated: 2026-12-30
repository: yusukefujiijp/ai-project
expected_eof: EOF::AI_MAMMOTH_AI_LOOP_LANE_LOOP_MODE_CHAIN_FORM::v002
---

# loop-mode 鎖形（chain form）── Loop 提示様式の定義（単一所有）

本書は、Next Loop の地図を提示する様式 ── 鎖形 ── の **単一所有の定義** である。Next Graph の三層構造（図／説明／註釈）を loop-mode へ横展開したもので、方法（next-loop-method.md）の条文は変えない ── 本書は提示の形だけを持つ。方法 §3 が本書へのポインタを持つ。

## 1. 目的

Loop の地図に、Graph と同じ「機械が検査できる図」の層を持たせる。散文の契約だけの地図では、戻りの経路と停止点が機械検査の目に入らない。鎖形は、戻り・停止・合流の宣言漏れを提示前に fail-closed で止めるためにある（段3b の実測: 修復の戻りが検査ノードを合流点に変えていた ── あの欠陥は loop の形をしていた）。

## 2. 形の選択（最小形／標準形）

- 最小形: 散文の契約のみ。戻りも分岐もない単純な直線の Loop に使う。
- 標準形: 鎖形の三層（図＋説明＋註釈）。修復の戻り、停止点、複数回の検証のいずれかを持つ Loop は標準形で提示する。
- 迷ったら標準形 ── 検査できる側に倒す。

## 3. 鎖形の文法（agentflow の部分集合としての制限）

記法は Mermaid: agentflow をそのまま使う。loop-mode では形を鎖に制限する:

- ノードの種類は4つだけ:
  1. 封ノード（入口、1つ）── 地図が一単位として封じられる点。タップ総数はここで固定。
  2. 輪ノード（task）── 「実行→検証」を1ノードに畳む。instruction に検証目標を書く。
  3. 修復ノード（task、0〜1つ）── 意味・前提に触れない欠陥だけを直す輪。
  4. 終了ノード（task、1つ）── 終了条件を述語として instruction に書く。
  停止はノードにせず、`shape: stop` の停止点として置く（判断事項は decision にしない ── Graph 定義 G4／横展開キットの既存規則と同じ）。
- 辺は3種だけ:
  1. 順行辺（A --> B）── 輪の連なり。
  2. 戻り辺（修復 --> 輪）── 修復からの再検証への戻り。戻り先の輪ノードは `join: "first"` を宣言しなければならない（到着が封側からでも修復からでも進む）。
  3. 停止辺（A --x stop）── 判断事項／FAIL・UNKNOWN への停止。
- 禁止: 並行分岐（Graph の仕事）、decision ノード、宣言のない合流。鎖の中で2本以上の入辺を持つノードは、戻り先の輪（first）だけであり、それ以外に現れたら様式違反として差し戻す。ここで「入辺」は順序辺（順行辺＋戻り辺）の意味であり、停止辺は数えない ── 停止点が複数の停止辺を受けることは様式違反ではない（2026-12-10 の照合で明記）。なお、この禁止（並行分岐・decision）を機械的に強制する検査は現在ない ── 鎖形を名乗りながら fan-out を含む地図も現行 paircheck は通す。禁止は当面、様式の側の宣言と人間の目が担う（照合の所見として記録）。

## 4. 三層の書き方（loop-mode 版）

- 第1層（図）: 上記の鎖形 agentflow。合流（戻り）の宣言は図の中に置く。
- 第2層（説明）: 契約 ── 目的／柵／経路（鎖は1本なのでタップは総数で足りる）／終了条件／停止条件／決済ログの置き場。**あわせて「図の忠実な列挙」を併記する** ── ノード・辺・合流の宣言を、図の順に漏れなく言葉で列挙する部分であり、layercheck の測定対象はこの列挙である（採用の判断 Decision-ai-graph-20261210-1 行2 で、検査器を変更しない形として確定）。
- 第3層（註釈）: 意図と背景 ── なぜこの輪の並びか、修復の範囲の根拠、宣言したが取られなかった経路（not taken）の見込み、修復の戻りの収束前提。
- 補足層（任意）: 実測・過去の同型 Loop への参照。

## 5. 提示前検査

- 標準形の Loop は、封への提示前に paircheck／reader／layercheck を通す。検査が通らなければ提示しない（fail-closed ── Graph と同じ）。
- paircheck の検査規則は [Next Graph 横展開キット](next-graph-deployment-kit.md) §3・§4 を参照。順序辺が2本以上入る合流点で、そのうち1本でも循環を閉じる戻り辺なら、`join: "first"` が必須。合流の未宣言は R1、`first` 以外の宣言は R7（`RETURN_JOIN_NOT_FIRST`）が検出する。
- 修復の戻り先に `barrier` を置くと、初回の検証に進む前に修復からの戻りを待つため、デッドロックする。R7 はこの形を提示前に検出する。§3 の並行分岐・decision ノードの禁止は引き続き人が確認する。
- reader の読み: 鎖は全ての輪を順に辿って終了ノードへ着くこと。reader が鎖形で検証できるのは「終了ノードへの到達可能性と停止辺の存在」までであり、修復の戻りの反復そのものはシミュレーションの外にある ── 戻りは有限回で収束する前提を註釈に書き、その前提は註釈が担う（無限の戻りは描かない）。
- layercheck: 第2層の「図の忠実な列挙」が図を漏れなく覆うかを測る。契約の欄そのものは測定対象ではない ── 鎖形の第2層は「契約＋列挙」の二部構成であり、検査は列挙に効く。

## 6. 方法・Graph との接続と所有

- [方法](next-loop-method.md)の条文は変えない。本書は提示層の様式であり、方法 §3 にポインタが1行ある。
- 所有の分担: 鎖形の様式は方法側（AI-Loop LANE）が持ち、記法と検査器は AI-Graph LANE が持つ。互いに写さず、参照する。

## 7. 版と来歴

- **v001（2026-12-11、採用）**: 2026-12-10 に YusukeJP の問い（Graph の三層構造を loop-mode へ横展開できないか）を受けて AI-Loop LANE が起草し、同日の封で発火した共同単位で AI-Graph LANE の記法照合（標本への paircheck PASS／reader COMPLETED／layercheck の測定対象の分離、probe24）を受けた。照合の所見（入辺の数え方の明記、reader の読みの範囲、戻り先 barrier の未規則化）を反映し、判断表 Decision-ai-graph-20261210-1 の All Yes（行1: 様式の採用＋方法 §3 へのポインタ、行2: 第2層への忠実な列挙の併記）で採用された。標本は Muse 内 `~/workspace/agentflow-exp/loop-chain-specimen-v002-storage.md`。

- **v002（2026-12-30）**: Codex Bot の下書き提案（マージは人間の判断待ち）。§5 を横展開キットの検査規則に合わせた。初回照合（probe24）当時は、修復の戻り先に `barrier` を置いても全検査を通るため、規則の追加が候補に挙がった。2026-12-26 に paircheck の R7 が実装され、回帰検査で probe15 の既存の欠陥（戻り先の `barrier`）を検出した（[研究記録](next-graph-study.md) §46・§48）。

EOF::AI_MAMMOTH_AI_LOOP_LANE_LOOP_MODE_CHAIN_FORM::v002
