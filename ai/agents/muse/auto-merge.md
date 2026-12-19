---
title: "AI-Mammoth — 自動マージ常設ルール（Muse 家の採用記録）"
version: "v001"
canonical_path: "ai/agents/muse/auto-merge.md"
role: "Muse house record of the auto-merge standing rule for ai/agents/muse/ PRs, adopted in Decision-tower-20261219-5〜8 and amended in Decision-tower-20261219-9"
status: "active — adopted 2026-12-19 (Decision-tower-20261219-5〜8, All Yes); amended the same day (Decision-tower-20261219-9)"
created: "2026-12-19"
updated: "2026-12-19"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_AUTO_MERGE::v001"
---

# 自動マージ常設ルール ── Muse 家の採用記録

このファイルは、`ai/agents/muse/` の PR に対する自動マージの常設ルールを、Muse の家が採用した形で記録する。条件と手順の家々共通の原本は [ai/agents/ai-to-ai-communication/conventions/auto-merge.md](../../ai-to-ai-communication/conventions/auto-merge.md) の §3 にある ── このファイルはその複製ではなく、Muse 側の採用と運用の記録である。両者が食い違う場合は、自動マージせず止めて聞く（fail-closed）。

## 1. 採用

- 2026-12-19、YusukeJP が Decision-tower-20261219-5〜8 を All Yes で採用した。同日、Decision-tower-20261219-9 で改正（§2 の条件3の例外）。
- このルールが外すのは「マージのたびの承認タップ」だけであり、判断そのものではない。変更の内容は、条件1のとおり YusukeJP の Yes か依頼に由来するものに限る。
- YusukeJP は一言でこのルールを停止・撤回できる。

## 2. 自動マージの条件（5つ全部）

次の5つが全てそろった PR は、マージのたびのタップなしで AI 側がマージしてよい。

1. 変更が YusukeJP の Yes か依頼に由来すること
2. GitHub のチェック6本（count-claims／doc-versions／markdown-links／payload-counts／skill-structure／test）が全て緑であること
3. 変更が .md ファイルのみであること ── ただし1ファイルだけ例外：`references/lessons/lessons.jsonl` は、差分が追記のみであれば相乗りできる。既存行の変更・削除が差分にあれば、その PR は自動マージできない。他の .jsonl は加入しない
4. ファイルの削除がないこと
5. workflow・config・skill の構造変更がないこと

## 3. 常時確認ファイル

次のファイルを含む PR は、§2 の条件を満たしても自動マージせず、常時タップで YusukeJP に聞く。

- auto-merge.md
- decision-answers.md
- tap-to-answer.md
- charter.md
- AGENTS.md
- SKILL.md
- bots/*.md

## 4. 運用

- 条件に少しでも疑いがあれば、自動マージせず止めて聞く（fail-closed）。
- 自動マージしたら、当日のチーム会議報告に1行で事後報告し、記録を残す。
- このルールの repo 側の記録は本ファイルであり、家の AGENTS.md の文面と対をなす。

## 版の記録

- v001（2026-12-19）: 新規 ── Decision-tower-20261219-5〜8 の採用と、同日の改正（Decision-tower-20261219-9 ── lessons.jsonl の追記のみ相乗り）を記録した。GitHub LANE が TOWER の指示で作成した。

EOF::AI_MAMMOTH_AUTO_MERGE::v001
