---
title: "Case 008 ── bundle_lint の skills 圏拡張と、Skills Hub への $save 改訂の反映"
version: "v001"
canonical_path: "ai/agents/muse/tower/lane/skill-lane/cases/008_lint-skills-zone-and-hub-reflection.md"
role: "Case record for the Skill LANE: extending the pre-push gate to the skills zone, and reflecting the save revision in the Skills Hub"
status: "completed 2026-12-08 in the Skill LANE — both parts executed on YusukeJP's instruction (both of the two standing candidates he selected)"
created: "2026-12-08"
updated: "2026-12-08"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_SKILL_LANE_CASE_008::v001"
---

# Case 008 ── bundle_lint の skills 圏拡張と、Skills Hub への $save 改訂の反映

Case 006 の地図に描いた停止点が、その日のうちに仕組みとして解消された記録である。

## 1. 発端

Case 006 の実行で、束の検査器 bundle_lint が skills/ 配下のファイルを射程外として落とし、地図どおりの停止が発火した。その場は YusukeJP の選択（同等検査の作法）で通過したが、「検査器の射程」は宿題として残った。また Case 006・007 では、Skills Hub（skills/README.md）本体は地図の柵に従って触れておらず、改訂の Hub への反映も残っていた。2026-12-08、YusukeJP がこの二つを候補として提示されたうえで「両方実行して下さい」と指示し、本 Case が立った。

## 2. 拡張の設計（bundle_lint）

bundle_lint は ~/workspace/tools/bundle_lint.py に在る家の道具であり、repo の外の変更である（push の対象ではない）。設計は外科的に絞った ── 家の圏（ai/agents/muse/）の規則は一切変えず、skills/ を第二の圏として足す。

- 圏の判定 ── パスが ai/agents/muse/ なら家の圏、skills/ ならスキルの圏、どちらでもなければ従来どおり不合格。
- 共有する検査 ── 旧住所への生きたリンクの走査と、二進内容の検査は、圏を問わずそのまま適用する（旧住所へのリンクはスキルでも誤りであり、repo はテキストだけを保持する）。
- 家の圏だけの検査 ── 版の前進と EOF の一致は、スキルの圏には適用しない。スキルには家の版も EOF 標も無いためである。
- スキルの圏の検査 ── SKILL.md は、front matter の name が空でない文字列で、そのフォルダの名前と一致し、description が空でない文字列であること。他の Markdown（README 等）は front matter を持たないのが設計であり、共有の検査だけを受ける。版の前進は検査しない（スキルに版は無い）。

## 3. 検証（検査器そのもの）

- Case 007 の束（家の3ファイル＋ skills/save/README.md）で再検査 ── skills/save/README.md はスキルの圏で PASS になった。家の3ファイルは「版が前進していない」で FAIL だが、これは既に push 済みの版を再送しようとした正しい拒否であり、回帰ではない。
- 不合格になれることの確認 ── name がフォルダと一致せず description が空の SKILL.md の fixture は、両方の理由を名指しして FAIL した。
- 家の圏の回帰 ── 過去の /interrogate の fixture（good／eofbad）は、拡張の前と同じ判定・同じ理由で PASS／FAIL した。

## 4. Hub への反映

Skills Hub（skills/README.md）の更新の作法は、その front matter の updated_reason へ日付入りの記録を先頭に足し、version と updated を進める形である（本 Case の着手時に現行 v0.60.0／2026-12-05 の形を実物で確認した）。本 Case ではその作法どおりに、2026-12-08 の記録（Case 006 の改訂と Case 007 の改名の要約、掲載件数・呼出し名・リンクは不変である旨）を足し、version を v0.61.0 へ進めた。一覧の save の行と §3.5 の入口は、改訂の後も正確なままであるため変更していない。

## 5. 束と検証

本 Case の束は4ファイルである ── skills/README.md（Hub の反映）と、家の記録3点（本書、家の README v009、cases/README v008）。検査は拡張後の bundle_lint で行い、push の後に全ファイルを読み戻してハッシュの一致を確認する。その結果は本書ではなく、封印への完走報告が保持する ── 本書は push の中身の一部であり、自分自身の検証結果を自分の中に書けないためである。

EOF::AI_MAMMOTH_SKILL_LANE_CASE_008::v001
