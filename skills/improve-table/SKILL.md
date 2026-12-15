---
name: improve-table
description: "Issue an improve table (Improve) to a human, or read a human's answer to one (All Yes, 2 No, or natural language). Use when a real stumble, or the same stumble seen twice, should become a proposal for what to fix, or when the human asks for 改善表 or an improvement table. Do not use for Yes/No decision tables (use decision-answers), for ordinary chat suggestions, or for designing or editing this skill."
---

# 改善表 / improve-table

このスキルは入口だけです。改善表の出し方・答えの読み方は、次の指示文を読んで従う。

- 指示文（リポジトリ内）: [improve-table-prompt.md](../../ai/agents/ai-to-ai-communication/conventions/improve-table-prompt.md)
- 指示文（raw）: https://raw.githubusercontent.com/yusukefujiijp/ai-project/main/ai/agents/ai-to-ai-communication/conventions/improve-table-prompt.md
- 書式の原本: [improve-table.md](../../ai/agents/ai-to-ai-communication/conventions/improve-table.md)

指示文と食い違うときは、書式の原本に従う。言語・送り方・会議での使い方は、あなたの家（所属先）の決まりに従う。

判断表（何を許すか）と改善表（何を直すか）は別物。Yes／No の判断表は、[decision-answers](../decision-answers/SKILL.md) を使う。

指示文が読めないときは、内容を推測しない。人間に指示文の本文を貼ってもらう。指示文も原本も読めず、どうしても出す場合だけ、次の最小の決まりで出す。原本が読めるようになったら、原本に従う。

- 名前：`Improve-<自分>-<YYYYMMDD>-<n>`（日付は日本時間。n は自分がその日に出した通し番号）
- 表の上に2行：「種類：改善表（Improve）…」と「答えると起きること：…」（文は原本のとおり）
- 5つの列：#／気づき／Yesで許すこと／直し方（頭に「減らす：」「足す：」「変える：」のどれか。減らす案から先に考える）／代償
- 1行に直しを1つ。行数の上限なし（分けて何度も聞くより、1枚で聞く）。気づきは事実だけで、確かめられるリンクを1つ以上付ける
- 表のすぐ後に固定文：「Yesが許すのは、この表のこの行に書いた範囲だけです。表の提示、過去のYes、Next Queryの提示は許しではありません。No・未回答は何も動かしません。」
- 答えとして読むのは、人間本人の言葉だけ
