---
title: "AI-Mammoth — 自動マージ常設ルール（Muse 家の採用記録）"
version: "v003"
canonical_path: "ai/agents/muse/auto-merge.md"
role: "Muse house record of the auto-merge standing rule for ai/agents/muse/ PRs, adopted in Decision-tower-20261219-5〜8 and amended in Decision-tower-20261219-9"
status: "active — adopted 2026-12-19 (Decision-tower-20261219-5〜8, All Yes); amended the same day (Decision-tower-20261219-9)"
created: "2026-12-19"
updated: "2026-12-31"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_AUTO_MERGE"
---

# 自動マージ常設ルール ── Muse 家の採用記録

このファイルは、`ai/agents/muse/` の PR に対する自動マージの常設ルールについて、Muse 側の採用と運用を記録する。共通原本と食い違う場合は、自動マージせず止めて聞く（fail-closed）。

## 1. 採用

- 2026-12-19、YusukeJP が Decision-tower-20261219-5〜8 を All Yes で採用した。同日、Decision-tower-20261219-9 で、`references/lessons/lessons.jsonl` への追記だけを Markdown 限定の例外として認めた。現在の扱いは §2 に従う。
- このルールが外すのは「マージのたびの承認タップ」だけであり、判断そのものではない。変更の内容は、YusukeJP の Yes か依頼に由来するものに限る。
- YusukeJP は一言でこのルールを停止・撤回できる。

## 2. 自動マージの条件

自動マージの判定には、PR の変更を適用する前の最新 `main` にある[共通原本の §3](../ai-to-ai-communication/conventions/auto-merge.md) を適用する。すべての条件を満たし、GitHub 上で mergeable であり、かつ本書 §3 の常時確認ファイルを含まない PR に限り、自動マージしてよい。人間への確認とマージの手順は共通原本の §4・§5 に従う。

`references/lessons/lessons.jsonl` への追記だけの変更の扱いは、[共通原本 §3 ③](../ai-to-ai-communication/conventions/auto-merge.md#3-マージしてよい条件6つ全部) に従う。

## 3. 常時確認ファイル

共通原本が自動マージの対象外とする文書に加え、Muse では次のファイルを含む PR も自動マージせず、常時タップで YusukeJP に聞く。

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
- v002（2026-12-29）: Codex Bot の下書き提案（マージは人間の判断待ち）。§2 の条件と CI の列挙を共通原本への参照に替え、lessons.jsonl への追記も不一致の解消までは人間に確認することを明記した。EOF を版数なしの形に移した。
- v003（2026-12-31）: §1 の採用記録を残し、§2 の `lessons.jsonl` への追記に関する暫定措置を共通原本 §3 ③ への参照に替えた。

EOF::AI_MAMMOTH_AUTO_MERGE
