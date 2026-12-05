---
title: "STR-029 — 成功事例2件（失敗を先に言う／想定内化の共有登録）"
canonical_path: "control-center/changes/STR-029-success-cases-failure-first-and-soteinaika.md"
version: "v001"
created: "2026-12-05"
updated: "2026-12-05"
date_basis: "Asia/Tokyo (JST); commit references follow GitHub"
role: "Adoption record for two success-case registrations authorized by Decision-20261205-2 #5 and #6"
expected_eof: "EOF::STR_029_SUCCESS_CASES_FAILURE_FIRST_AND_SOTEINAIKA::v001"
---

# STR-029 — 成功事例2件（失敗を先に言う／想定内化の共有登録）

対象は `yusukefujiijp/ai-project`。基準 commit は `35a5aa4ed57b09a961243146bfe3e4d7dd22abad`。変更はブランチ上の PR であり、マージは差分確認の後に Chief が行う。

## 意図・訂正・承認

Current Human は判断表 Decision-20261205-2 の #5 と #6 を Yes とした（2026-12-05）。#5 は、その日の「失敗を先に言う、それを仕組みに変える」を Grok Bot 側の事例集へ追加すること。#6 は、既にある想定内化の事例を共有の success-cases へ登録すること（他の AI と書き込みがぶつからないかを確かめてから）。私的な言葉の原文、メールアドレス、秘密情報、会話の URL や内部 ID は公開リポジトリに入れない。

## 変更と所有

| 範囲 | 変更・保持 |
|---|---|
| `ai/agents/grok-bot/references/success-cases/success-cases.jsonl` | 1行追加。事例「失敗を先に言う、それを仕組みに変える」。case schema 1。ID `1418adba-0736-4603-a487-21481dedbfa5` |
| `ai/agents/grok-bot/references/success-cases/README.md` | 一覧に1行追加。想定内化の共有登録が済んだことを残し方へ反映。version と expected_eof を v002 へ |
| `references/success-cases/success-cases.jsonl` | 想定内化を1行追加。家の原本と同一 ID `ccad05fc-4905-4df6-8ef9-d7bdad05180f`。出典で家の原本を指す。既存12行は不変 |
| `references/success-cases/README.md` | 一覧の先頭に想定内化を1行。version と expected_eof を v0.18.0 へ。一件ごとの新しい Markdown は置かない |
| `control-center/github/README.md` | 索引の patch 行と STR 一覧に本記録を1行。version と expected_eof を v0.2.12 へ |
| 憲章、会議ルーチン、共有の既存12事例の本文、他の家の事例棚 | 変更しない |

## 置き場所

新しい事例の本文は、Grok Bot 家の JSONL に置く。想定内化の共有登録は、共有契約（case schema 1）に従い、家の行の ID を引き継ぐ。共有の `case` には、他の AI が家の棚を開かなくても読めるよう、家の原本と同じ本文を置く。複製の代わりに出典だけへ逃がす形式は、共有契約の「十分に記す」条件を満たさないため採らない。

## 適用した原本

- 基準 commit の `ai/agents/grok-bot/references/success-cases/`（想定内化 1件、README v001）と `references/success-cases/README.md` v0.17.0。
- [STR-023](STR-023-shared-references-three-pillars.md)：共有 case の行形式と更新契約。
- [STR-028](STR-028-decision-answers-convention.md)：判断表の承認を記録する形式の直前の例。

## 確認

- 公開前: 変更は上の表の範囲に限る。各ファイルの version と、宣言された expected_eof が実末尾と一致することを、PR の説明に書く。共有 JSONL は基準 revision の12行を保持したうえで1行追加し、全行を検査する。
- 公開後: マージ後に main から原本を再取得して照合する。その照合はこのブランチの作成時点では未了である。見張りの迷惑メールでの反応、相手の家の対になる仕組み、効き目の反復は、事例本文どおり未確認のままである。

EOF::STR_029_SUCCESS_CASES_FAILURE_FIRST_AND_SOTEINAIKA::v001
