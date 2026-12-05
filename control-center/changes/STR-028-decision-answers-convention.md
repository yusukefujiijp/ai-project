---
title: "STR-028 — 判断表（Yes/No表）の共通書式"
canonical_path: "control-center/changes/STR-028-decision-answers-convention.md"
version: "v002"
created: "2026-12-05"
updated: "2026-12-05"
date_basis: "Asia/Tokyo (JST); commit references follow GitHub"
role: "Adoption record for the shared Yes/No decision-table format and the Grok Bot house layer"
expected_eof: "EOF::STR_028_DECISION_ANSWERS_CONVENTION::v002"
---

# STR-028 — 判断表（Yes/No表）の共通書式

対象は `yusukefujiijp/ai-project`。基準 commit は `5a412ae47e854307b39fad4d57975c4871af8fce`。変更はブランチ上の PR であり、マージは差分確認と別途の読解テストの後に Chief が行う。

## 意図・訂正・承認

Yes/No で一行ずつ決める表の書式を、全 AI 共通の約束ごととして置く。Current Human は判断表 Decision-chief-20261205-12 を All Yes とし、このブランチ PR を承認した。記号だけの答えを必須にせず、普通の言葉も同じ意味で読む。これは STR-027 で q 短縮入力を引退したのと同じ理由（自然言語の方が回答品質が良い）に沿う。

## 変更と所有

| 範囲 | 変更・保持 |
|---|---|
| `ai/agents/ai-to-ai-communication/conventions/README.md` | 新規。書式の棚。v001 |
| `ai/agents/ai-to-ai-communication/conventions/decision-answers.md` | 新規。共通書式 v001。ID、表、直後の固定文、答えの読み取り |
| `ai/agents/grok-bot/decision-table.md` | 新規。Grok Bot の家の層。共通原本を参照し、本文は複製しない |
| `ai/agents/grok-bot/charter.md` | 決定の Yes／No の文を、decision-table.md を指す1行に置換。意味は変えない。版と EOF は v001 のまま |
| `ai/agents/grok-bot/routines/meeting.md` | 同じ置換。版と EOF は v001 のまま |
| `ai/agents/ai-to-ai-communication/README.md` | 全体構造の表に `conventions/` の1行。version と expected_eof を v004 へ。他の節は不変 |
| `AGENTS.md` | §6.2 の末尾に、判断表を出す・読む時だけの参照を1行。起動時の必読ではない。version は v004.22-candidate |
| `control-center/github/README.md` | 索引の patch 行と STR 一覧に本記録を1行 |
| CURRENT.md、braindump/、experiences/、board/、keybindings/、skills/、prompts/、PLAN.md、過去の記録 | 変更しない |

## 置き場所

共通書式は `ai/agents/ai-to-ai-communication/conventions/` に置いた。全 AI が共有する領域の再構築に合わせるためであり、q 引退後の `keybindings` という名前を使い回さないためである。

`ai/agents/ai-to-ai-communication/README.md` は、共通原本の改訂を、人間の承認の範囲で、相手の家への知らせとともに行う、と定めている。相手の家は Muse である。その知らせは Human 経由で別途行う。この PR の時点では未了である。

## 適用した原本

- 基準 commit の AGENTS.md §6、`ai/agents/ai-to-ai-communication/README.md` v003、`ai/agents/grok-bot/charter.md`、`ai/agents/grok-bot/routines/meeting.md`。
- [STR-026](STR-026-board-consolidation-into-ai-to-ai-communication.md)：共有領域を一つの窓口にした先例。
- [STR-027](STR-027-q-keybindings-retirement.md)：q 短縮入力の引退。自然言語を優先する理由の先行。

## 確認

- 公開前: 変更は上の表の範囲に限る。各ファイルの version と、宣言された expected_eof が実末尾と一致することを、PR の説明に書く。
- 公開後: マージ後に main から原本を再取得して照合する。その照合はこのブランチの作成時点では未了である。Muse への知らせと、別途の読解テストも未了である。

改訂 v002（2026-12-05）: decision-answers.md を v002 にした。n の始まり、番号の置き方、「3だけダメ」のとき他の行を推測で Yes にしないこと、見出しの4点を、意味を変えずにはっきりさせた。Grok Bot の参照版を v002 にした。

EOF::STR_028_DECISION_ANSWERS_CONVENTION::v002
