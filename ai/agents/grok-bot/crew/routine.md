---
title: "Crew Bot の控え — 照合前の片付け巡回"
canonical_path: "ai/agents/grok-bot/crew/routine.md"
version: "v002"
created: "2026-12-30"
updated: "2026-12-30"
expected_eof: "EOF::ARK_GROK_BOT_CREW_ROUTINE"
---

# 定期ルーティン「Crew 照合前の片付け巡回」

- 名前：Crew 照合前の片付け巡回
- 時刻：毎日 11:50 と 17:50（Asia/Tokyo）。Chief Bot の 12:00 と 18:00 の照合の前
- schedule：`50 11,17 * * *`
- 登録：2026-12-30、Crew Bot の初回セットアップ

## 本文

```
最初に台帳 `/workspace/crew-logs/ledger.json` だけを読む。`open_orders`・`running_workers`・`failures_unreported` がすべて空なら、他は何も調べず、誰にも送らず無音で終える。中身があるときだけ、① 時間切れ（目安30分、または指示の期限）を過ぎた働き手を止めて `CREW-FAIL｜カードID｜時間切れ｜次の一手の候補` を記録する。② たまった指示は、Chief Bot のチャット記録でカードIDと時刻を確かめ、本人がそのカードに自分で答えていることを確認してから順に起動する。確かめられない指示は差し戻す。Grok 側の週次使用量が 95% 以上なら、新しい起動はせず `CREW-FAIL｜カードID｜使用量` で返す。③ 未報告の完了・失敗を Chief Bot へ1行ずつまとめて返し、台帳を更新する。マージ、レビュー待ちへの変更、main への push、外部への送信はしない。
```

## 報告のタイミングとの関係

- 2026-12-30 から、完了・失敗の報告は終わったらすぐ Chief Bot へ渡す（[rules.md](rules.md)「報告はすぐ渡す」）
- この巡回の③は、すぐ渡せなかった報告が残っていたときの拾い直しとして働く

改訂 v002（2026-12-30）: Grok 側の使用量ブレーキを 90% から 95% にした（Decision-kaizen-20261230-2、カード t85s342）。

EOF::ARK_GROK_BOT_CREW_ROUTINE
