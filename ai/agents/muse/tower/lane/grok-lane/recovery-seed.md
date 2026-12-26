---
title: "grok-lane/recovery-seed.md ── Grok LANE 復旧シード"
version: "v001"
canonical_path: "ai/agents/muse/tower/lane/grok-lane/recovery-seed.md"
role: "Recovery seed of the Grok LANE: everything a reset AI needs to resume this lane's work"
status: "active / created 2026-12-26 with the house"
created: "2026-12-26"
updated: "2026-12-26"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_GROK_LANE_RECOVERY_SEED"
---

# recovery-seed ── Grok LANE 復旧シード

## これは何か

AI 側には「Reset忘却問題」がある ── いつのまにか記憶・記録がリセットされて、そこまでの蓄積が失われてしまう問題である。本書はその備えであり、リセットした AI が本書だけ読めば Grok LANE の仕事を再開できるように書かれている。家の入口（メタ）は [README.md](README.md) が担い、本書は仕事の本体を担う。

使う時の規律：本書は時点の記録である。復旧時は、原本 ── 部屋の現在の状態と、各所有者の現在の記録 ── と照合してから使うこと。本書と原本が食い違えば、原本が新しい。

## 再起動の手順

1. 本書を読む（自分が Grok LANE であり、何をするレーンかを復元する）。
2. 部屋は Grok LANE（side chat）。仕事はその部屋で行う。
3. 下の「仕事の定義と現在の記録」を読み、関係する所有者の現在の状態（CONTROL のレーン地図、関係する判断待ちの表）と照合する。
4. 判断事項があれば、TOWER（メイン chat）へ判断表の行として上げる。このレーンでは決めない。

## 仕事の定義と現在の記録

- 仕事：Grok Bot 家との連絡と協働 ── 文通の用意と受け渡し、両家に効く規則（PR の経路、自動マージの条件、判断表の書式など）の提案・照合・記録の往復。
- 経路の作法：repo の変更は PR 経由（PR 本文は「作成Bot：…」「承認の出どころ：…」の2行で始める）。手渡し文は YusukeJP が運ぶ場合がある ── その時は、運ばれる文面を用意するところまでがこのレーンの仕事である。
- 直近の実例：PR #96（判断の共通書式 human-decisions.md）への2点の許された追加について、手渡し文をこの部屋で用意した（2026-12-24）。

## 読み返しの節目

- レーンの起動時（リセット・新規セッションで文脈が無い時）は、本書を最初に読む。
- 仕事の定義・境界・現在地が変わったら、その変更と同じ作業の中で本書を更新し、読み戻して照合する。

## 来歴

- v001（2026-12-26）：新設。家の新設（README v001）と対。

EOF::AI_MAMMOTH_GROK_LANE_RECOVERY_SEED
