---
title: "判断表 / decision-answers"
canonical_path: "skills/decision-answers/README.md"
version: "v001"
created: "2026-12-05"
updated: "2026-12-05"
change_record: "../../control-center/changes/STR-031-decision-answers-skill.md"
role: "Entry and launch Query for the portable decision-answers skill"
expected_eof: "EOF::ARK_DECISION_ANSWERS_SKILL_README::v001"
---

# 判断表 / decision-answers

人間に Yes／No の判断表を出すとき、またはその答えを読むときの、薄い入口です。手順の本文はこのスキルに複製せず、共有の指示文へ進みます。

このREADMEは使い方・起動Query・形成記録の入口です。実行時の判断は[SKILL.md](SKILL.md)を入口に、[指示文](../../ai/agents/ai-to-ai-communication/conventions/decision-answers-prompt.md)へ進みます。表示と標準起動文は[agents/openai.yaml](agents/openai.yaml)、共通の配布方針は[Skills Hub](../README.md#4-source-and-distribution)が所有します。書式の原本は[decision-answers.md](../../ai/agents/ai-to-ai-communication/conventions/decision-answers.md)です。

## 起動Query

```text
$decision-answers を使い、判断表を出す・読む場面では、次の指示文を読んで従ってください。直接利用できない場合は、指示文を全文読んで適用してください。読めなければ、内容を推測せず、指示文の本文を貼ってもらってください。
https://github.com/yusukefujiijp/ai-project/blob/main/ai/agents/ai-to-ai-communication/conventions/decision-answers-prompt.md
https://raw.githubusercontent.com/yusukefujiijp/ai-project/main/ai/agents/ai-to-ai-communication/conventions/decision-answers-prompt.md
```

## 形成・確認の記録

2026-12-05、Current Humanは判断表 Decision-chief-20261205-18 の #1 を Yes とし、共有Skillsへ薄い入口を置くことを承認した。ルール本文は複製せず、指示文と書式原本を読みに行く。共有保存と、個人登録・実利用は区別する。この記録の時点では、登録と実利用は未確認である。

EOF::ARK_DECISION_ANSWERS_SKILL_README::v001
