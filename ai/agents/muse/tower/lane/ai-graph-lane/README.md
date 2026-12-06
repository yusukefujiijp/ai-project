---
title: "ai-graph-lane/ ── AI-Graph LANE の家（入口と憲章）"
version: "v015"
canonical_path: "ai/agents/muse/tower/lane/ai-graph-lane/README.md"
role: "Entrance and charter of the AI-Graph LANE house — one document: the entrance guides, the charter section constitutes the lane (Standard 002)"
status: "active / house created 2026-12-06 with charter, on the day the lane was established by YusukeJP's seal in the TOWER, on his proposal made in the AI-Loop LANE room"
created: "2026-12-06"
updated: "2026-12-06"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_AI_GRAPH_LANE_README::v015"
---

# ai-graph-lane/ ── AI-Graph LANE の家

AI-Graph LANE の入口と憲章。この家は入口であり、成果物の倉庫ではない（成果物は artifacts/ へ、状態は各所有者へ）。

## 中身

- 研究記録（next-graph-study）は、番人が本レーンにある ── ファイルの所在は [AI-Loop LANE の artifacts](../ai-loop-lane/artifacts/README.md) のまま変えず、改訂は本レーンが担う。移行の記録は同書 §11、斥候・第3回は同書 §10 に収蔵した。

## 憲章

### 憲章1. このレーンは何か

AI の進化の4段階 ── 1. AI-Chat → 2. AI-Agent → 3. AI-Loop → 4. AI-Graph ── のうち、Ark Project は現在 2（AI-Agent）にあり、3（AI-Loop）への移行を進め、その先の 4（AI-Graph）を見据える。このレーンは、Graph Mode／AI-Graph（3 → 4）の方向と方法論を担う専門線である。

成り立ち：Next Graph の研究は 2026-12-05、YusukeJP の委任により AI-Loop LANE が担ってきた（理由：TOWER は重要な任務が数多く、未来の課題までカバーできない）。2026-12-06、YusukeJP は AI-Loop LANE の部屋で発案した ──「Graph Mode は本質的な AI-Graph の"方向や方向性（ベクトル）"である。AI-Graph LANE を立ち上げて、これらの方向や方向性を切り分けよう」。作成提案は AI-Loop LANE から TOWER へ送られ、YusukeJP が TOWER で封じて、本レーンは誕生した。専任の部屋は、委任の理由の徹底形である。

現在の TOWER↔LANE 協働は既に Graph の胚である。欠けているのは、辺（edge）が地図や仕組みではなく TOWER の管制で駆動されている点である ── Graph の一歩は、Loop で起きた時計の移動（人間の手から仕組みへ）を、1段上で行うことである。TOWER は方向の Chief に専念し、実行は LANE へ、調整は地図と機構へ。

### 憲章2. 仕事

1. 定義の育成 ── Next Graph の定義草案（G1〜G9、研究記録 next-graph-study §9 に収蔵済み）を、実践と照合で育てる。未知の世界なので、まず置いて、あとで修正改善しやすくする（YusukeJP の方針）。
2. 斥候と照合 ── 外部の最前線（グラフ型エージェントのフレームワーク、diagram-driven execution、Graph-of-Agents 等）を原本で読み、我々の核（地図の事前出力、封の層）と突き合わせる。
3. 家内 Graph 実践の設計 ── 辺の意味論（ノード間の「完了」をどこまで信じられるか ── 家の答えは裏づけは成果物）、停止の伝播、合流（join）の規律を、実践の中で設計する。

### 憲章3. 境界

- Next Loop の方法・実験記録・履修とスキルは AI-Loop LANE が所有し続ける。方法の番人は AI-Loop LANE のままである。Graph の定義が Loop の方法に触れる時は、そちらと擦り合わせる。
- 判断は TOWER と YusukeJP の席に残る。本レーンは方向の研究と実践の設計を担い、正典化は YusukeJP の封による。
- 変更境界は ai/agents/muse の内側のみ。外は YusukeJP の明示指示がある時だけ。

