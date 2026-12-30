---
title: "short-video-lane/artifacts/safe-area-standard.md ── 安全余白標準 v003（プラットフォーム積集合版）"
version: "v003"
canonical_path: "ai/agents/muse/tower/lane/short-video-lane/artifacts/safe-area-standard.md"
role: "Safe-area standard for vertical short video: the intersection of platform safe areas, so one master passes on every delivery surface"
status: "active / enacted 2026-12-26 by Decision-shortvideo-20261226-17 (YusukeJP, All Yes); supersedes v002"
created: "2026-12-26"
updated: "2026-12-30"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_SHORT_VIDEO_SAFE_AREA_STANDARD"
---

# 安全余白標準 v003 ── プラットフォーム積集合版

制定: 2026-12-26、Decision-shortvideo-20261226-17（All Yes）。v002（X 専用）を置き換える。
方針: 標準は各プラットフォームの安全余白の **積集合** ── 1本のマスターが全プラットフォームで合格する。

## 標準値（1080×1920、source 座標）

| 項目 | 値 | 拘束した側 |
|---|---|---|
| 左右余白 | **131**（内容 x 131–949） | 黄金矩形の解（下記） |
| 上余白 | **176**（要素は y ≥176） | X（隅ボタン） |
| 要素の下端 | **y ≤1500** | YouTube（ハンドル行 1517） |
| 内容矩形 | **818 × 1324**（比 φ、誤差 0.1% 以内） | T3 |
| 構図の焦点 | 被写体の目の線 = **y733**（上部黄金分割線） | 両対応 |
| テロップ | 55px、下端 ≤1500、文字の右端 ≤940（右レール回避） | YouTube |
| 文字サイズ | フィボナッチ階梯 **34 / 55 / 89** | ── |

## 導出（T3）

- 上 176 と下端 1500 が両プラットフォームの実測で固定 → 高さ 1324
- 黄金矩形: 幅 = 1324 / φ = 818.2 → 左右余白 = (1080 − 818) / 2 = 131

## 実測の根拠

### X（2026-12-26、校正フィルム＋実機スクリーンショット2枚）
表示変換 = screen 1.364 × source + (−76, 0)。左右の見切れ 56px/側（可視幅 89.6%）。
隅ボタン y132–242（左右隅）、著者ブロック y≈1598 から、投稿文 ≈1730、アクション帯 ≈1818。

### YouTube Shorts（2026-12-26、校正フィルム＋実機スクリーンショット4枚）
表示変換 = screen 1.278 × source + (−30, +61)（中心十字と赤枠下辺 bottom=1543 の2点から換算）。
左右の見切れ 23px/側（可視幅 95.7%）。
左下ブロック: ハンドル行 y≈1517–1595、タイトル行 y≈1625–1675。
右レール: x ≳940、y 1130–1800（半透明 ── 文字・顔は入れない、輪郭の通過は可）。
上隅アイコン: y 120–190（x ≤190 と x ≥830）── 中央寄せの要素は y176 で無事。
視聴者側の下部ナビは映像の下端より下にあり、重ならない。

## 検証方法

1. 模擬フレーム: 両プラットフォームの占有域（半透明赤）＋標準矩形（緑）＋y733（青）を重ね、全シーンで要素が無事か目視
2. 実機: 投稿後に実機スクリーンショットで再確認（ファイルの検証と配信面の検証は別物 ── lessons 67b504f7）

## 版の履歴

- v001: 実測のみ（Fibonacci 89/144/1543）── 測定の下限記録
- v002: 理論 T2（左右100／上176／下端1598、879×1422）── X 専用。v022 に適用、X 実機合格
- v003: 積集合 T3（本版）── X ∩ YouTube。v023 に適用

EOF::AI_MAMMOTH_SHORT_VIDEO_SAFE_AREA_STANDARD
