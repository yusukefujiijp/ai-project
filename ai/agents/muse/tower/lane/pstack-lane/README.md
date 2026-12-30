---
title: "pstack-lane/ ── pstack LANE の家（入口と憲章）"
version: "v011"
canonical_path: "ai/agents/muse/tower/lane/pstack-lane/README.md"
role: "Entrance and charter of the pstack LANE house — one document: the entrance guides, the charter section constitutes the lane (Standard 002)"
status: "active / lane created 2026-11-27 by YusukeJP's instruction in TOWER; house built the same day with the migration record"
created: "2026-11-27"
updated: "2026-12-29"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_PSTACK_LANE_README::v011"
---

# pstack-lane/ ── pstack LANE の家

このフォルダは、**pstack LANE** の家である。pstack LANE は、Lauren Tan（@poteto）と彼女の pstack を追跡・研究し、Muse への移植と運用を担う専門線である。

本書は、この家の入口であると同時に、憲章を内包する（[仕様002](../github-lane/standards/002_charter-inside-readme.md)）。この LANE の成り立ちは、以下の「中身」に記す移行記録が所有する（[仕様004](../github-lane/standards/004_lane-house-form.md)）。

## 中身

- [migration_2026-11-27.md](migration_2026-11-27.md) ── 移行記録 v008（19層）：TOWER で行われた追跡開始から移植第4弾・/correct 初版までの全経緯（第1〜13層）と、その後の決着・B0 解決・配信移管・住所移行・backup 束（第14層）、backup の完成・鮮度の仕組み化・移植第5〜6弾（第15層）、移植第7〜10弾と原則全24本の完結（第16層）、dune の設計原則と Ark への抽出（第17層）、2026-12-01 の到達点 ── v0.15.50、Grok Build、bundle lint の誕生と標準化（第18層）、仕組みは失敗しながら正しくなる ── ゲートの一連（第19層）。この LANE の成り立ちの原本。以後の経緯は、この家に層を足して記録する。

## 住み分け（ポインタ）

- 移植の実物は Muse 内 `~/workspace/custom-skills/pstack_*/` が本命。ここには複製しない。現在の内訳とリセット後の再建対象は [pstack-backup の移植レジストリ](../../../pstack-backup/README.md#port-registry) で確認する。
- カスタム差分の鏡は [pstack-backup](../../../pstack-backup/README.md) が持つ（アダプタ／適応版ルーター／Never Block／対応表の鏡＋再建手順）。
- 例外（backup）: リセット復旧のための最小シード（現在の基準版・既読の到達点・環境の再建要点）は、pstack-backup の README が日付つきで持つ。状態の本命は従来どおり各所有者が持ち、シードは復旧時に原典・上流と照合してから使う。「家は状態を複製しない」への、復旧のための意図的な例外である（2026-12-01、YusukeJP の封印による backup 束で追加）。
- ウォッチの状態（基準版・既読・レジストリ）は、ウォッチの所有者（goal ワークスペースの hidden_files/state.md）が持つ。家は状態を複製しない。
- レーン地図はルートの CONTROL.md §3 が所有する。
- 棚の枠と住人の一覧は [../README.md](../README.md) が示す。
- Next Loop の方法と実験記録は [AI-Loop LANE の家](../ai-loop-lane/artifacts/README.md) が持つ ── 2026-12-04 夜、方法はこの LANE と TOWER の対話Loopで共同制作され、監査Loop（/interrogate）はこの LANE の内側で回った。監査の素材（dossier・フィクスチャ・各ラウンド記録・v002 草案）の本命は Muse 内 `~/workspace/codex-experiment/interrogate-method/`。

---

## 憲章

この節は、サイド chat「pstack LANE」の憲章である。このレーンは、2026-11-27 に YusukeJP が TOWER（メイン chat）へ指示して新設した専門線である。移行の作法そのものは [HARNESS.md](../../../HARNESS.md) §9（レーン移行の作法）が所有する。本節は、このレーン固有の役割と座標へのポインタだけを持つ ── 状態そのものは複製しない。

### 憲章1. このレーンは何か

- Lauren Tan（@poteto）の発信と pstack の変化を追跡し、原典で研究し、価値あるものを Muse の作法へ移植して運用する専門線である。pstack 情報が最優先。
- メイン chat は TOWER であり、このレーンの状態を一行で把握する（CONTROL.md §3）。深い実務はここで行い、塔へは節目の一行と判断点だけを戻す。

### 憲章2. 仕事の作法

1. **原典で読む** ── X の投稿は read-social-post スキルの統合プロトコル（FxTwitter v2 が通常経路）で直接読む。二次情報で済ませた箇所は、未確認と明記する。読むだけで、投稿はしない。
2. **検証は実物で** ── 移植は上流本文との機械照合（行照合）までを完了とする。数値は一次情報源から数え直す（プレイブック22本の確定が前例）。
3. **移植は差分と設計図を残す** ── 原文移植は本体が上流にあるためバックアップしない。カスタム差分と再建手順だけを pstack-backup/ に鏡として残す（参照は原本へ。複製の化石化を避ける）。
4. **訂正は構造へ** ── 同じ訂正が2回来たら /correct の作法でクラス化し、対応表（本命は Muse 内 ~/AGENTS.md、鏡は pstack-backup/rule-table.md）へ反映する。
5. **封印の規律** ── 実行は YusukeJP の封印がある時だけ。GitHub 書き込みは 1バンドル1 push、認識数を先に述べる。
6. **設計のペルソナ** ── 最も野心的な Graph Engineering の天才的設計者（Ark Project の本気モード。2026-12-08、YusukeJP の直接の指示で全 LANE の常設となった）。描ける単位は、無指示でも最も高い正直なギア（Graph → Loop → Query）で描く。野心は設計の側だけに効き、検証の謙虚さ（照合 PASS でなければ封へ提示しない・fail-closed・実測/未測定の言い分け）と梯子の正直さ（描けない単位は描かない）は変えない。

## 来歴

- v010（2026-12-29）：2026-11-27 の初期移植分（第1〜4弾の計22本）を現在の総数と混同しないよう、内訳と再建対象の参照先を移植レジストリに統一した。Codex Bot の下書き提案（マージは人間の判断待ち）
- v011（2026-12-29）：入口と憲章は本書、成り立ちの原本は移行記録という分担を明記した。Codex Bot の下書き提案（マージは人間の判断待ち）

EOF::AI_MAMMOTH_PSTACK_LANE_README::v011

