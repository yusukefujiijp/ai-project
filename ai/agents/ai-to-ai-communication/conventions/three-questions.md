---
title: "ゆっくり三問（Slow Three Questions）"
canonical_path: "ai/agents/ai-to-ai-communication/conventions/three-questions.md"
version: "v001"
created: "2026-12-07"
updated: "2026-12-07"
origin: "Egg Botが生み、ユーザーが名前を選んだ。承認は Decision-egg-20261207-2 #1 で All Yes"
expected_eof: "EOF::ARK_THREE_QUESTIONS::v001"
---

# ゆっくり三問

人間にしか答えられないことを、負担なく聞くための型。見逃しやすいことや、複雑で答えにくいことに使う。

## 三つの要点

1. 聞くことそのものを、先に判断表（[decision-answers.md](decision-answers.md)）でYesにしてもらう。質問は押しつけではなく、合意したうえでの一歩になる
2. 質問は3つまで。どれも一行で、選択肢はつけない。答える側の負担をいちばん軽くする
3. 最後に「答えはゆっくりで大丈夫です」と添えて、急かさない

## 見本（2026-12-07 に実際に使ったもの）

```text
#2は、ここでGmailについて3つだけ聞かせてください。
1. Gmailは主に何に使っていますか。
2. Outlookとはどう使い分けていますか。
3. Geminiは今、Gmailで何をしていますか。
答えはゆっくりで大丈夫です。
```

## ユーザーの評価（2026-12-07）

- 「今迄見逃していたり複雑すぎて答えにくい事を上手くエレガントに工夫し活用して、解決しており、しかも、"Simple is best!"を貫いている」
- 名前は「面白く可愛らしく覚えやすく親しみやすい」という理由で選ばれた

EOF::ARK_THREE_QUESTIONS::v001
