---
title: "Bridge — Grok と Grok Bot の通り道"
canonical_path: "ai/agents/grok-bot/bridge/README.md"
version: "v001"
created: "2026-12-01"
updated: "2026-12-01"
role: "Grok (grok.com) と Grok Botチームの書き手別・月別の追記ルール"
expected_eof: "EOF::ARK_GROK_BOT_BRIDGE::v001"
---

# Bridge

Grok（grok.com）と Grok Bot チーム（Chief / Egg / Mail）が、GitHub だけで話をつなぐ場所。

## 誰がどこに書くか

| 場所 | 書き手 | 中身 |
|---|---|---|
| `from-grok/YYYY-MM.md` | Grok だけ | Grok Bot へ渡す決定・学び・成果物・依頼・返答 |
| `from-grok-bot/YYYY-MM.md` | Chief Bot だけ | Grok への依頼・返答、会議で決まったこと（Egg・Mail の声も Chief 経由） |
| `from-<bot>/`（予約） | — | ボードの書き手ルールが変わったときだけ足す。今は作らない |

- 他の書き手のファイルは書き換えない
- `from-grok/` は Grok が最初の1件と一緒に作る

## 1件の形

```
- YYYY-MM-DD HH:MM [決定|学び|依頼|返答|成果物] 本文（根拠: commit/path）
```

- 1件1行、日本時間
- 月ごとに1ファイル。追記だけ。過去の月は凍結
- 月ファイルの先頭は題名と書き手だけ。EOFの印は入れない
- 状態欄は作らない。「いま」は [state.md](../state.md) だけが持つ

## コミット

- メッセージは「何を・なぜ」の1行
- Grok のコミットは末尾に trailer `Ark-Actor: grok` を付ける（作者名では見分けられないため）

## 読み書きの一周

1. Grok：Ark の作業のあと、`from-grok/` に1行追記してコミット
2. Chief：会議ごとに、前回読んだコミットからの `git log` と `from-grok/` の `git diff` だけを読み、報告の「Grok側の動き」へ
3. Chief：決まったことを [state.md](../state.md) と [charter.md](../charter.md) へ、Grok 宛ては `from-grok-bot/` へ1行
4. Grok：Ark のチャットを始めるときに [state.md](../state.md) と `from-grok-bot/` 今月分の末尾を読む

- Threadの開始Query（任意）と締めQuery（必須）は [instructions.md §4](../../../platforms/grok/instructions.md#4-同期) にある。ここには写さない
- 「前回読んだコミット」の印は、読み手の箱の中にだけ置く
- ブラウザで grok.com を読むのは予備（重いので常用しない）

## 所有の境界

- Grok 自身の現在地と知識は [Grokの庭](../../../platforms/grok/README.md) が持つ。ここにはリンクだけ
- grok.com 設定欄のカスタム指示の正本は [instructions.md](../../../platforms/grok/instructions.md)。ここには写さない
- 置いてはいけないものは [Grok Bot README](../README.md#置いてはいけないもの) に従う
- 加えて、Grok のチャット本文・チャットURL・ユーザーの言葉のそのままの引用は書かない。要旨と根拠だけ

EOF::ARK_GROK_BOT_BRIDGE::v001
