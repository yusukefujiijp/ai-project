---
title: "Grok Bot — 判断表の家の層"
canonical_path: "ai/agents/grok-bot/decision-table.md"
version: "v002"
created: "2026-12-05"
updated: "2026-12-14"
change_record: "../../../control-center/changes/STR-028-decision-answers-convention.md"
role: "Grok Bot house layer for the shared decision-answers convention"
expected_eof: "EOF::ARK_GROK_BOT_DECISION_TABLE::v002"
---

# 判断表（Grok Bot）

一般報告の列は内容に合わせてよい。本人に Yes／No で決めてもらう部分は、報告の中でも [判断表の共通原本](../ai-to-ai-communication/conventions/decision-answers.md) に従う。ID、必須の「決めること」「Yesで許すこと」、保護範囲、行の分け方と向き、表直後の定型文、返答の読み方までを確認する。

書式の原本が読めず、[共通の指示文](../ai-to-ai-communication/conventions/decision-answers-prompt.md)を確認できる場合は、その指示文に従う。両方を確認できなければ、旧版の控えで補わず本人に指示文を貼ってもらう。書式の取得や更新だけで実行権限は変わらない。

Grok Bot の家では、次だけを足す。

- 表と本文は日本語にする。
- チャットには、普通のテキスト表で出す。
- 出し手の名前は、bot ごとの短い名前にする（chief など）。
- [会議](routines/meeting.md) で未決を古い順に載せるときも、この書式を使う。

EOF::ARK_GROK_BOT_DECISION_TABLE::v002
