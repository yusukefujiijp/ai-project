---
title: "herd-lane/ ── Herd LANE の家（入口と憲章）"
version: "v003"
canonical_path: "ai/agents/muse/tower/lane/herd-lane/README.md"
role: "Entrance and charter of the Herd LANE house — one document: the entrance guides, the charter section constitutes the lane (Standard 002)"
status: "active / house created 2026-12-05 on YusukeJP's seal, completing the Standard 002 section 4 follow-up left pending since 2026-11-15; the charter migrated here from artifacts/herd-cards/README.md and DESIGN-LAW.md moved in from the house root, both on the same day"
created: "2026-12-05"
updated: "2026-12-30"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_HERD_LANE_README::v003"
---

# herd-lane/ ── Herd LANE の家

Herd LANE（専門部門「絶滅種×AI」）の入口と憲章。この家は入口であり、成果物の倉庫ではない（成果物は artifacts/ へ、状態は各所有者へ）。

## 中身

- [DESIGN-LAW.md](DESIGN-LAW.md) ── 群れの設計法則（正典）。このレーン自身の正典として、本家に収蔵する。2026-12-05、家の root（ai/agents/muse/）から移転した（内容は無変更）。LANE が存在しなかった 2026-10-27 の正典化以来、 root に置かれていたものである。
- 成果物の家 ── [../../../artifacts/herd-cards/README.md](../../../artifacts/herd-cards/README.md)。カード収蔵の入口であり、デッキ・判断Task・実験・検証記録はそちらが所有する。本書はそれらを複製しない。

## 憲章

この憲章は、2026-11-15 に仕様002（憲章は README に内包する）により独立ファイル LANE.md から artifacts/herd-cards/README の「レーン憲章」の節へ内包され、2026-12-05、本家の新設に伴い家へ移転した（仕様002 §4 の追随の完了）。移転時は初版の本文を保持し、自己言及と座標のポインタだけを本家の形に合わせた。

**このフォルダは、専門部門「絶滅種×AI」レーンの家である。この憲章は、レーンの identity・現在地・原本へのポインタを持ち、詳細な状態は各原本が所有する。**

レーンの部屋はサイドチャット「絶滅種×AI」（2026-11-05、メイン＝司令塔から移行）。このレーンは Ark Project の序論（Muse の肩慣らし／ウォーミングアップ）としてメインで育ち、構造に名前がついた日に自分の部屋を持った。作業は原則このレーンで行い、節目の要約だけが司令塔（[../../../CONTROL.md](../../../CONTROL.md)）へ戻る。

### 1. Identity ── 仮説

「もしも絶滅種の DNA を AI-Power で復活させたら？」── 荒唐無稽ではない、現実に根ざした仮説。古代 DNA の情報ギャップ、発生のギャップ、文化のギャップを、AI-Power が埋める ── "AI-New Era: From Probability to Certainty" はその機構そのもの。成果物は「復活の群れ」カード：絶滅種 × AI の 7 頭（No.0 AI-Mammoth／No.1 AI-Anomalocaris／No.2 AI-Megalodon／No.3 AI-Archaeopteryx／No.4 AI-Nihon Wolf／No.5 AI-Passenger Pigeon／No.6 AI-Nihon Kawauso）。各頭に、実在に根ざしたステータス、形質から翻訳されたバイオミミクリの特殊能力、詳細で正直な絶滅記録を持つ。概念の原本は [../../../CONCEPT.md](../../../CONCEPT.md)。

### 2. 現在地の座標

