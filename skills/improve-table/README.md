---
title: "改善表 / improve-table"
canonical_path: "skills/improve-table/README.md"
version: "v002"
created: "2026-12-15"
updated: "2026-12-29"
role: "Entry and launch Query for the portable improve-table skill"
expected_eof: "EOF::ARK_IMPROVE_TABLE_SKILL_README::v002"
---

# 改善表 / improve-table

実際のつまずきから「何を直すか」を人間に決めてもらう改善表を出すとき、またはその答えを読むときに使います。

[SKILL.md](SKILL.md) から、書式と答えの読み方の正本 [human-decisions.md](../../ai/agents/ai-to-ai-communication/conventions/human-decisions.md) へ進みます。表示と標準起動文は [agents/openai.yaml](agents/openai.yaml)、共通の配布方針は [Skills Hub](../README.md#4-source-and-distribution) が所有します。

## 起動Query

```text
$improve-table を使い、改善表を出すときも答えを読むときも、次の human-decisions.md を全文読み、表の使い分け、タップカード、未回答の扱いに従ってください。正本が読めなければ推測せず、全文を貼ってもらってください。
https://github.com/yusukefujiijp/ai-project/blob/main/ai/agents/ai-to-ai-communication/conventions/human-decisions.md
https://raw.githubusercontent.com/yusukefujiijp/ai-project/main/ai/agents/ai-to-ai-communication/conventions/human-decisions.md
スキルを直接利用できない場合は、次の SKILL.md を全文読んで適用してください。
https://github.com/yusukefujiijp/ai-project/blob/main/skills/improve-table/SKILL.md
```

## 形成・確認の記録

2026-12-15、Current Humanは改善表 Improve-chief-20261215-7 に All Yes と答え、判断表と同じ形で、共有Skillsへ薄い入口を置くことを承認した（#2）。ルール本文は複製せず、指示文と書式原本を読みに行く。共有保存と、個人登録・実利用は区別する。この記録の時点では、登録と実利用は未確認である。

改訂 v002（2026-12-29）: Codex Bot の下書き提案（マージは人間の判断待ち）。改善表の手順と起動文を共通の正本に統一し、旧書式の代替手順を外した。

EOF::ARK_IMPROVE_TABLE_SKILL_README::v002
