---
title: "STR-026 — board の ai-to-ai-communication への一括化"
canonical_path: "control-center/changes/STR-026-board-consolidation-into-ai-to-ai-communication.md"
version: "v002"
created: "2026-12-05"
updated: "2026-12-05"
date_basis: "Asia/Tokyo (JST); commit references follow GitHub"
role: "Board consolidation rationale, evidence, scope and validation record — the ai-to-ai-communication folder as the single window for inter-AI communication"
expected_eof: "EOF::STR_026_BOARD_CONSOLIDATION::v002"
---

# STR-026 — board の ai-to-ai-communication への一括化

対象は `yusukefujiijp/ai-project` の main、基準 commit は `a6668c3ce2c791a5a17e5b6b935be82f9a1b1a62`（CURRENT.md と braindump/ の新設＝窓口の土台の公開 commit）。担当は Muse（AI-Mammoth／Tower）。

## 意図・訂正・承認

board/ は AI-Agent 間コミュニケーションの先取りとして 2026-10-01 に始まったが、当時はそれを日常的に担える AI-Agent（家と席を持ち、往復できる主体）が揃わず、活用し切れていなかった。2026-12-05、家々の整備と最初の越境メール交換（Grok Bot／Chief Bot）の成立を受けて、Human（YusukeJP）は次の設計を熟議で確定した ── ai/agents/ai-to-ai-communication/ を、各 AI-Agent が1フォルダで共有情報の全てを理解できる唯一の「窓口」とし、board/ をその中へ移して一括化する。root 直下のフォルダを12ほどへ減らす Human の意向にも一致する。

実行は2つの単位に分けた。第1単位（窓口の土台）は CURRENT.md・braindump/ の新設と共通マニュアル v002 で、基準 commit として公開済み。本記録の対象は第2単位（本移行）であり、Plan Mode の計画を経て、Human の封（2026-12-05 17:43 JST、Next Loop 形式）で実行した。封の提示には、棚卸しで未確定だった2件の判断事項と推奨を含み、封をもって推奨どおりに確定した ── (1) ark27/ark28 の章ファイル群は歴史として凍結する。(2) experiences の記録の `current_state_owner` フィールドは、現行ポインタの形をしているため、その1フィールドだけを付け替える。

## 変更と所有

| 範囲 | 変更・保持 |
|---|---|
| `ai/agents/ai-to-ai-communication/board/` の9ファイル | board/ から移設。`canonical_path` を新住所へ更新し、外向き相対リンクは深さの変化（+3）に応じて再計算。HTML 2件はバイト同一。入口 README は v005 とし、移行を updated_reason に記録。2つの Topic README には配置案内を追記 |
| 生きている参照16件 | root README／skills（board・load・save）／ai/agents/README／共通マニュアル／experiences 入口／Dots の入口とログ／Dots LANE の家／records／prompts（入口と covenant）／control-center/github/PLAN／ark99 入口 ── Board へのポインタを新住所へ付け替え |
| `experiences/20261003-ark28-03-board-continuity-dialogue.md` | 判断 (2) により `current_state_owner` の1フィールドだけ付け替え。本文と他の来歴フィールドは不変 |
| 共通マニュアル（v003）・CURRENT（v002） | Board の現住所と移行の完了を反映 |
| 本 STR と `control-center/github/README.md` の索引 | 本記録の追加（索引は front matter の patch 行と一覧の両方） |
| 旧 `board/` | 入口 README は移転案内に置き換え、残り8ファイルは削除する（本単位の第2の束で実施し、検証は v002 の追記で残す） |
| 歴史の43件 | 変更しない。固定 commit の URL は移行後も解決し、章ファイル群は判断 (1) により凍結する |

## 棚卸し（根拠）

移行に先立ち、board/ への参照を持つ68ファイルを全数列挙し、区切りを変えた第2パスで検証した（追加検出1件を統合）。分類は LIVING 16／SELF 9／HISTORICAL 43／UNKNOWN 2（上記の判断で解消）。偽陽性10件（skills/board 自身への参照、Grok 家の別 board 等）は実測で対象外と確定した。root の AGENTS.md は board/ を参照していない（0件）。

## 適用した原本

- repo の AGENTS.md（共通契約）、ai/agents/ai-to-ai-communication/README.md（共通マニュアル）、board/README.md（移行前の v004）、STR-020（窓口の土台となった共通領域の創設記録）、STR-022（移設の先例 ── Dots 原本の移設と実運用切替）。

## 検証

- 公開前: 移設9ファイルの相対リンク再計算を全件表示して確認し、旧住所への生きている参照が残っていないことを検索で確認した。付け替え16件は各ファイルの原本取得→置換→再読の手順で検証する。
- 公開後の検証（v002 追記）: 第1の束（移設9・付け替え16＋1フィールド・マニュアル v003・CURRENT v002・索引・本記録 v001、計30ファイル）は commit `d64f50a4b20d9d8c7300ffefc97cff140fd32ad1` で公開し、固定 commit から全30ファイルを再取得して MD5 が全件一致した。第2の束で旧 `board/README.md` を移転案内に置き換え、旧住所の残り8ファイルを削除した。残る確認は1つ ── Dots の日次報告が新住所（ai/agents/ai-to-ai-communication/board/report/daily-report/）で書かれることの観測であり、観測されるまで移行の最後の確認として開いたままにする。

EOF::STR_026_BOARD_CONSOLIDATION::v002
