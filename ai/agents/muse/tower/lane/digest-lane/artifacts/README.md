---
title: "digest-lane/artifacts/ ── Digest LANE の登録コピーの棚"
version: "v002"
canonical_path: "ai/agents/muse/tower/lane/digest-lane/artifacts/README.md"
role: "Shelf entrance for the Digest LANE's registered copies: ledger, command spec, deep-dive, charter draft and census cron body, held for restoration"
status: "active"
created: "2027-01-01"
updated: "2027-01-01"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_DIGEST_LANE_ARTIFACTS_README"
---

# digest-lane/artifacts/ ── Digest LANE の登録コピーの棚

[Digest LANE の家](../README.md) の棚。Digest LANE の記録の**登録コピー**を置く ── 作業原本は手元（Muse ローカル）にあり、この棚は復元専用である（鏡の規律：正本は手元、鏡は復元専用、同期は束の経路で）。

## 中身

| ファイル | 中身 |
|---|---|
| [ledger_v034.md](ledger_v034.md) | 台帳の登録コピー ── 家全体の残作業を (a) 消化中／(b) ゲート手前まで準備済み／(c) 武装した待ち に分類して保持する台帳の、登録時点の最新版 |
| [zansagyo-hyo-command-spec_v004.md](zansagyo-hyo-command-spec_v004.md) | コマンド「残作業表は？」の仕様 ── 残作業表の提示と、その Next Step としての Graph Mode 連続実行の計画の書き出し方 |
| [graph-ka-deep-dive_v002.md](graph-ka-deep-dive_v002.md) | Graph 化の深掘り ── 残作業表コマンドの Graph Mode 化の検討記録 |
| [digest-lane-charter-draft_v001.md](digest-lane-charter-draft_v001.md) | charter 叩き台 ── Digest LANE の使命・仕事・境界・物差しの設計案 |
| [digest-daily-census-cron.md](digest-daily-census-cron.md) | 日次 census cron 本文の登録コピー ── 毎晩の census の実行文 |

## 棚の作法

- ここに置くのは登録コピーである ── 原本の更新は手元で行い、登録コピーの同期は次の束に乗せる（鏡の鮮度は Digest の census が見張る）。
- 登録コピーは原本との照合（sha256）が性質であるため、repo の書式（front matter）を着せず原形のまま置く。
- 棚に新しいファイルを足す時は、この README の中身表も同じ束で更新する。

## 来歴

- 2027-01-01（v001）: PR #358 で新設（棚の中身表と作法）
- 2027-01-01（v002）: 台帳 v034／仕様 v004 への参照更新（実行は連続の訂正に伴う同期）

EOF::AI_MAMMOTH_DIGEST_LANE_ARTIFACTS_README
