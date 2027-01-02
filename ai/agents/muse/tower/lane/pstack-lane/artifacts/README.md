---
title: "pstack-lane artifacts — LANE の成果物"
version: v006
canonical_path: ai/agents/muse/tower/lane/pstack-lane/artifacts/README.md
role: entrance and provenance for the pstack LANE's deliverables
status: active
created: 2026-12-04
updated: 2026-12-30
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_LANE_ARTIFACTS_README
---

# pstack-lane artifacts ── LANE の成果物

pstack LANE の成果物（報告書・調査記録）の保存場所。LANE の憲章と状態は家の README と移行記録が持ち、ここは成果物だけを置く。

## 保存物

| ファイル | 中身 |
|---|---|
| agent-text-audit-step1_2026-12-04.md | Lauren Tan の /no-prose 監査プロンプトのステップ1（棚卸しと3分類、121文書・688,439 bytes）の報告書 |
| interrogate-bundle-lint-round3_2026-12-03.md | /interrogate 第3ラウンド報告（bundle_lint） |
| interrogate-bundle-lint-round4_2026-12-03.md | /interrogate 第4ラウンド報告（bundle_lint） |
| interrogate-bundle-lint-round5_2026-12-03.md | /interrogate 第5ラウンド報告（bundle_lint、LANE 内回転） |
| interrogate-check-mirrors-overnight_2026-12-03.md | /interrogate 夜間ラウンド報告（check_mirrors） |
| interrogate-check-mirrors-post-change_2026-12-03.md | /interrogate 変更後ラウンド報告（check_mirrors） |
| interrogate-check-mirrors-round2_2026-12-03.md | /interrogate 第2ラウンド報告（check_mirrors） |
| interrogate-check-mirrors-round3_2026-12-03.md | /interrogate 第3ラウンド報告（check_mirrors、LANE 内回転） |
| zenn-pstack-book-reading-log_2026-12-02.md | kaito『AIエージェントに開発を任せる環境をつくる』全60章の熟読・原典照合ログ |
| agent-text-audit-step2-completion_2026-12-06.md | 監査ステップ2の完了監査（B未 25,272 バイトの14ファミリーの処分総括。鎖「監査ステップ2の完遂」の終了報告） |
| f10-handover-spec_2026-12-06.md | F10 引継ぎ仕様（DESIGN-LAW の動きの標準を Herd LANE の render-check 拡張へ） |
| interrogate-check-mirrors-round5_2026-12-06.md | /interrogate 第5ラウンド報告（check_mirrors、skill-lint/eval-scan 項目追加） |
| interrogate-check-mirrors-round6_2026-12-06.md | /interrogate 第6ラウンド報告（check_mirrors、reply-lint/proc-check 項目追加） |
| audit-grid-map_2026-12-10.md | 監査格子地図 ── Lauren Tan の7分類への家の機構の写像、判断の負債の基線、eval パイロットの結果、会議の測定の定義（分析提案5件の実行、Decision-tower-20261209-1 行1） |
| interrogate-proc-check-fix_2026-12-06.md | /interrogate proc_check 修正監査報告（全23ラウンド ── 終了時照合の所見3件から production-safe まで。proc-check.md v002 の対） |
| method-seeds_2026-12-30.md | 方法の種子（Method Seeds）── Blind二重化 2+2 を中心に連動する家の方法群8つの命名と一文定義（他 AI・Future AI への分脈の受け渡し用、YusukeJP が重要用語として指定） |
| interrogate-method/ | Next Loop 方法への他家監査（Loop 2、2026-12-04）の dossier 一式 ── brief・fixture・Codex 生出力・裁定・方法 v001 写し／v002 草案。入口と来歴は同フォルダの README |

## 保存版についての注記

- 各ファイルは **保存版** である ── repo の作法として front matter と EOF マーカーを付けてあるが、本文は原本と同一。唯一の例外は第4ラウンド報告で、文中の旧アドレス例示をゲート（現用リンク検査）に合わせてフェンスへ移した（ファイル内に注記あり）。
- 原本の所在：監査報告書は `~/workspace/your_files/agent-text-audit-step1_v001.md`、/interrogate 報告書は `~/workspace/codex-experiment/` の各ラウンドフォルダ、熟読ログは `~/workspace/pstack-port/zenn-book/reading-log.md`。
- /interrogate（検証器）のフィクスチャと生出力は原本側に残る（本フォルダは報告書のみ）。方法監査の dossier は例外として、証拠の連鎖を保つため一式を interrogate-method/ に保存する（原本は `~/workspace/codex-experiment/interrogate-method/`。各 .md は保存版の作法により front matter と EOF マーカーを付し、本文は原本と同一）。

EOF::PSTACK_LANE_ARTIFACTS_README
