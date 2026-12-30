---
title: "runtime-mirror ── Muse の runtime 文書の鏡の置き場"
version: "v002"
canonical_path: "ai/agents/muse/runtime-mirror/README.md"
role: "Entrance to the runtime mirrors: what is mirrored where, who owns the originals, and how restoration works"
status: "Opened 2026-12-08 under Decision-tower-20261208-4 (All Yes) and the unified seal"
created: "2026-12-08"
updated: "2026-12-30"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_RUNTIME_MIRROR"
---

# runtime-mirror

Muse の runtime 側にしか無い文書（リセットで失われる側）の、復元のための鏡の置き場である。

## 原則

- **原本は runtime 側が単一所有** ── ここにあるのは写しであり、原本ではない。文面の正しさは、常に原本で決まる。
- **鏡の仕事は復元だけ** ── runtime がリセットされた時、未来の Muse がここから作法とペルソナを戻せることが、この置き場の成否である。置いたかどうかではなく、鏡だけで言い直せるかどうかで測る。
- **同期の作法** ── 常設の作法が変わったら、変えた部屋の次の束で、対応する鏡を更新する（Decision-tower-20261208-4 行4）。鏡の更新が漏れると、check_mirrors がズレとして表示する。

## 鏡の一覧

| 鏡 | 原本（runtime 側） | 範囲 |
|---|---|---|
| agents-conventions.md | ~/AGENTS.md | Conventions 節 |
| proactive-practices.md | ~/PROACTIVE_PREFERENCES.md | How 節（常設の作法）の抽出 ── 全文ではない |
| soul-persona.md | ~/SOUL.md | Ark Project design persona 節 |

隣接する既存の鏡 ── AGENTS.md の訂正ルール表の鏡は pstack-backup/rule-table.md が持つ（ここには複製しない）。

## 復元の手順

1. この README と鏡3点を読み、各鏡の最終同期日と未同期の範囲を確認する。[Conventions の鏡](agents-conventions.md) の最終同期日は冒頭の「版の記録」で確かめる。`updated` は注記だけの改訂でも変わる。
2. **復元前**に、同期時点の Conventions と現行の書き込み規約を照合する。
   - [リポジトリの AGENTS.md §5.1](../../../../AGENTS.md#51-mainline-and-write-guard) に従い、[共通原本 auto-merge.md](../../ai-to-ai-communication/conventions/auto-merge.md) で PR 経由の原則と自動マージ・人間の承認の条件（§3・§4）を確認する。[外部 AI 向け案内 §3](../../ai-to-ai-communication/conventions/for-outside-ais.md) で直接書き込みの例外と復旧責任も確認する。案内と原本が異なる場合は原本を優先する。
   - `ai/agents/muse/` の PR では [Muse の採用記録 §2〜4](../auto-merge.md) も確認する。常時確認ファイルを含む場合や共通原本と食い違う場合は、自動マージせず人間に確認する。
3. 鏡の一覧に従い、Conventions・作法・ペルソナの確認できた範囲だけを各ファイルの該当節に戻す。残っている新しい原文を古い鏡で上書きしない。原文を取得できない差分は未同期と明示し、推測で補わない。
4. **復元後**に、戻した内容を家の正典（README／HARNESS／CONTROL）と手順2の規約に照らす。矛盾が残れば、該当する操作を止めて人間の判断に上げる。

**書き込み前の確認** ── 鏡が未同期でも、リポジトリのどのフォルダに書く場合も、作業方法を選ぶ前に手順2の現行規約を確認する。push 前には、提出する変更を含む作業ツリーで `tools/check_*.py` と `tools/tests` の全検査を通す。

## 既知の未カバー

- AGENTS.md の Conventions 節以外の運用ノート（版管理・スキル作成・レンダラ等）は、この鏡の範囲外である ── 対象に含めるかどうかは、将来の判断事項として残す。

版の記録：v002（2026-12-30）── Codex Bot の下書き提案（マージは人間の判断待ち）。復元前後に現行の書き込み規約を照合し、未同期の差分を扱う手順を加えた。

EOF::AI_MAMMOTH_RUNTIME_MIRROR
