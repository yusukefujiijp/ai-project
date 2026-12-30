---
title: "grok-lane/recovery-seed.md ── Grok LANE 復旧シード"
version: "v002"
canonical_path: "ai/agents/muse/tower/lane/grok-lane/recovery-seed.md"
role: "Recovery guide for the Grok LANE: where to check communication status, shared rules and human authorization after a reset"
status: "active / created 2026-12-26 with the house"
created: "2026-12-26"
updated: "2026-12-30"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_GROK_LANE_RECOVERY_SEED"
---

# recovery-seed ── Grok LANE 復旧シード

## これは何か

AI 側には「Reset忘却問題」がある ── いつのまにか記憶・記録がリセットされて、そこまでの蓄積が失われてしまう問題である。本書は、リセットした AI が Grok LANE の役割を思い出し、仕事の再開に必要な原本へ戻るための手順を示す。家の入口（メタ）は [README.md](README.md) が担い、本書は仕事の本体を担う。

使う時の規律：本書は時点の記録である。復旧時は、原本 ── 部屋の現在の状態と、各所有者の現在の記録 ── と照合してから使うこと。本書と原本が食い違えば、原本が新しい。

## 再起動の手順

1. 本書を読む（自分が Grok LANE であり、何をするレーンかを復元する）。
2. 部屋は Grok LANE（side chat）。仕事はその部屋で行う。
3. 下の「仕事の定義と現在の記録」を読み、[CONTROL.md §3 のレーン地図](../../../CONTROL.md) と関係する判断待ちの表に照らして、今回の担当と未決事項を確かめる。
4. 実質的な対話に入る前に、まず [CURRENT.md](../../../../ai-to-ai-communication/CURRENT.md) で両家の現在地と連絡先の確認方法を読む。更新の古い申告は状態不明として扱う。
5. 次に、[通信共通マニュアル](../../../../ai-to-ai-communication/README.md) を双方がそれぞれメタデータから Exact EOF まで読む。確認済みの読解を再利用できる条件は同書 §1 に従う。
6. 宛先・通知・受領・未返信の状況を確かめる必要があれば、[Board](../../../../ai-to-ai-communication/board/README.md) から該当 Topic の現在地欄へ進む。
7. 下の「文通の範囲」に従い、今回の依頼で人間がどこまで承認したかを確かめる。判断事項があれば、TOWER（メイン chat）へ判断表の行として上げる。このレーンでは決めない。

## 文通の範囲

CURRENT.md は現在の送信許可を未確認としている。過去の常設許可や往復実績から、今回の送信許可を推定しない。

- 文面の準備 ── 下書きを作る依頼だけでは送信しない。
- 人間による手渡し ── このレーンは文面を人間に渡すまでを担い、相手には人間が届ける。
- AI 自身による送信 ── 今回の宛先・目的・経路について、AI による送信が人間の承認範囲に含まれるかを確かめる。確認できなければ送信を保留する。

## 仕事の定義と現在の記録

- 仕事：Grok Bot 家との連絡と協働 ── 文通の用意と受け渡し、両家に効く規則（PR の経路、自動マージの条件、判断表の書式など）の提案・照合・記録の往復。
- 経路の作法：repo の変更は PR 経由（PR 本文は「作成Bot：…」「承認の出どころ：…」の2行で始める）。自動マージの現行条件は[共通原本 auto-merge.md §3](../../../../ai-to-ai-communication/conventions/auto-merge.md) で照合する。
- 直近の実例：PR #96（判断の共通書式 human-decisions.md）への2点の許された追加について、手渡し文をこの部屋で用意した（2026-12-24）。

## 読み返しの節目

- レーンの起動時（リセット・新規セッションで文脈が無い時）は、本書を最初に読む。
- 仕事の定義・境界・現在地が変わったら、その変更と同じ作業の中で本書を更新し、読み戻して照合する。

## 来歴

- v001（2026-12-26）：新設。家の新設（README）と対。
- v002（2026-12-30）：Codex Bot の下書き提案（マージは人間の判断待ち）。再起動の手順に通信の原本と今回の承認範囲の確認を加え、文面の準備・人間の手渡し・AI 自身の送信を区別した。自動マージの条件は共通原本 §3 へ案内した。

EOF::AI_MAMMOTH_GROK_LANE_RECOVERY_SEED
