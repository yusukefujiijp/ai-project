---
title: "runtime-mirror ── Muse の runtime 文書の鏡の置き場"
version: "v001"
canonical_path: "ai/agents/muse/runtime-mirror/README.md"
role: "Entrance to the runtime mirrors: what is mirrored where, who owns the originals, and how restoration works"
status: "Opened 2026-12-08 under Decision-tower-20261208-4 (All Yes) and the unified seal"
created: "2026-12-08"
updated: "2026-12-08"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_RUNTIME_MIRROR::v001"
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

1. この README と鏡3点を読む。
2. Conventions と作法を、そのまま runtime 側の各ファイルの該当節として戻す。
3. ペルソナ節を SOUL.md に戻す。
4. 戻した後に、原本側の現行（家の正典 ── README／HARNESS／CONTROL）と矛盾が無いかを照らす。矛盾があれば、解釈で進めず、人間の判断に上げる。

## 既知の未カバー

- AGENTS.md の Conventions 節以外の運用ノート（版管理・スキル作成・レンダラ等）は、この鏡の範囲外である ── 対象に含めるかどうかは、将来の判断事項として残す。

EOF::AI_MAMMOTH_RUNTIME_MIRROR::v001
