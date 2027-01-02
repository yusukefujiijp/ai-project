---
title: "使用量の基準"
canonical_path: "ai/agents/grok-bot/thresholds.md"
version: "v001"
created: "2027-01-02"
updated: "2027-01-02"
expected_eof: "EOF::ARK_GROK_BOT_THRESHOLDS"
---

# 使用量の基準

- この表は、使用量の基準を目的ごとに分けたまま1か所にまとめた正本。
- 持ち主は [Usage Bot](bots/usage.md)。数字を変えるのは本人（ユーザー）の決定（[charter.md:154](charter.md#L154)「境目の数字を変えるのは、ユーザーの決定」）。
- 決めたカードが分からない行は「不明」と書く。
- box のファイルと Page は repo の外にあるもの。
- 2026-12-30 のカード t85s342 は、指定された Grok 側のブレーキだけを 90% から 95% に変えた決定。Codex 側の 90% は変えていない。Grok 使用量 Page と box の `/workspace/codex-bot/README.md` には、Grok 側 90% の古い記述が残っている。

| 場所 | 数字 | 目的（知らせる／軽くする／止める） | 対象（Grok 週／Codex 週／クレジット） | 決めたカード |
|---|---|---|---|---|
| [ai/agents/grok-bot/bots/usage.md:37](bots/usage.md#L37)、box のファイル（repo 外）`/workspace/grok-dash/nightly.py:424` | 90% 以上 | 知らせる：Chief Bot へ通知 | Grok 週 | t718s3802（Usage Bot の新設を承認。#374） |
| [ai/agents/grok-bot/bots/usage.md:37](bots/usage.md#L37)、box のファイル（repo 外）`/workspace/grok-dash/nightly.py:426` | ペース線より +10 ポイント以上 | 知らせる：Chief Bot へ通知 | Grok 週 | t718s3802（Usage Bot の新設を承認。#374） |
| [ai/agents/grok-bot/bots/usage.md:37](bots/usage.md#L37)、box のファイル（repo 外）`/workspace/grok-dash/nightly.py:446` | 残り 20% 未満（使用 80% 超） | 知らせる：Chief Bot へ通知 | Codex 週 | t718s3802（Usage Bot の新設を承認。#374） |
| [ai/agents/grok-bot/bots/usage.md:37](bots/usage.md#L37)、box のファイル（repo 外）`/workspace/grok-dash/nightly.py:457-458` | 前回より減少、または 0 未満 | 知らせる：Chief Bot へ通知 | クレジット | t718s3802（Usage Bot の新設を承認。#374） |
| [ai/agents/grok-bot/bots/usage.md:37](bots/usage.md#L37)、box のファイル（repo 外）`/workspace/grok-dash/nightly.py:395-410` | 更新や確認の失敗 | 知らせる：Chief Bot へ通知 | Grok 週／Codex 週／クレジット | t718s3802（Usage Bot の新設を承認。#374） |
| [ai/agents/grok-bot/bots/usage.md:42](bots/usage.md#L42) | 1回の更新で約 0.5% 以下 | 軽くする：試行中の更新処理の使用量の目安 | Grok 週 | t718s3802（Usage Bot の新設を承認。#374） |
| [ai/agents/grok-bot/charter.md:148-149](charter.md#L148) | 80% 以上 95% 未満（80% 未満は通常。憲章の表では 80〜94%） | 軽くする：軽量モード。会議のやり取りやブリッジ、ボード更新を減らす | Grok 週 | 不明（2026-12-05 に3モードを採用。記録は ai/agents/grok-bot/bridge/from-grok-bot/2026-12.md:13） |
| [ai/agents/grok-bot/charter.md:150](charter.md#L150) | 95% 以上 | 止める／軽くする：最小モード。会議送信、ブリッジ、ボード更新を止める | Grok 週 | 不明（2026-12-05 に3モードを採用。記録は ai/agents/grok-bot/bridge/from-grok-bot/2026-12.md:13） |
| [ai/agents/grok-bot/routines/meeting.md:54](routines/meeting.md#L54) | 80% 以上 | 止める：本人の指示がない緊急会議を開かない | Grok 週（文脈から） | 不明（決定は Decision-samwise-20261219-1 #2、本人の All Yes） |
| [ai/agents/grok-bot/bots/harvest.md:20](bots/harvest.md#L20) | 70% 未満 | Harvest の投入量：中〜重メニュー 1〜2本（制限ではなく通常の投入） | Grok 週 | t409s2081・t410s2088（Harvest の仕様文書を初回登録した PR #104 の承認） |
| [ai/agents/grok-bot/bots/harvest.md:19](bots/harvest.md#L19) | 70〜94% | 軽くする：Harvest は軽メニュー1本 | Grok 週 | 70% の下限：t409s2081・t410s2088（初回登録）。上限を 94% へ：t85s342 |
| [ai/agents/grok-bot/bots/harvest.md:18](bots/harvest.md#L18)、[ai/agents/grok-bot/bots/harvest.md:14](bots/harvest.md#L14)、[ai/agents/grok-bot/bots/harvest.md:21](bots/harvest.md#L21)、[ai/agents/grok-bot/bots/harvest.md:39](bots/harvest.md#L39)、[ai/agents/grok-bot/bots/harvest.md:43](bots/harvest.md#L43) | 95% 以上 | 止める：Harvest は知らせずに終了。実行中も 95% 手前で止める | Grok 週 | t85s342（90% から 95% へ変更。Decision-kaizen-20261230-2） |
| [ai/agents/grok-bot/bots/crew.md:84](bots/crew.md#L84)、[ai/agents/grok-bot/crew/rules.md:69](crew/rules.md#L69)、[ai/agents/grok-bot/crew/routine.md:20](crew/routine.md#L20) | 95% 以上 | 止める：Crew は新しい指示・起動を受けない（急ぎは Chief の判断で例外） | Grok 週 | t85s342（90% から 95% へ変更。Decision-kaizen-20261230-2） |
| [ai/agents/grok-bot/bots/slack.md:39](bots/slack.md#L39) | 95% 以上 | 止める／軽くする：`#ark-board` への報告を止め、Codex の返事の受け取りと Chief への1行だけ続ける | Grok 週 | t85s342（90% から 95% へ変更。Decision-kaizen-20261230-2） |
| [ai/agents/grok-bot/bots/engineering-lead.md:48](bots/engineering-lead.md#L48) | 95% | 止める：新しい計画を止める | Grok 週 | t127s378（ai/agents/grok-bot/bots/engineering-lead.md:54） |
| [ai/agents/grok-bot/bots/crew.md:44](bots/crew.md#L44)、[ai/agents/grok-bot/bots/crew.md:58](bots/crew.md#L58)、[ai/agents/grok-bot/crew/rules.md:58](crew/rules.md#L58) | 80% 以上 | 軽くする：Codex の作業を Grok へ回し、90% 停止まで余裕を残す | Codex 週（主の枠） | 不明（2026-12-30 Chief Bot の判断。ai/agents/grok-bot/bots/crew.md:139） |
| [ai/agents/grok-bot/codex-bot/README.md:24](codex-bot/README.md#L24)、[ai/agents/grok-bot/codex-bot/runner.py:20](codex-bot/runner.py#L20)、box のファイル（repo 外）`/workspace/codex-bot/runner.py:20`、[ai/agents/grok-bot/codex-bot/runner.py:202-205](codex-bot/runner.py#L202)、box のファイル（repo 外）`/workspace/codex-bot/runner.py:202-205`、[ai/agents/grok-bot/bots/crew.md:58](bots/crew.md#L58)、box のファイル（repo 外）`/workspace/codex-bot/README.md:68` | 90% 以上 | 止める：主の枠ともう一方の枠のどちらかが達したら runner を止める | Codex 週 | 不明（リポジトリへの保存は #276、t84s332） |
| [ai/agents/grok-bot/codex-bot/runner.py:173-191](codex-bot/runner.py#L173)、box のファイル（repo 外）`/workspace/codex-bot/runner.py:173-191` | 期間の終わりに 90% となる均等配分 | 軽くする／止める：`--pace` 指定時、その日の分に達したら止める | Codex 週 | 不明（リポジトリへの保存は #276、t84s332） |
| [ai/agents/grok-bot/codex-bot/runner.py:195-201](codex-bot/runner.py#L195)、box のファイル（repo 外）`/workspace/codex-bot/runner.py:195-201` | 上限到達、支出上限、使用量を読めない | 止める：runner を止める | Codex 週 | 不明（リポジトリへの保存は #276、t84s332） |
| [ai/agents/grok-bot/codex-bot/runner.py:206-209](codex-bot/runner.py#L206)、box のファイル（repo 外）`/workspace/codex-bot/runner.py:206-209`、box のファイル（repo 外）`/workspace/codex-bot/README.md:68` | 実行開始時より減少 | 止める：有料クレジットが減ったら runner を止める | クレジット | 不明（リポジトリへの保存は #276、t84s332） |
| box のファイル（repo 外）`/workspace/codex-bot/README.md:71` | 90% | 止める：Codex 起動前に Codex Bot が確認する、と書かれた古い記述 | Grok 週 | 不明 |
| box のファイル（repo 外）`/workspace/grok-dash/build.py:18`、box のファイル（repo 外）`/workspace/grok-dash/build.py:79`<br>Page（repo 外）「Grok 使用量」の行 306,326 | 90% | 知らせる：リセット時の目標と「停止」の線として表示。ページ自体は Bot を止めない | Grok 週 | 不明 |
| box のファイル（repo 外）`/workspace/grok-dash/build.py:158`<br>Page（repo 外）「Grok 使用量」の行 286-287 | ペース線より +1 ポイント超（−1 ポイント未満は「遅い」） | 知らせる：「速い」「遅い」と表示。通知はしない | Grok 週 | 不明 |
| Page（repo 外）「Grok 使用量」の行 339<br>Page（repo 外）「Usage ダッシュボード」の行 677 | リセット時の推定が目標 90% 超 | 知らせる：「目標を超える見込み」と表示 | Grok 週 | 不明 |
| box のファイル（repo 外）`/workspace/grok-dash/build.py:19`<br>Page（repo 外）「Grok 使用量」の行 283-285<br>Page（repo 外）「Usage ダッシュボード」の行 579-583 | 更新から 30 時間超 | 知らせる：「古いデータ」と表示（統一ページは 3 種類すべて） | Grok 週（統一ページは Codex 週・クレジットも） | 不明 |
| box のファイル（repo 外）`/workspace/codex-dash/value.json:1`（`brakePercent`）<br>Page（repo 外）「Codex 残量」の行 343,362 | 使用 90% | 知らせる：runner の停止線を表示 | Codex 週 | 不明 |
| Page（repo 外）「Kaizen 監査」の行 216-217,306<br>box のファイル（repo 外）`/workspace/grok-dash/kaizen-categories.json:4-7` | 80〜90% | 知らせる：週の終わりの目標帯。Grok Bot でしかできない仕事で使い切る目標 | Grok 週 | 不明（Kaizen 監査 Page（repo 外）の行 595 に 12/25 の方針と記載） |
| Page（repo 外）「Usage ダッシュボード」の行 658-661<br>box のファイル（repo 外）`/workspace/grok-dash/unify.py:319-330` | 既存の基準をそのまま表示 | 知らせる：「基準の違い」として 10 項目をそろえずに並べる。新しい基準は足していない | Grok 週／Codex 週／クレジット | t724s3830（並べて表示することの承認） |

改訂 v001（2027-01-02）: カード t737s3901 により、使用量の基準を1つの表にまとめた。数字は変えていない。

EOF::ARK_GROK_BOT_THRESHOLDS
