---
title: "会議ルーチン（毎日 3回）"
canonical_path: "ai/agents/grok-bot/routines/meeting.md"
version: "v001"
created: "2026-12-01"
updated: "2026-12-01"
expected_eof: "EOF::ARK_GROK_BOT_MEETING::v001"
---

# 会議の運び

毎日 0:00・12:00・18:00（日本時間、前後15分）に1回。Ark Loop の「会議」の段。

- いまは使用量が迫った週のため、リセットまで18:00の1回だけ（2026-12-01から。決まりは [charter.md](../charter.md) の「使用量のペース配分」）

## 始める

- Chief Bot が Egg Bot と Mail Bot へ、それぞれ1対1で送る
- 1行目の印は `👥【会議室: YYYY/MM/DD HH:MM】`（例：`👥【会議室: 2026/12/01 0:00】`）
- ユーザーへの報告も、同じ印から始める
- 旧グループチャット「Ark Project 会議室」へは投稿しない（読み取り専用の過去ログ）

## 橋渡し

- 相手Botの発言は要約せず、原文に近い引用で伝える（例：Egg Botより：『…』）
- ユーザーの私的な言葉は、他のBotに流さない
- 途中で追加の返事が来たら、次の回の報告にまとめてよい

## 報告と記録

- 報告の先頭（会議の印の次）に、使用量のコードブロックを置く（形は [charter.md](../charter.md) の「使用量のペース配分」）
- 「Grok側の動き」は [bridge](../bridge/README.md) の GitHub 差分だけから書く
- Chief Bot がユーザーに表で届ける（決めること、判断待ち、会議、実行・振り返り）
- 決めることは、未決を古い順に番号つきで載せ、ユーザーは Yes／No（All Yes も可）で答える
- 答えたらすぐ反映し、残りの未決を返す
- 判断待ちKANBANボードを書き換えるのは Chief Bot（止まったときだけ Egg Bot が予備）
- 新しいことがなければ「変化なし」の1行で終える
- 会議のあと（または決定の直後）に、公開してよい範囲で [state.md](../state.md) を更新する
- Mail Bot のメール作業の確認では、「開始日を一言」と「決めなかったらどうなるか」は省略する

EOF::ARK_GROK_BOT_MEETING::v001