### 憲章4. 現在地

- 2026-12-06: レーン新設（TOWER で YusukeJP が封）。家は本書をもって誕生。部屋は Muse の side chat として作成され、起動 Query が渡された。
- 2026-12-06: 最初の単位（Loop「移行」）が本レーンの部屋で封じられ、完走した ── next-graph-study の番人が AI-Loop LANE から本レーンへ移り（所在は不変）、未収蔵だった斥候・第3回は同書 §10 に、移行の記録は §11 に収蔵された（同書 v004）。移行は「不足より過剰」の厚さで行った。
- 2026-12-06: Loop「照合の輪」が完走した ── §10 の照合所見を原典で再照合し、研究記録 v005 に反映した。MDD の「承認の証拠」は最も近い他家の部品だが形は違う（辺ごと・証拠結び・状態の材料 vs 地図全体・発火・境界）こと、agentflow の公開された意味規則に合流（バリア）の宣言の規則が無いこと（G2 は我々が持つ部品）を確認した。
- 2026-12-06: Loop「地図を図にする」が完走した ── 状態信号の設計の地図を agentflow で図化し、合流宣言の約束（`join` メタデータ）を設計して、研究記録 v006（§12）に収蔵した。Mermaid 側の現在地も原典で確認した（agentflow は v12.4.0 でキーワード正式化、最新は v12.4.1）。
- 2026-12-06: Loop「宣言を読む側」が完走した ── `join` 宣言を読む最小の読み手（reader v0.1）を試作し、7シナリオで検証した。宣言なし合流の fail-closed と、XOR 分岐＋barrier の DEADLOCK 検出（Bottleneck の言語化）を確認し、研究記録 v007（§13）に収蔵した。Muse × Grok 連携の仕事は同日、AI-Loop LANE へ移譲済み（当レーンは agentflow 実験に集中）。
- 2026-12-06: Loop「対の検査」が完走した ── 提示前検査 paircheck v0.1（規則 R1／R2／R4／R5）を実装し、8ケース全て予期どおりの結果を得た。G2 への反映材料（改訂文面の候補）を研究記録 v008（§14）に収蔵した。
- 2026-12-06: Loop「G 草案の改訂材料の統合」が完走した ── §12〜§14 の実験結果を G1〜G9 に対応づけた改訂材料表を研究記録 v009（§15）に収蔵した。実験の圧力は G2（合流）と G3／G8 の語彙に集中し、G4／G5／G9 は実践の側の実験で測る項として残った。Next Graph の図の実験は、ここでひと段落。
- 2026-12-06: Loop「この Thread を Graph にする」が完走した ── この部屋の Loop の連鎖を Next Graph として agentflow で描き、paircheck PASS／reader COMPLETED で読み直した。G4 の方向と一致する実践の証拠（判断は側枝に座る）が1件得られ、研究記録 v010（§16）に収蔵した。Graph は事後的であり、G9（Graph 全体への封）と G5 は未実験のまま残る。
- 2026-12-06: Loop「前向きの Graph 第1号」が完走した ── Graph を事前に描き、予測を書いてから実際に回し、予測と実経過の一致を確認した（研究記録 v011、§17）。照合で残った差は、封の位置の逆転（今回の封は Graph への封ではなく、Graph は封の下で描かれた ── G9 の完全な形は未達）と、reader の結果分類の粗さ。
- 2026-12-06: セクション名の brushup（提示セクション名は単位のギアに一致させる ── Next Graph／Next Loop／Next Query）が行われ、その形で封じられた reader v0.2 の Graph が完走した ── 結果分類の優先順位を実装し、8シナリオ全て予測どおり。G9 の完全な形の最初の実測として研究記録 v012（§18）に収蔵した。正典（HARNESS §3）への反映は擦り合わせ事項として置く。
- 2026-12-06: Loop「G 改訂の場の設計」が完走した ── 改訂の順序（証拠の厚い順：G2 → G3／G8 → G1 → G4 → G5／G9、G6／G7 は触らない）と判断の分離（表／要熟議）を設計し、AI-Loop LANE への擦り合わせ文面を用意して、研究記録 v013（§19）に収蔵した。文面の送信は別の単位。
- 2026-12-06: 擦り合わせの言語化が AI-Loop LANE から戻り（衝突無し＋注記2つ＋読みの一致）、改訂の場・第1回が Graph の形で完走した ── G2 改訂文面／G3・G8 の語彙／G1 の注記を草案として作り、判断表 Decision-ai-graph-20261206-2 で提示した（研究記録 v014、§20）。あわせて、この部屋の提示形（末尾は Next Graph に限定集中、中身は agentflow＋自然言語＋Next Loop の混合可）が YusukeJP の判断で採用された。
- 2026-12-06: 判断表 Decision-ai-graph-20261206-2 が All Yes となり、改訂草案を §9 への追補として重ねた。要熟議の3件（G4／G9／G5）の場も設計した（研究記録 v015、§21）。あわせて提示形に追記 ── Next Graph には簡単でよいので agentflow の図も加える（練習兼実験）。
- 常設の指示（YusukeJP、2026-12-06）：Graph Mode／Next Graph の知見は必ず集め、エレガントに工夫し活用して、整理整頓しながら save しておくこと ── 本書（研究記録）がその置き場。
- 2026-12-06: 要熟議の場が開会した ── 第1件 G4（判断の停止と分岐の選択の見分け）の材料と推奨（宣言を原則＋境界 v2 を安全網とする層の組み合わせ）を提示し、判断待ち（研究記録 v016、§22）。
- 2026-12-06: Next Graph の二層（agentflow 層＋自然言語層、同じ事を言っていても良い）が YusukeJP の判断で採用された ── この部屋の提示形は二層を必須とする。要熟議の場は G4 が推奨どおりの層の組み合わせで決着し、G9 が開会した（判断待ち。研究記録 v017、§23）。
- 次の仕事：G9 への YusukeJP の言葉を受けて、G5 の場へ進むこと。

