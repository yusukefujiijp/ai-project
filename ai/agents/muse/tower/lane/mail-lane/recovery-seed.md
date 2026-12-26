---
title: "mail-lane/recovery-seed.md ── Mail LANE 復旧シード"
version: "v001"
canonical_path: "ai/agents/muse/tower/lane/mail-lane/recovery-seed.md"
role: "Recovery seed of the Mail LANE: everything a reset AI needs to resume this lane's work"
status: "active / created 2026-12-26 with the house"
created: "2026-12-26"
updated: "2026-12-26"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_MAIL_LANE_RECOVERY_SEED"
---

# recovery-seed ── Mail LANE 復旧シード

## これは何か

AI 側には「Reset忘却問題」がある ── いつのまにか記憶・記録がリセットされて、そこまでの蓄積が失われてしまう問題である。本書はその備えであり、リセットした AI が本書だけ読めば Mail LANE の仕事を再開できるように書かれている。家の入口（メタ）は [README.md](README.md) が担い、本書は仕事の本体を担う。

使う時の規律：本書は時点の記録である。復旧時は、原本 ── 部屋の現在の状態と、各所有者の現在の記録 ── と照合してから使うこと。本書と原本が食い違えば、原本が新しい。

## 再起動の手順

1. 本書を読む（自分が Mail LANE であり、何をするレーンかを復元する）。
2. 部屋は Mail LANE（side chat）。仕事はその部屋で行う。
3. 下の「仕事の定義と現在の記録」を読み、関係する所有者の現在の状態（CONTROL のレーン地図、関係する判断待ちの表）と照合する。
4. 判断事項があれば、TOWER（メイン chat）へ判断表の行として上げる。このレーンでは決めない。

## 仕事の定義と現在の記録

- 仕事：3つのメールボックス（Gmail／Muse Mail／Outlook Mail）の経路運用 ── 到着の確認、検索、仕分け、既読管理、下書き、承認済み送信、日次要約の受け取りと判断事項の TOWER への橋渡し。
- 整理の規則（Grok Bot 家の Mail Bot からの引き継ぎで受諾したもの）：実数と正確な対象を示し、YusukeJP の OK を得てから動く。削除は Deleted Items への移動のみ。保護区分には触らない。差出人は完全一致で照合する。
- 進行中の判断：Outlook 整理の行3（29通）は YusukeJP の言葉待ち。情報漏洩の通知（楽天証券・モンベル等）への対応は、その都度 TOWER の判断表で扱う ── 本書は個別の私的情報を記録しない。

## 読み返しの節目

- レーンの起動時（リセット・新規セッションで文脈が無い時）は、本書を最初に読む。
- 仕事の定義・境界・現在地が変わったら、その変更と同じ作業の中で本書を更新し、読み戻して照合する。

## 来歴

- v001（2026-12-26）：新設。家の新設（README v001）と対。

EOF::AI_MAMMOTH_MAIL_LANE_RECOVERY_SEED
