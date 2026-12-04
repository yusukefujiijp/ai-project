---
title: "pstack-lane artifacts — LANE の成果物"
version: v002
canonical_path: ai/agents/muse/tower/lane/pstack-lane/artifacts/README.md
role: entrance and provenance for the pstack LANE's deliverables
status: active
created: 2026-12-04
updated: 2026-12-04
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_LANE_ARTIFACTS_README::v002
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
| interrogate-method/ | Next Loop 方法への他家監査（Loop 2、2026-12-04）の dossier 一式 ── brief・fixture・Codex 生出力・裁定・方法 v001 写し／v002 草案。入口と来歴は同フォルダの README |

## 保存版についての注記

- 各ファイルは **保存版** である ── repo の作法として front matter と EOF マーカーを付けてあるが、本文は原本と同一。唯一の例外は第4ラウンド報告で、文中の旧アドレス例示をゲート（現用リンク検査）に合わせてフェンスへ移した（ファイル内に注記あり）。
- 原本の所在：監査報告書は `~/workspace/your_files/agent-text-audit-step1_v001.md`、/interrogate 報告書は `~/workspace/codex-experiment/` の各ラウンドフォルダ、熟読ログは `~/workspace/pstack-port/zenn-book/reading-log.md`。
- /interrogate（検証器）のフィクスチャと生出力は原本側に残る（本フォルダは報告書のみ）。方法監査の dossier は例外として、証拠の連鎖を保つため一式を interrogate-method/ に保存する（原本は `~/workspace/codex-experiment/interrogate-method/`。各 .md は保存版の作法により front matter と EOF マーカーを付し、本文は原本と同一）。

EOF::PSTACK_LANE_ARTIFACTS_README::v002