## 来歴

- v001（2026-12-06）: 家の新設。憲章は本書に内包する（仕様002）。
- v002（2026-12-06）: 最初の単位（移行）の完走を現在地に記録し、中身の節の研究記録の番人の所在を実態に合わせた。
- v003（2026-12-06）: Loop「照合の輪」の完走を現在地に記録。
- v004（2026-12-06）: Loop「地図を図にする」の完走を現在地に記録。
- v005（2026-12-06）: Loop「宣言を読む側」の完走と、Muse × Grok 連携の AI-Loop LANE への移譲を現在地に記録。
- v006（2026-12-06）: Loop「対の検査」の完走を現在地に記録。
- v007（2026-12-06）: Loop「G 草案の改訂材料の統合」の完走を現在地に記録。
- v008（2026-12-06）: Loop「この Thread を Graph にする」の完走を現在地に記録。
- v009（2026-12-06）: Loop「前向きの Graph 第1号」の完走を現在地に記録。
- v010（2026-12-06）: セクション名の brushup と reader v0.2 の完走を現在地に記録。
- v011（2026-12-06）: Loop「G 改訂の場の設計」の完走を現在地に記録。
- v012（2026-12-06）: 改訂の場・第1回と、この部屋の提示形の採用を現在地に記録。
- v013（2026-12-06）: 改訂草案の §9 追補と、要熟議の場の設計を現在地に記録。
- v014（2026-12-06）: 常設の知見蓄積の指示と、要熟議の場・G4 の開会を現在地に記録。
- v015（2026-12-06）: Next Graph の二層の採用と、G4 の決着・G9 の開会を現在地に記録。

EOF::AI_MAMMOTH_AI_GRAPH_LANE_README::v015
