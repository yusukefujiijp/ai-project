---
name: decision-answers
description: "Issue a Yes/No decision table (判断表) for row-by-row approval of proposals, or interpret the human's reply (All Yes, 2 No, or natural language). Exclude standalone votes, improvement tables, ordinary chat agreement and edits to this skill."
---

# 判断表 / decision-answers

判断表を出すときも、人間の答えを読むときも、共通の正本 [human-decisions.md](../../ai/agents/ai-to-ai-communication/conventions/human-decisions.md) を全文読む。

- [GitHub](https://github.com/yusukefujiijp/ai-project/blob/main/ai/agents/ai-to-ai-communication/conventions/human-decisions.md)
- [raw](https://raw.githubusercontent.com/yusukefujiijp/ai-project/main/ai/agents/ai-to-ai-communication/conventions/human-decisions.md)

§0 で使い分けを確認する。単発の Yes／No や2〜6択はタップカードだけにする。

実際のつまずきから何を直すか決める場合は、改善表（improve-table）に切り替える。スキルを直接利用できない場合は、[改善表の SKILL.md](https://github.com/yusukefujiijp/ai-project/blob/main/skills/improve-table/SKILL.md) を全文読んで適用する。

提案ごとに承認を求めるときは §3 の判断表を使う。表の直後に §5 の固定文をそのまま置き、同じ返信に §2 のタップカードを添える。カード機能がない場合は §2 の番号付き選択肢を使う。

答えは §1 に従い、人間本人が Yes とした行の範囲だけを許可として読む。No・未回答・スキップでは動かさない。未回答を No にせず、最新の表に引き継ぐ。

言語・送り方・会議での使い方は所属先の決まりに従う。正本が読めない場合は推測せず、人間に正本の全文を貼ってもらう。
