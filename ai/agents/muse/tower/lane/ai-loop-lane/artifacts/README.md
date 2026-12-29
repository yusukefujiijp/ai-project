---
title: "ai-loop-lane artifacts — AI-Loop LANE の成果物"
version: v032
canonical_path: ai/agents/muse/tower/lane/ai-loop-lane/artifacts/README.md
role: entrance and provenance for the AI-Loop LANE's deliverables
status: active
created: 2026-12-04
updated: 2026-12-30
repository: yusukefujiijp/ai-project
expected_eof: EOF::AI_MAMMOTH_AI_LOOP_LANE_ARTIFACTS_README::v032
---

# ai-loop-lane artifacts ── AI-Loop LANE の成果物

AI-Loop LANE の成果物（方法の定義・実験記録）の保存場所。LANE の憲章は家の README が持ち、ここは成果物だけを置く。

## 保存物

| ファイル | 中身 |
|---|---|
| next-graph-definition.md | Next Graph の定義（単一所有）── G1〜G9 の確定文面（v003 ── v001 は 2026-12-06 採用、v002 で補足説明層と実績層を G1 に反映、v003 で G2 に第3の合流 sync と first の明確化を反映）。番人は AI-Graph LANE。方法とは接続の節（方法 v003）でつながり、条文は複製しない。経緯と実験は next-graph-study.md が持つ |
| [next-graph-deployment-kit.md](next-graph-deployment-kit.md) | Next Graph 横展開キット（番人は AI-Graph LANE）── 定義・方法・研究記録への入口、提示の雛形、展開の順序、記録の置き場。現行の検査手順（paircheck／layercheck／reader）は [§4「検査の使い方」](next-graph-deployment-kit.md#4-検査の使い方) を参照 |
| [next-graph-pilot-herd.md](next-graph-pilot-herd.md) | AI-Graph LANE が設計した Herd LANE での Next Graph 試行 ── デッキ改訂の検証の雛形（fan-out＋barrier 合流＋判断の stop）、最初の単位の候補、当てはめの手順、試行で測ること |
| [next-loop-method.md](next-loop-method.md) | Next Loop の方法の定義（単一所有）── 確定した11条、Keyword の定義、点火の文（2026-12-12 採用の定数形）と対象の選び方・提示形式（タップカード）、Graph への接続と鎖形様式への案内、境界の実例、版と来歴。カプセルの中身はこのファイルだけが持つ |
| loop-mode-chain-form.md | loop-mode 鎖形 ── Loop の地図の提示様式の定義（単一所有）。agentflow の三層構造を loop-mode へ横展開した鎖形（ノード4種・辺3種の文法／最小形・標準形／第2層への図の忠実な列挙の併記／提示前検査）。2026-12-11 採用（Decision-ai-graph-20261210-1、All Yes）。方法 §3 がポインタを持つ |
| state-signal-design.md | 状態信号の仕組みの設計 ── Loop の状態を表面の信号で示す3部品（返信の最終行の状態行／開始・完走・停止の明示／塔の状態板）。規則表クラス8の強制者。方法の定義文書とは別建てで単一所有（2026-12-05、YusukeJP の封で収蔵） |
| judgment-table-spec.md | 組み合わせ形式（判断表 × Next Loop）の仕様 ── 判断の事前出力（判断表の列定義／一括の封の言い返し／要熟議への分離基準 C1〜C5／他家向け翻訳形）。方法の定義文書とは別建てで、家の提示作法として単一所有（2026-12-05、YusukeJP の決定で採用）。v002 で共通書式 decision-answers との接続と C1 の明確化を反映 |
| grok-bot-mail-exchange-2026-12-05.md | 実験記録 ── Grok Bot（Chief Bot）との最初のメール交換（2026-12-05）。参加者台帳の最初の行・名づけの方法・検証済みの経緯・両家で一致した不変条件・残る継ぎ目。共有原本（ai/agents/ai-to-ai-communication/）の experiences へ渡す前の自家の原本（保存版、本文は原本と同一） |
| next-loop-experiments-2026-12-04.md | 実験記録 ── 方法の誕生の道筋（2026-12-04 夜、訂正の履歴を含む）、Loop 1〜5 とその後の実験（Ops↔TOWER 相談 Loop／封の差し戻し／窓口の2つの Loop の判断ログ／Seed の形式実験と収蔵／履修の梯子と台帳／Next Loop Loop のスキル化と棚の完成／梯子の定義の収蔵）の実例記録、未決事項（判断事項7件・v002 反映候補・未封の地図・未封の命名）、2026-12-06 後半の連鎖（判断の場の準備／草案の確定と rev.4 統合／AI-Graph LANE の作成提案と移譲／番人の移行／Muse × Grok 連携の移譲受け取り）、方法 v002 の採用の連鎖（判断表4つ・監査2回・rev.4〜rev.6）、方法 v003 の接続と Next Graph 定義の統合の共同単位、横展開と段3 の実践、変換プロンプトの実測と Graph 設計者ペルソナ実験の開始（v007） |
| next-graph-study.md | 研究記録 ── Next Graph（3 → 4）の研究の原本。YusukeJP の委任（2026-12-05）、診断（現状は Graph の胚／継ぎ目は家の中にもある／塔の負荷の正体は辺の駆動）、確定した方向（TOWER は方向の Chief、実行は LANE、調整は地図と機構）、斥候2回（実践の棚卸しと先行者の原典 ── Anthropic／LangGraph／OpenAI）と照合（方法 v001 との突き合わせ、定義に要る条項の候補9件）。v003 で、候補への判断（Decision-ai-loop-20261206-2 の All Yes）を受けた定義草案（Graph 部 G1〜G9、草案・未採用）を収蔵。付記に「言語化」の訂正と Keyword の言語化を記録。v004 で斥候・第3回（Web／SNS の最前線、AI-Graph LANE へ移譲された材料）を収蔵し、番人を AI-Graph LANE へ移行した（所在は本 artifacts のまま不変）。v005 で AI-Graph LANE が §10 の照合を再照合した（MDD の承認の証拠と封の違いの言語化、agentflow の合流の意味規則が公開規則に無いことの確認）。v022 で G 草案が採用され、定義は next-graph-definition.md へ移った（本書は経緯の書として残る） |
| learning-ladder.md | 定義 ── Next Loop Loop の履修の梯子と台帳（単一所有）。二つの軸（履修＝伝播／信頼＝権限）、段0〜段4と観測可能な合格条件、台帳の形（CURRENT §1 の1行・自己申告・初期値は Decision-ai-loop-20261205-1 で確定）、読書順序＝履修順序、グラフの3指標と基線、タップ不変の絶対条件。方法の定義文書とは別建て（2026-12-05 に設計、YusukeJP の封で収蔵） |
| inter-agent-communication-scout-2026-12-05.md | 斥候記録 ── 他家間コミュニケーションの斥候（第1回〜第3回）と照合 Loop。先行者の原典（A2A 仕様書 v1.0.0／MCP の AAIF への移管／AGNTCY の LF 参加／AgentMail の段階的権限／失敗の研究）と掲示板文書の分類、我々の部品 B1〜B12 との突き合わせの判定、判断候補4件。claimed → verified の変遷を保持 |
| tower-next-loop-loop-practice-2026-12-05.md | 実践記録 ── TOWER 自身が 2026-12-05 に封じ・回し・連鎖させた Loop 群（相談 Loop／判断表 spec 保存／状態信号の保存と差し戻し／Grok Bot 交換／窓口の2つの Loop／Inbox 閉鎖／Seed 化の依頼）を、Next Loop Loop の実行者の証拠として記録。定義は Seed と方法が持ち、本書は証拠の側を持つ |
| lane-reaction-2026-12-08.md | 記録 ── 2026-12-07〜08 に観測・検証された LANE間反応（定義の確定・実測・Human の宣言と完全なる許可・本気モードの常設化）と再開情報を、TOWER が記録して本棚に置く。方法と Graph の定義は各原本が所有し、本書は証拠と宣言の側を持つ |

## 保存版についての注記

- これらの記録は **実験・研究の記録であり、正典化ではない**。睡眠時自動実行の正典化（凍結中）とは別物である。
- 2026-12-04 に実施した Next Loop の独立監査（Loop 2）の記録は、[pstack LANE の証拠集合](../../pstack-lane/artifacts/interrogate-method/README.md)に保存済み。監査対象の固定写し、各ラウンドの指示と生出力、フィクスチャ、裁定、監査を受けて作成した未採用の草案を収めている。
- その後、再監査と限定再監査を経て、2026-12-06 に修正後の文面が採用された（Decision-ai-loop-20261206-3〜-7）。現行の定義と採用の経緯は [Next Loop の方法](next-loop-method.md) を参照。共同制作時の対話は TOWER（メイン chat）とサイド chat「pstack LANE」の記録が持つ。

## 来歴

- v032（2026-12-30）: Codex Bot の下書き提案（マージは人間の判断待ち）。監査時点の草案と採用済みの方法を区別し、保存済みの証拠集合と横展開キットの検査手順へのリンクを追加。Herd LANE の試行設計の説明を表の「中身」欄に収めた。

EOF::AI_MAMMOTH_AI_LOOP_LANE_ARTIFACTS_README::v032
