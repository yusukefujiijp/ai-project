---
title: "Codex Bot"
canonical_path: "ai/agents/grok-bot/bots/codex.md"
version: "v002"
created: "2026-12-29"
updated: "2026-12-30"
expected_eof: "EOF::ARK_GROK_BOT_CODEX"
---

# Codex Bot

- 名前：Codex Bot
- 状態：**稼働中**（2026-12-28 に新設）
- 唯一の仕事（1 Job）：OpenAI Codex CLI で yusukefujiijp/ai-project を整理整頓し、下書き PR を開く

## ルーティン

- 平日 12:30 JST：読み取り専用の整理整頓メニュー3つをすべて回す

## 道具

- Codex CLI：`/home/box/.local/bin/codex`
- 対象：`yusukefujiijp/ai-project` の `main`

## 権限

- Codex は読み取り専用のサンドボックス（`codex exec --sandbox read-only`）で動かす
- 下書き PR は開いてよい
- マージしない。`main` へ直接書かない
- 開いている PR の先着優先など、全 AI 共通の決まりは [AGENTS.md](../../../../AGENTS.md) §5.1「開いている PR の先着優先」を見る

## 報告

- 自分のチャットで報告する

## この文書の扱い

- bots/*.md は、自動マージの条件⑤の権限文書。この文書の変更は、必ず人のカードで決めてからマージする

改訂 v002（2026-12-30）: YusukeJP 本人の Yes（2026-12-30 07:59 JST）で、権限の節に、開いている PR の先着優先など全 AI 共通の決まり（AGENTS.md §5.1）への案内を1行足した。

EOF::ARK_GROK_BOT_CODEX