- デッキ最新：採用形は **v029** ── 正規名 [herd-cards.html](../../../artifacts/herd-cards/herd-cards.html) に収蔵（束A、PR #98、2026-12-26 マージ）。版の来歴と旧版の取り出し方は [VERSIONS.md](../../../artifacts/herd-cards/VERSIONS.md) が所有する。旧版の実ファイル（v022 を含む）は削除の束（Step 3）で repo から外れ、git 履歴から復元できる（復元照合済み）。
- 判断Task の原本は [judgment-tasks.md](../../../artifacts/herd-cards/judgment-tasks.md)。各 Task の「現状」には起票時の記述も残るため、後続の判定・決定・採用・完遂の記録まで照合する。判断、実装、実機での最終確認はそれぞれの記録で確かめる。
- 2026-12-06 の実機判定で、画布統一（Task 2・3）は「このまま」、更新した共有画像（Task 11）は「使用可」、LP 入口ありのデッキ（Task 14）は正式版と決まり、各 Task は閉じた。同日に閉じた Task 1・8・12 では、見え方や操作感の最終確認を実機の目に残した。
- カード単位の来歴と実験の記録は、成果物の家（[../../../artifacts/herd-cards/README.md](../../../artifacts/herd-cards/README.md)）が所有する。
- 描画検証の記録（2026-11-27、B0 解決後の一次検証）：[render-check-report_v001.md](../../../artifacts/herd-cards/render-check-report_v001.md) と render-check-metrics_v001.json を成果物の家に収蔵。共有画像の現行版は No.0・3・4・5 が v004、No.1・2・6 が v003 ── 実ファイル（PNG）はバイナリのため repo には入っておらず、ローカル（your_files/herd-cards/x-share/）に所在し、文面の監査記録は検証レポートが所有する。
- 2026-12-05： 本家を新設（棚の七番目の住人）。憲章は本書へ、設計法則（DESIGN-LAW.md）は本家の直下へ、それぞれ移転した。

### 3. 法則へのポインタ

- 設計法則の原本：[DESIGN-LAW.md](DESIGN-LAW.md)（本家に収蔵）── 物語が主／AI 増強の原理／デフォルメの釣合／AI-Blue／動きの標準と価値。
- 2026-12-06、司令塔側の記憶と本レーンの実践が保持していた3法則を正典に編入し、判断Task 10 は閉じた。[DESIGN-LAW.md](DESIGN-LAW.md) 第8章「覚醒の構造（未来の極）」、第9章「状態の文法」、第10章「重なりの文法（一つの画布）」を参照。

### 4. 作業の約束

- Fujii の実機の目が ground truth。ハーネス（jsdom 等）の合格は実機の証明ではない。スプライトの採否も Human の目が唯一の gate。
- **Feedback の定義（2026-11-27、YusukeJP と共有）**： Feedback とは、AI が作ったものを Human が実物・実機の目で見て返す一言の反応であり、その一言が「残す／直す／戻す」を決める。AI 自身の検証（描画・ゲート・照合）は自己点検であって Feedback ではない ── 現実がループに入る唯一の点が Feedback である。当時「Feedback 待ち」とした各判断Task のその後は、第2節の原本で確かめる。
- 版番号制度：delivered ファイルは `<slug>_vNNN` で新規発行し、上書きしない。対話型 HTML の総量は 2,097,152 bytes 以内（作成ゲート `gate.py` が構造的に強制 ── ローカル作業領域側に所在）。
- バイナリの置き場所（2026-11-27、YusukeJP が「甲」で確定）： PNG 等の画像の実ファイルは repo に入れない ── repo はテキストの記録を所有し、実ファイルはローカル（your_files/herd-cards/）に所在する。共有画像は原本デッキと生成手順から再生成できることが、この分担の根拠（connector の snapshot 経路が UTF-8 テキスト専用であることとも一致する）。
- X 投稿は人間側。AI は下書きと素材の準備まで。
- 歩調は関節の遊び：ゆっくりじっくり、一歩一歩確実に、一切妥協せず、心底楽しみながら。

## 来歴

- v003（2026-12-30）: Codex Bot の下書き提案（マージは人間の判断待ち）。第2・4節の判断状態の参照先を判断Task 原本に統一し、実機判定とその後の確認事項を区別した。第3節に正典化された3法則の収蔵先を明記した。
- v002（2026-12-26）: デッキ最新の行を現行へ是正 ── v022 実ファイルへのリンク（Step 3 で削除される対象）を、正規名 herd-cards.html と版の所有者 VERSIONS.md へのポインタに付け替えた。削除の束（Step 3）の同梱変更。
- v001（2026-12-05）: 家の新設。憲章は artifacts/herd-cards/README の「レーン憲章」の節から本書へ移転し（本文は 2026-11-07 の v001 のまま、自己言及と座標のみ本家の形へ）、設計法則 DESIGN-LAW.md（v003）を家の root から本家の直下へ移転した（内容無変更）。棚（tower/lane/README v009）では七番目の住人として登録された。

EOF::AI_MAMMOTH_HERD_LANE_README::v003
