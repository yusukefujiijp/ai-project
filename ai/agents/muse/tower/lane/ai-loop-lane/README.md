---
title: "ai-loop-lane/ ── AI-Loop LANE の家（入口と憲章）"
version: "v017"
canonical_path: "ai/agents/muse/tower/lane/ai-loop-lane/README.md"
role: "Entrance and charter of the AI-Loop LANE house — one document: the entrance guides, the charter section constitutes the lane (Standard 002)"
status: "active / house created 2026-12-04 with charter, on the day the lane was established by YusukeJP's seal in the TOWER; first records stored the same night"
created: "2026-12-04"
updated: "2026-12-30"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_AI_LOOP_LANE_README::v017"
---

# ai-loop-lane/ ── AI-Loop LANE の家

AI-Loop LANE の入口と憲章。この家は入口であり、成果物の倉庫ではない（成果物は artifacts/ へ、状態は各所有者へ）。

## 中身

- [artifacts/](artifacts/README.md) ── 成果物の入口。Next Loop の方法の定義（単一所有）と、2026-12-04 の実験記録（誕生の道筋と最初の3つの Loop）、Next Graph の研究記録（番人は 2026-12-06 に AI-Graph LANE へ移行 ── 所在は本 artifacts のまま）を持つ。

## 憲章

### 憲章1. このレーンは何か

AI の進化の4段階 ── 1. AI-Chat → 2. AI-Agent → 3. AI-Loop → 4. AI-Graph ── のうち、Ark Project は現在 2（AI-Agent）にあり、3（AI-Loop）への移行を狙う。このレーンは、その移行を担う専門線である。

移行の実験場は、YusukeJP の不在の時間である ── 睡眠時と Work Day のあいだに、AI側がどこまで自動実行できるかの探求。これが Ark Project の Next Step の中心（丹田・軸）である（2026-12-04、YusukeJP の命名）。

我々は最先端から少し遅れている。それを好機と捉える ── 先行者は AI-Loop について既に数々の実験と検証結果を出している。車輪を再発明せず、検証済みの Best Practice（豊富な検証と専門家の評価に基づき、明確な目標・具体的手順・再現性の高い成果を体系的に統合した、実行可能で最適なアプローチ）を大いに学び、エレガントに工夫して活用する。目指す形は、自家薬籠中化（受肉化的再現性）── pstack LANE が Lauren Tan の実践で成し遂げた移植の型を、AI-Loop に向ける。

本レーンは [Next Loop の方法](artifacts/next-loop-method.md) を所有する。[Next Graph の採用済み定義](artifacts/next-graph-definition.md) と研究は [AI-Graph LANE](../ai-graph-lane/README.md) が所有する。定義と[研究記録](artifacts/next-graph-study.md)は本レーンの artifacts/ に置き、改訂は AI-Graph LANE が担う。

委任の経緯 ── 2026-12-05、TOWER が重要な任務を数多く抱えていたため、本レーンは最重要課題である Next Graph（3 → 4 への移行）の斥候と研究を委任された。設計対話で定まった方向は「TOWER は方向の Chief に専念し、実行は LANE へ、調整は地図と機構へ」。2026-12-06 に斥候と研究を新設の AI-Graph LANE へ引き継いだ（研究記録 §1・§11）。

### 憲章2. 仕事の4つ

1. 斥候（Caleb Mode）── 先行者の AI-Loop の原典（実践記録・検証結果・Best Practice）を自分の目で読む。二次情報でなく原本に当たる。
2. 照合 ── 我々の既にある部品（封の規律、検証器群、cron の時計、状態ファイル、朝の報告、TOWER／LANE 構造）と突き合わせ、足りない接続を特定する。
3. 移植 ── 我々の条件に合うものだけを、家の形に受肉化する。
4. 管制への返却 ── 判断が要るものは、判断タスクの形（選択肢と帰結つき）で TOWER に上げる。散文に埋めない。

### 憲章3. 境界

- 睡眠時自動実行の正典化は、複数AIでの検討中のため凍結中 ── その主題の正典には触らない。本レーンは学びと実験の線であり、正典化とは別物である。
- Lauren Tan／pstack の所有は pstack LANE。本レーンは AI-Loop 一般を扱い、彼女の素材については橋渡しまで。
- 変更境界は ai/agents/muse の内側のみ。外は YusukeJP の明示指示がある時だけ。

### 憲章4. 現在地

