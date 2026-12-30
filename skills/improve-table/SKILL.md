---
name: improve-table
description: "Issue an improvement table (改善表) when the human asks for one or the same stumble occurs twice, or interpret the human's reply (All Yes, 2 No, or natural language). Exclude decision tables, ordinary chat suggestions and edits to this skill."
---

# 改善表 / improve-table

改善表を出すときも、人間の答えを読むときも、共通の正本 [human-decisions.md](../../ai/agents/ai-to-ai-communication/conventions/human-decisions.md) を全文読む。

- [GitHub](https://github.com/yusukefujiijp/ai-project/blob/main/ai/agents/ai-to-ai-communication/conventions/human-decisions.md)
- [raw](https://raw.githubusercontent.com/yusukefujiijp/ai-project/main/ai/agents/ai-to-ai-communication/conventions/human-decisions.md)

§0 で使い分けを確認する。単発の Yes／No や2〜6択はタップカードだけにする。

提案ごとに承認を求める場合は、判断表（decision-answers）に切り替える。スキルを直接利用できない場合は、[判断表の SKILL.md](https://github.com/yusukefujiijp/ai-project/blob/main/skills/decision-answers/SKILL.md) を全文読んで適用する。

人間が改善表を求めたとき、または同じつまずきを2回見たときに、§4 の改善表で何を直すかを聞く。表の直後に §5 の固定文をそのまま置き、同じ返信に §2 のタップカードを添える。カード機能がない場合は §2 の番号付き選択肢を使う。

答えは §1 に従い、人間本人が Yes とした行の範囲だけを許可として読む。No・未回答・スキップでは動かさない。未回答を No にせず、最新の表に引き継ぐ。

言語・送り方・会議での使い方は所属先の決まりに従う。正本が読めない場合は推測せず、人間に正本の全文を貼ってもらう。