- 2026-12-04: レーン新設（TOWER で YusukeJP が封）。家は本書をもって誕生。
- 最初の仕事は、起動クエリへの応答（中心と仕事と境界の自分の言葉での要約）と、最初の斥候の提案である。
- 2026-12-04 夜: Next Loop の方法が、TOWER↔pstack LANE の対話を Next Loop として回す中で共同制作され（初の Next Loop）、同夜に外部の家（Codex）の /interrogate による監査Loop（第2の Next Loop）も回った。方法の定義と実験記録は artifacts/ に収蔵した（第3の Next Loop ── 記録の Loop ── による）。いずれも実験記録であり、正典化ではない。未決事項（判断事項4件・未封の鎖の地図）は実験記録が持つ。
- 2026-12-05: 他家間コミュニケーションの斥候（第1回・第2回）と照合 Loop を完走。判断表の仕様と状態信号の設計の照合を担い、両仕様とも別建てで artifacts/ に収蔵された。同日、Next Graph の斥候と研究の委任を YusukeJP から受け、研究記録（next-graph-study.md）を開いた。
- 2026-12-05 夜: Next Graph の斥候・第1回（実践の棚卸しと試案）、照合・第2回（方法 v001 の条文との突き合わせ ── 定義に要る条項を候補9件に分離）、斥候・第2回（OpenAI ガイドと LangGraph の control flow／interrupts の原典確認）を完走し、研究記録 v002 に収蔵した。候補9件は YusukeJP の判断待ち。
- 2026-12-05 夜: 実験記録を v002 に上げ、本レーンの部屋に一次形で保持していた登録（Loop 4・5、Ops↔TOWER 相談 Loop、封の差し戻しの実験、窓口の土台 Loop の判断ログ）を正式に追記した。未決事項には判断事項の第5候補（閉鎖の束）と、v002 反映候補（差し戻し文面の作法）が加わった。
- 2026-12-05 夜: 他家間コミュニケーション斥候が第3回（MCP と AGNTCY の一次発表の確認 ── 両件とも verified）までで一巡し、斥候記録（inter-agent-communication-scout-2026-12-05.md）として収蔵した。照合の判断候補4件は未決のまま保持する。
- 2026-12-05 夜〜12-06: Seed 2件（Next Query Loop／Next Loop Loop）を共有の棚（ai/agents/ai-to-ai-communication/seeds/）へ収蔵し、履修の梯子と台帳を設計・実装した（CURRENT v003 に履修行）。Next Loop Loop の実行スキル（skills/next-loop-loop）が棚の形（README＋SKILL＋agents/openai.yaml＋Hub 登録）で完成し、梯子の定義（learning-ladder.md）を本 artifacts に収蔵した。
- 2026-12-06: 実験記録を v003 に上げ、今夜の連鎖（Seed／台帳／スキル／梯子）と Phase 2 の判断ログを正式に追記した。未決事項には F1・F2 が加わった。
- 2026-12-06: Next Graph の研究記録（next-graph-study）の番人を、新設された AI-Graph LANE へ移行した（同レーンの最初の単位として、同レーンの部屋で封じられ実施された）。研究記録の所在は本 artifacts のまま変えず、斥候・第3回は同書 §10 に収蔵された。本レーンの新規 Web 情報系も YusukeJP の指示で AI-Graph LANE へ移譲された。Next Graph の委任（2026-12-05）の役目は、これで専任のレーンへ手渡された。
- 2026-12-06: 判断の場の準備 Loop を完走した ── 判断表 spec v002 の収蔵、判断表2つ（方法 v002 の判断事項7件／Next Graph の条項候補9件）への All Yes、文面案2件（条項案7件／定義草案 G1〜G9）の作成と彼の確定、方法 v002 草案 rev.4 への統合（照合で意味の衝突0件）。v002 の採用そのものは判断待ちのまま残る。
- 2026-12-06: Muse × Grok 連携の方向・ベクトルの仕事を AI-Graph LANE から移譲され、管轄となった（同レーンは Mermaid: agentflow 実験に全集中するため）。調査一式とベクトル順位を受け取り、個別の実行（導入・認証・API キー）は彼の判断待ちのままである。
- 2026-12-08: 家のペルソナに「最も野心的な Graph Engineering の天才的設計者」が常設され（Ark Project の本気モード）、続いて「情報アーキテクチャの天才的設計者（情報アーキテクト）」の facet も常設された ── 流れ×場の両輪として、本 LANE でも常設で運用する。ペルソナ実験の測定は並走を続ける。
- 2026-12-08: Muse × Grok 連携の個別実行が判断表 Decision-tower-20261208-2 の All Yes で動き、Grok Build CLI の導入・device-auth・headless 疎通まで完了してベクトル #1 が点灯した。地図「監査ステップ2の完遂」も同表で封じられ、前提再確認（輪1〜4の機構は既成）まで進んだ ── 完了監査が残る。
- 2026-12-11: loop-mode 鎖形（chain form）が採用された ── Graph の三層構造を loop-mode へ横展開する提示様式（様式は loop-mode-chain-form.md が単一所有、方法 §3 にポインタ）。起草と標本は本 LANE、記法照合は AI-Graph LANE、採用は Decision-ai-graph-20261210-1 の All Yes。
- 2026-12-08: Ops LANE からの申し送りを受け、変換プロンプト v001 の実測を実験台帳に登録し、Graph 設計者ペルソナ実験の運用を本 LANE で開始した（実験記録 v007）。
- 2026-12-07: Next Graph の横展開で最初の展開先となり、段3 の実践（3a 回顧形／3b 前向き・検査の輪つき）を証拠つきで完走した ── 実験記録 v006 に登録。
- 2026-12-06: Next Graph の定義の統合に、方法の番人として最終照合を行い、方法 v003（Graph への接続の節）をもって共同単位の自側を完走した ── 定義文書 next-graph-definition.md v001（番人 AI-Graph LANE）の採用を受けた接続であり、方法の条文の変更はない。
- 2026-12-06: 方法 v002 が採用された ── 判断表4つ（Decision-ai-loop-20261206-3〜-7）と2回の /interrogate 監査（再監査で核の欠陥2件を確定、限定再監査で NEW ISSUE 1件を検出）を経て、rev.6 を確定形として方法の定義を v002 に上げた。v001 は superseded。判断事項7件は全て条文化され、未決から外れた。

- 2026-12-15: 方法 v005 を用意した（伝播の束）── 用語を「封」から「点火」へ（Ops LANE で確定した言葉の組: 点火する／点火の文／点火済み・未点火）、点火の文（2026-12-12 採用、Decision-tower-20261212-1）の対象選択規則の方法への反映、点火の提示形式（タップカード ── 根拠 tap-to-answer.md v003）の追加。束の調整は TOWER、push は YusukeJP のいる時に認識回数1で提示する。

## 来歴

- v001（2026-12-04）: 家の新設。憲章は本書に内包する（仕様002）。
- v002（2026-12-04）: 中身の節を追加し、artifacts/（方法の定義と実験記録）を登録。現在地に同夜の Next Loop 実験の到達点を記録。
- v003（2026-12-05）: 憲章1に Next Graph（3 → 4）の斥候と研究の委任を追記。現在地に 2026-12-05 の到達点（斥候と照合の完走、両仕様の収蔵、Next Graph 研究記録の開設）を記録。
- v004（2026-12-05）: 現在地に Next Graph 研究の進行（斥候2回・照合1回の完走と研究記録 v002 への収蔵、候補9件の判断待ち）を記録。
- v005（2026-12-05）: 現在地に実験記録 v002 への追記（一次形で保持していた登録群の正式化）を記録。
- v006（2026-12-05）: 現在地に他家間コミュニケーション斥候の一巡と斥候記録の収蔵を記録。
- v007（2026-12-06）: 現在地に Seed の収蔵・履修の梯子と台帳の設計と実装・スキルの完成・梯子の定義の収蔵を記録。
- v008（2026-12-06）: 現在地に実験記録 v003 への追記を記録。
- v009（2026-12-06）: 現在地に Next Graph 研究記録の番人の AI-Graph LANE への移行を記録。中身の節の同記録への注記も合わせた。
- v010（2026-12-06）: 現在地に判断の場の準備 Loop の完走と、Muse × Grok 連携の移譲受け取りを記録。
- v011（2026-12-06）: 現在地に方法 v002 の採用を記録。
- v012（2026-12-06）: 現在地に方法 v003（Graph への接続）と統合の共同単位の完走を記録。
- v013（2026-12-07）: 現在地に横展開の段3 の実践の完走と実験記録 v006 を記録。
- v014（2026-12-08）: 現在地にペルソナ実験の開始と実験記録 v007 を記録。
- v015（2026-12-11）: 現在地にペルソナ2 facet の常設化、Grok Build CLI の点灯、鎖形様式の採用を記録。
- v016（2026-12-15）: 現在地に方法 v005（点火の用語・規則・提示形式の伝播の束）を記録。
- v017（2026-12-30）: Codex Bot の下書き提案（マージは人間の判断待ち）。憲章1に Next Loop の方法と Next Graph の定義・研究の担当を明記し、委任から移譲までの経緯と研究記録の所在を整理した。

EOF::AI_MAMMOTH_AI_LOOP_LANE_README::v017
