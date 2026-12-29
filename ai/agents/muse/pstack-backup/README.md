---
title: pstack-backup — Muse 内 pstack 移植の差分バックアップと再建手順
version: v045
canonical_path: ai/agents/muse/pstack-backup/README.md
role: Muse 内（~/workspace/custom-skills/）にある pstack 移植のうち、カスタムされた差分だけを保存し、原文移植を上流から再建する手順を保持する。復元専用の鏡であり、編集の本命は Muse 内。
status: backup-mirror
created: 2026-11-27
updated: 2026-12-29
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_README
---

# pstack-backup — 差分だけを保存する

## これは何か

Lauren Tan (@poteto) の pstack（本体は cursor/plugins、MIT）を Muse へ移植した41本のうち、**我々のカスタムが入っているものだけ**のバックアップ。原文のままの移植はここに置かない。本体は上流にあり、毎朝のウォッチが上流を向いている。丸ごとの複製は版の化石化を招く（原則: 参照は原本へ）。

## 編集の方向（厳守）

- 本命は Muse 内: `~/workspace/custom-skills/pstack_*/` と `~/AGENTS.md`。編集は常にそちら。
- ここは復元専用の鏡。ローカルが失われた時だけ、ここから戻す。
- 鏡の更新は、ローカル更新後のバンドルに同梱する（1バンドル1認識）。

## 保存物

| ファイル | 中身 | 本命の所在 |
|---|---|---|
| muse-adapter.md | Muse 用アダプタ文書（完全な原作） | custom-skills/pstack_muse_adapter/ |
| poteto-mode.md | 適応版ルーター（承認規律・Playbooks 節を含む） | custom-skills/pstack_poteto_mode/ |
| never-block-on-the-human.md | 日本語の適応注記つき原則 | custom-skills/pstack_principle_never_block_on_the_human/ |
| rule-table.md | /correct 対応表（規則↔執行者）の鏡 | ~/AGENTS.md の Correction rule table 節 |
| figure-it-out.md | 適応ヘッダつきスキル（未移植スキルへの参照注記あり） | custom-skills/pstack_figure_it_out/ |
| correct.md | 適応ヘッダつきスキル | custom-skills/pstack_correct/ |
| interrogate.md | 適応ヘッダつきスキル（arena／in-your-own-words の読みの注記あり） | custom-skills/pstack_interrogate/ |
| no-prose.md | 適応ヘッダつきスキル（参照先の読みと Eval プレイブックへの相対リンクの注記あり） | custom-skills/pstack_no_prose/ |
| in-your-own-words.md | 適応ヘッダつきスキル（言語化の読みの注記あり） | custom-skills/pstack_in_your_own_words/ |
| eval.md | 適応ヘッダつきプレイブック（arena 未移植・判定者の制約の注記あり） | custom-skills/pstack_playbook_eval/ |
| session-pickup.md | 適応ヘッダつきプレイブック（Muse の足跡への置換あり） | custom-skills/pstack_playbook_session_pickup/ |
| investigation.md | 適応ヘッダつきプレイブック | custom-skills/pstack_playbook_investigation/ |
| authoring-a-skill.md | 適応ヘッダつきプレイブック | custom-skills/pstack_playbook_authoring_a_skill/ |
| explain-the-number.md | 適応ヘッダつき原則 | custom-skills/pstack_principle_explain_the_number/ |
| watch-cron.md | 日次ウォッチ cron（poteto-pstack-daily）の指示文と定義の鏡 | Muse の cron 保存定義（owner: goal:lauren-tan-poteto-pstack-daily-watch） |
| bundle-lint.md | v012 | 2026-12-11 | ローカル原本 ~/workspace/tools/bundle_lint.py（push 前ゲート。検査5点＋skills ゾーン、ALL PASS でなければ push しない。標準手順は verify_repo_writes スキル） |
| check-mirrors.md | v013 | 2026-12-26 | ローカル原本 ~/workspace/pstack-port/check_mirrors.py（鏡の新鮮度チェッカー。台帳との突合で網羅性も担保し、自身の鏡も検査対象に含む） |
| reply-lint.md | v001 | 2026-12-06 | ローカル原本 ~/workspace/tools/reply_lint.py（返信契約チェッカー。監査ステップ2・F6＋F12） |
| proc-check.md | v002 | 2026-12-06 | ローカル原本 ~/workspace/tools/proc_check.py（決定ログの完了証拠チェッカー。監査ステップ2・F8） |
| skill-lint.md | v008 | 2026-12-15 | ローカル原本 ~/workspace/tools/skill_lint.py（移植の完全性チェッカー。監査ステップ2・F7） |
| eval-scan.md | v001 | 2026-12-06 | ローカル原本 ~/workspace/tools/eval_scan.py（Eval の事前登録と結果の汚染スキャナ。監査ステップ2・F5） |
| renderer-smoke.md | レンダラ煙テスト renderer_smoke.py の鏡 | ~/workspace/tools/renderer_smoke.py |
| bug-fix.md | 適応ヘッダつきプレイブック | custom-skills/pstack_playbook_bug_fix/ |
| multi-phase-plan.md | 適応ヘッダつきプレイブック | custom-skills/pstack_playbook_multi_phase_plan/ |
| prototype.md | 適応ヘッダつきプレイブック | custom-skills/pstack_playbook_prototype/ |
| pause-safely.md | 適応ヘッダつきプレイブック | custom-skills/pstack_playbook_pause_safely/ |
| subtract-before-you-add.md | 注記つき原則 | custom-skills/pstack_principle_subtract_before_you_add/ |
| make-operations-idempotent.md | 注記つき原則 | custom-skills/pstack_principle_make_operations_idempotent/ |
| foundational-thinking.md | 注記つき原則 | custom-skills/pstack_principle_foundational_thinking/ |
| model-the-domain.md | 注記つき原則 | custom-skills/pstack_principle_model_the_domain/ |
| redesign-from-first-principles.md | 注記つき原則 | custom-skills/pstack_principle_redesign_from_first_principles/ |
| outcome-oriented-execution.md | 必須の適応注記つき原則 | custom-skills/pstack_principle_outcome_oriented_execution/ |
| boundary-discipline.md | 注記つき原則 | custom-skills/pstack_principle_boundary_discipline/ |
| experience-first.md | 注記つき原則 | custom-skills/pstack_principle_experience_first/ |
| exhaust-the-design-space.md | 注記つき原則 | custom-skills/pstack_principle_exhaust_the_design_space/ |
| test-behavior-not-implementation.md | 注記つき原則 | custom-skills/pstack_principle_test_behavior_not_implementation/ |
| type-system-discipline.md | 注記つき原則 | custom-skills/pstack_principle_type_system_discipline/ |
| migrate-callers-then-delete-legacy-apis.md | 注記つき原則 | custom-skills/pstack_principle_migrate_callers_then_delete_legacy_apis/ |

（2026-12-01 の backup 束で、適応の入った移植は全て鏡を持つようになった。残りの原文移植は、上流＋下記の固定点＋再建手順から再建する。）

<a id="port-registry"></a>

## 移植レジストリ（22本は上流 v0.15.48 から 2026-11-27、16本は v0.15.49 から 2026-12-01、3本は v0.15.51 から 2026-12-08、計41本。原則は全24本が揃った）

- ルーター: pstack_poteto_mode（適応版）
- アダプタ: pstack_muse_adapter（Muse 原作）
- 原則12: prove_it_works / encode_lessons_in_structure / attack_the_premise / laziness_protocol / sequence_verifiable_units / guard_the_context_window / build_the_lever / fix_root_causes / explain_the_number / separate_before_serializing_shared_state / minimize_reader_load / never_block_on_the_human（適応注記つき）
- スキル5: reframe / sharpen / figure_it_out / correct / interrogate（適応ヘッダつき、2026-12-08）
- スキル1（2026-12-08、第12弾）: no_prose（適応ヘッダつき ── 参照先は移植済みの2点に読む。Eval プレイブックへのリンクは同日の整合修正でローカル移植への相対リンクに適応済み）── スキルは計6本、移植は計40本
- スキル1（2026-12-08、第13弾）: in_your_own_words（適応ヘッダつき ── 家の「言語化」の上流の対応物。本文は原文の一文のまま VERBATIM）── スキルは計7本、移植は計41本
- プレイブック4: authoring_a_skill / investigation / session_pickup / eval
- 追加の原則12（2026-12-01、第5〜10弾）: subtract_before_you_add / make_operations_idempotent / foundational_thinking / model_the_domain / redesign_from_first_principles / outcome_oriented_execution / boundary_discipline / experience_first / exhaust_the_design_space / test_behavior_not_implementation / type_system_discipline / migrate_callers_then_delete_legacy_apis ── これで上流の原則は全24本が揃った
- 追加のプレイブック4（2026-12-01、第5〜10弾）: bug_fix / multi_phase_plan / prototype / pause_safely ── 移植済みプレイブックは計8本


### 出典URL（鏡のない原文移植12本）

鏡を持つ移植は鏡自身が頭注で出典を示す。鏡のない原文移植（原則10・スキル2）は、復元の際に類推なしで原本へ辿れるよう、出典URLをここに集める（各移植の頭注から採取した一次情報）。

| 移植 | 出典（上流 cursor/plugins） |
|---|---|
| prove_it_works | https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md |
| encode_lessons_in_structure | https://github.com/cursor/plugins/blob/main/pstack/skills/principle-encode-lessons-in-structure/SKILL.md |
| attack_the_premise | https://github.com/cursor/plugins/blob/main/pstack/skills/principle-attack-the-premise/SKILL.md |
| laziness_protocol | https://github.com/cursor/plugins/blob/main/pstack/skills/principle-laziness-protocol/SKILL.md |
| sequence_verifiable_units | https://github.com/cursor/plugins/blob/main/pstack/skills/principle-sequence-verifiable-units/SKILL.md |
| guard_the_context_window | https://github.com/cursor/plugins/blob/main/pstack/skills/principle-guard-the-context-window/SKILL.md |
| build_the_lever | https://github.com/cursor/plugins/blob/main/pstack/skills/principle-build-the-lever/SKILL.md |
| fix_root_causes | https://github.com/cursor/plugins/blob/main/pstack/skills/principle-fix-root-causes/SKILL.md |
| separate_before_serializing_shared_state | https://github.com/cursor/plugins/blob/main/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md |
| minimize_reader_load | https://github.com/cursor/plugins/blob/main/pstack/skills/principle-minimize-reader-load/SKILL.md |
| reframe | https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md |
| sharpen | https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md |

## プレイブックの棚卸し（2026-12-01 ── 未移植14本の切り分け）

上流のプレイブックは全22本。移植済みは8本（authoring-a-skill／investigation／session-pickup／eval／bug-fix／multi-phase-plan／prototype／pause-safely）。残り14本は以下のとおり切り分けた。原則と違い、プレイブックは「発動条件が実在する実タスクが呼んだ時に1本ずつ」が方針 ── この節は、後の冷たい開始が再判定しなくて済むための記録である。

移植しない（確定 ── 2026-11-27 の第1〜4弾で決定）:

| プレイブック | 理由 |
|---|---|
| autopilot-full | 自動マージが YusukeJP の封印制と正面衝突する |
| autopilot-stack | 積み上げ PR の自動運転 ── 同じ衝突。push は一束主義 |
| worktree-cleanup | Cursor の worktree 運用の後始末で、Muse に対応物がない |
| runtime-forensics | Cursor のランタイム痕跡の解析で、対象が存在しない |
| trace-forensics | トレース基盤が Cursor 側のもので、対象が存在しない |

実タスク待ち（発動条件が来たら移植する）:

| プレイブック | 発動条件 |
|---|---|
| visual-parity | Herd LANE のデッキ描画検証が進む時（レンダラ B0 は解決済み） |
| refactoring | canon やデッキの大規模な組み替えが発生した時 |
| feature | figure-it-out と multi-phase-plan で回らない規模の機能構築が来た時 |
| perf-issue | 測れる性能問題が実際に問題化した時 |
| hillclimb | 数値目標を登る反復改善の仕事が来た時 |
| autonomous-run | 夜間の自律実行を本当に走らせる仕事が来た時（現在の cron は観測のみ） |
| shipping | リリースとして出す作業が発生した時 |
| babysit | PR をマージ可能まで見守る流れを採用した時 |
| opening-a-pr | PR ベースの流れを採用した時（現状は bug-fix の最終段の参照として部分的に効くだけ） |

発動済み・未移植のスキル（スキルであってプレイブックではないので、上表には混ぜない）:

| スキル | 状態 |
|---|---|
| /no-prose | **2026-12-08、移植済み**（Decision-pstack-20261208-4、All Yes）。棚卸し・評価（2026-12-08、Decision-pstack-20261208-3 行1）:上流 v0.15.51 で追加されたスキル。発動条件は家に実在する ── 2026-12-04 に本人の監査プロンプトで家の文書へ step 1（棚卸し・分類）と step 2（機構化）を実行済みで、文書監査は継続する実務。依存は principle-encode-lessons-in-structure と Eval プレイブックで、いずれも移植済み ── 未移植の依存を持たない。disable-model-invocation: true（明示の発動のみ）で封の文化と両立する。評価: 移植を推奨 ── 移植そのものは別の単位として封を仰ぐ。原本スナップショットは ~/workspace/pstack-port/upstream/skill-no-prose.md |
| /interrogate | 発動済み（2026-12-02）。初仕事: bundle_lint への攻撃的検査、裏づけ済み欠陥7件。当初はスキル未移植、方法のみで実行。同夜、変更後ゲートへの遡及実施も完了（回帰10/10、新規6群は 2026-12-03 に修正）。検証器への /interrogate は「検証器自身への変更」を発動条件とする定期監査となった。**2026-12-08、移植済み** ── Next Graph の単位として封で実行し、適応の判断（arena／in-your-own-words の読み）は Decision-pstack-20261208-1（All Yes）で確定。本文は原文のまま（skill_lint で VERBATIM として機械照合）、鏡は interrogate.md |

## 再建手順（原文移植が失われた場合）

1. 上流 cursor/plugins の pstack から、対象スキルの SKILL.md（プレイブックは skills/poteto-mode/playbooks/<name>.md）を取得する。
2. フォルダ名は `pstack_<name>`（原則は pstack_principle_<name>、プレイブックは pstack_playbook_<name>）。
3. SKILL.md の冒頭に頭注を付ける: 上流の版、出典 URL、「Original by Lauren Tan (@poteto), MIT License」、適応点。本文は原文のまま。
4. skill.yaml を添える: name（フォルダ名と一致）、title、description（一文）、category「Work and knowledge」、include_in_prompt: false。
5. 機械照合する: 上流の本文行が移植側に全て存在すること（見出し記号の差は許容し、報告する）。
6. ルーターの Playbooks 節と原則インデックスが、新しい構成と一致するよう直す。

更新記録（2026-12-04）：Eval プレイブックの移植を上流 v0.15.51 の改訂に合わせて更新した（eval.md 鏡 v002）。他の移植37件は従来のベースラインのまま。

更新記録（2026-12-04・F9）：check_mirrors に編集方向の診断（DRIFT 行の direction hint）を追加し、鏡を v005 に同期した。/interrogate 第4ラウンドで攻撃済み ── 所見5件のうち3件を修正（巨大な版数値での異常終了、不可能な日付の証拠化、対応表のヒントの証拠範囲）、2件は宣言済みの限界として docstring に明記。回帰は統合ランナー 37/37。

更新記録（2026-12-06・監査ステップ2の鎖 輪1〜2）: 検証器を2本新設し鏡を追加した ── skill_lint.py（F7、38移植の完全性。実データ ALL PASS、skill.yaml の厳密 YAML 不正7件は NOTE として記録）と eval_scan.py（F5、Eval 汚染スキャナ）。check_mirrors に両者のフェンス項目を追加し、鏡を v006 に同期。変更は /interrogate 第5ラウンドで攻撃済み（所見は全て裏づけで棄却）、回帰はフィクスチャ世界を33件に拡張して全件 PASS。

更新記録（2026-12-06・監査ステップ2の鎖 輪3〜4）: 検証器をさらに2本新設し鏡を追加した ── reply_lint.py（F6＋F12、返信契約チェッカー）と proc_check.py（F8、決定ログの完了証拠チェッカー ── F8 は決定ログへの着地として縮小を宣言済み）。check_mirrors に両者のフェンス項目を追加し、鏡を v007 に同期。変更は /interrogate 第6ラウンドで攻撃済み（回帰なし。既存の限界1件 ── ローカル読み取りのエンコーディング依存 ── を宣言し、修正は次回変更と束ねる）。回帰はフィクスチャ世界を35件に拡張して全件 PASS。

更新記録（2026-12-06 夜・proc_check 修正監査の完走）: proc_check.py は鎖の終了時照合で自身に所見3件を出し、修正は /interrogate 全23ラウンドを受けて production-safe となった（フィクスチャ 4→88件）。鏡 proc-check.md を v002 に同期し、監査報告を pstack-lane の artifacts に保存した（interrogate-proc-check-fix_2026-12-06）。

更新記録（2026-12-04・リハーサル gap G4 の閉鎖）：移植レジストリの箇条書き列挙を38本全てに揃えた（従来は最初の22本までで、全体像は保存物表との突合せが必要だった）。

更新記録（2026-12-04・リハーサル gap G1 の閉鎖）：鏡のない原文移植12本の出典URLを移植レジストリへ集約した。復元時に同型の鏡からの類推なしで原本へ辿れる。

更新記録（2026-12-04・F4 残り＋第6ラウンド）：bundle_lint に検査5（バイナリ混入 ── 制御バイト検査）を追加し、第6ラウンド /interrogate を実施した。所見5件のうち PGM の false PASS と宣言文の化石化、CRLF の診断を修正し、免疫記録は 37 束＋b1〜b5 となった。あわせて house_lint に履歴モード（F14 ── 仕様003の履歴監査）を追加した（house_lint 自体は鏡を持たない）。

## ベースライン固定点（差分の物差し）

- 移植38本の基準: 22本は上流 pstack **v0.15.48**、上流コミット **9e278fe**（cursor/plugins、2026-11-24 時点）。2026-12-01 に追加した16本（プレイブック4: bug-fix／multi-phase-plan／prototype／pause-safely、原則12: subtract-before-you-add／make-operations-idempotent／foundational-thinking／model-the-domain／redesign-from-first-principles／outcome-oriented-execution／boundary-discipline／experience-first／exhaust-the-design-space／test-behavior-not-implementation／type-system-discipline／migrate-callers-then-delete-legacy-apis）の基準は **v0.15.49** の main 原文。
- 基準スナップショットの所在: Muse 内 `~/workspace/pstack-port/upstream/`（全48ファイル: 移植対象の原文、原則24本の原文、ガイド01〜10、README、claude-code ハーネス文書ほか）。本文は複製しない ── 上流の当該コミットから再取得できる。ファイルが増減したら、この固定点の記録を更新すること。
- ウォッチは上流の前進を毎日検知する。前進したら、移植分の本文が変わった時だけ差分を報告する（方針は移行記録 第6層）。

## 復旧シード（2026-12-01 時点 ── リセット復旧のための最小状態）

状態の本命は各所有者（ウォッチは goal の hidden_files/state.md、スキル実物は custom-skills、対応表は ~/AGENTS.md）が持つ。ここは、ローカルが失われた時に「どこまで進んでいたか」を再開するための最小シードであり、**復旧時は必ず上流・原典と照合してから使う**こと（日付つきの写しであり、化石化を避けるため現行の主張には使わない）。

- ウォッチ: cron `poteto-pstack-daily`、毎日 **18:00 JST**、配信先は pstack LANE の部屋（chat_id f678e707-8b1f-4986-8998-d2c34470a753）。形式は2表（新規ポスト／pstack 変化）＋解釈一行＋未確認。
- 上流の現在: pstack **v0.15.49**（2026-11-29、commit 4d5593e、/statechart に Lean 4）。移植22本に差分なし。2026-12-01 にプレイブック4本と原則12本を追加移植し、計38本。原則は全24本が完結した。
- 既読の到達点: @poteto のポストは 2127183911050690606（2026-11-30 08:32 JST、「empirical(ly)」のチートコード）まで報告済み。長く未確認だった /no-comments 引用ポスト 2123898792487576021 は 2026-11-30 に直接読取で確定済み。
- PR 数の扱い: 動詞・期間・分母を必ず添える（結論: 2,000→3,000→4,000 は成長線。詳細は移行記録 第14層）。
- レンダラ: 素の Playwright chromium が `~/workspace/tools/renderer-venv` で稼働。再建は `python3 -m venv ~/workspace/tools/renderer-venv && ~/workspace/tools/renderer-venv/bin/pip install playwright && ~/workspace/tools/renderer-venv/bin/python -m playwright install --only-shell chromium`。確認は `~/workspace/tools/renderer_smoke.py`（無ければ AGENTS.md の手順から再作成）。製品専用の /opt/meta-chromium/chrome は使わない（ポリシーの gate で起動しない ── B0 の根本原因）。
- 住所: Muse 原本は `ai/agents/muse/`（2026-11-30 移行）。旧住所 agents/muse/ はスタブで、削除予定。参照は新住所で書く。


更新記録（2026-12-08・/interrogate 移植）: スキル /interrogate を移植した（39本目、上流 v0.15.51）。Next Graph の単位として封で実行し、stop1 の判断（arena／in-your-own-words の読み ── Decision-pstack-20261208-1、All Yes）を経て頭注に読みを確定。本文は原文のまま、鏡 interrogate.md v001 を新設。登録は2面 ── skill_lint の REGISTRY へ追加（分類は VERBATIM ── 頭注の読みは correct の先例どおり分類を変えない。監査で ADAPTED の本文検査素通りと docstring の化石化を検出し、分類の訂正・文言の精密化と併せて修正、/interrogate 2ラウンドで確認）と、check_mirrors の pairs へ追加（鏡 check-mirrors.md を v008 に同期。監査でフィクスチャ世界の未拡張を検出して修正、回帰 37 PASS）。あわせて pstack LANE の家の憲章へ設計ペルソナ（最も野心的な Graph Engineering の天才的設計者）の常設を反映した（house README v009）。

更新記録（2026-12-08・判断表 Decision-pstack-20261208-3 の実行）: (行1) /no-prose を棚卸しに登録し評価した（上記の表）。(行2) rule-table の鏡を v004 へ同期 ── 第9類「ギア選択の漂移」を含む現行10行相当（データ9類＋見出し）に一致し、check_mirrors の残存 DRIFT は解消する。(行3) 日次ウォッチ cron の基線を39本へ更新し（step 4 に pstack_interrogate を追加）、step 5 の報告語彙をチェッカーの実出力（DRIFT／MISSING／UNCOVERED／UNREGISTERED／UNKNOWN）に整合させた。反映は file → live cron → 鏡（watch-cron.md v010）の順。あわせて、live cron だけに在った種別札の段落（2026-12-07 追加）を正本ファイルへ取り込んだ。(行4) skill.yaml 7本（bug_fix／multi_phase_plan／pause_safely／prototype／experience_first／test_behavior_not_implementation／type_system_discipline）の description を引用符で括り strict YAML 化した ── ローカルのみの修正（鏡は SKILL.md のみを持つ）で、skill_lint の NOTE は 7 → 0 になった。

更新記録（2026-12-08・判断表 Decision-pstack-20261208-4 の実行）: /no-prose を移植した（40本目、pstack_no_prose、上流 v0.15.51、本文は原文のまま VERBATIM）。skill_lint と check_mirrors へ登録し、変更した検証器には /interrogate を実施した ── skill_lint は27ラウンドの攻撃と修正を経て収束（name 照合の parser 化、重複キー拒否、ヘッダ照合の blockquote 絞り込みと fence／コメントの意味論、RESULT／NOTE の正直化。残差は docstring に宣言）。鏡は no-prose.md v001、check-mirrors.md v009、skill-lint.md v003。監査の記録は家の外（Codex 実行ディレクトリ）に残る。なお日次ウォッチ cron の基線表記（39本）は次の更新で40本へ揃える。

訂正（2026-12-08、同日）: 上記の束（v036）で check-mirrors.md v009 と skill-lint.md v003 のスクリプト fence の閉じが3連バッククォートになっており、check_mirrors が両鏡を UNKNOWN（unterminated）と判定した。読み戻し照合で発見し、4連バッククォートの正しい形で v010／v004 として再送する。台帳は v037。

更新記録（2026-12-08・Grok LANE からの直接処理第1号、範囲つき常設権限）: no-prose の Eval プレイブックへのリンク整合を修正した。鏡 v002 がリンク先を repo 内の eval.md に揃えたのに対し、ローカル側は配置で解決する形を pstack LANE の陰性判断で決定 ── 本文の href を ../pstack_playbook_eval/SKILL.md とし、頭注に「リンク1点のみ適応」と repo 側での読みを明記した。これに伴い skill_lint の分類は VERBATIM から ADAPTED へ変更（本文が原文と1行だけ異なるため。移植時の照合では原文26行中、欠けはそのリンク行のみで差は href のみ）。skill_lint の docstring の ADAPTED 定義も一般化した。変更した検証器への /interrogate は発見なし（攻撃側が照合証拠を独立に再現）。鏡は no-prose.md v003、skill-lint.md v005。

更新記録（2026-12-08・/in-your-own-words 移植、Decision-tower-20261208-1 行3）: スキル /in-your-own-words を移植した（41本目、上流 v0.15.51、本文は原文の一文のまま VERBATIM、頭注に家の「言語化」との接続を Decision-pstack-20261208-1 行2 の確定済みの読みで記した）。Next Loop の単位として封で実行。登録に伴う /interrogate は2ラウンド ── Source のホスト照合（github.com／cursor/plugins 配下であること）と、帰属行の前段にある否定語の guard を skill_lint に追加し、cmtest に当該項目の MISSING／DRIFT の対象ケース（G1／G2）を追加した。残差として宣言: 本文の line-presence（追加行は検出しない）、帰属の否定文法のうち帰属より後方・別行・言い換えの否定は guard の外（帰属行全体の走査は、正当な後続文に not を含む既存ヘッダ13件を誤って落とすため採用しない）。鏡は in-your-own-words.md v001、check-mirrors.md v011、skill-lint.md v006。

更新記録（2026-12-08・runtime 鏡の check_mirrors 登録、Decision-tower-20261208-4 行3）: TOWER が新設した runtime-mirror の鏡3点（agents-conventions.md／proactive-practices.md／soul-persona.md）を check_mirrors の照合対象に登録した。節単位の照合（block／extract の2モード ── 台帳が宣言する範囲どおり）、runtime 側の取得ベースと、runtime-mirror README の「鏡の一覧」への網羅性突合を新設。登録に伴う /interrogate は4ラウンド ── 見出し・箇条書き・表行の Markdown 文法の端々（インデントしたコードの見出し擬態、タブ区切り、閉じハッシュ、フェンスの左右対称ほか）を修正し、extract の完全性は台帳の行為として宣言に残した。鏡は check-mirrors.md v012。

更新記録（2026-12-09・no-prose の Eval リンク修正、Chief Bot のメールへの対応）: 鏡 no-prose.md v003 の本文リンク ../pstack_playbook_eval/SKILL.md が repo 内で解決せず、repo のリンク検査（check-markdown-links）が赤になっていた。pstack LANE の判断で両ファイルを eval.md（棚の Eval プレイブック鏡）へ統一し、頭注に「棚の鏡 eval.md を指す。ローカルでは pstack_playbook_eval 移植として読む」と明記した。skill_lint の docstring の ADAPTED 定義も新リンク形に合わせ、/interrogate は発見なし（攻撃側が照合を独立に再現し、ADAPTED 分類の維持を確認）。鏡は no-prose.md v004、skill-lint.md v007。

更新記録（2026-12-11・鏡の同期2件、Decision-pstack-20261211-1 行1・行2）: (行2) bundle-lint.md を v012 へ同期 ── Skill LANE の Case 008（2026-12-08）で local の bundle_lint.py に skills ゾーンが加わり先行していた DRIFT を解消した。あわせて、この台帳の当該行に残っていた「検査4点」の化石化を「検査5点＋skills ゾーン」へ訂正した。(行1) 同じ束で runtime-mirror の agents-conventions.md も v003 へ同期した（原本 Conventions への長文作法＋境界4,000文字の追加を反映。あちらの台帳は runtime-mirror README）。両件とも本来の席（Skill LANE／TOWER）を越えた実行で、YusukeJP の判断表による。

更新記録（2026-12-15・スキル作成パックの新設、Decision-pstack-20261215-1）: 家のスキル「pstack スキル作成パック」を新設した（実体は custom-skills と repo の skills 棚 ── 索引型で、原本のコピーは持たない）。skill_lint の REGISTRY に ORIGINAL として登録し、RESULT 行・docstring の分類記述を実態へ合わせた ── 変更した検証器への /interrogate は1ラウンド、所見は文言の精度2件（いずれも修正済み）で verdict は SAFE TO SHIP。鏡は skill-lint.md v008。あわせて日次ウォッチ cron の step 4 にパック関係分の旗を追加し、鏡 watch-cron.md を v014 へ同期した（schedule の記載 18:00 → 16:45 の訂正を含む）。

更新記録（2026-12-26・判断表 Decision-pstack-20261226-1 行1・行4）: (行1) rule-table の鏡を v006 へ同期 ── 第10類「コピー可能テキストの埋没」（2026-12-15 追加）を含む現行11行に一致し、残存 DRIFT は解消する。(行4) check_mirrors のローカル読み3箇所に UTF-8 を明示し、標準出力も UTF-8 へ再構成した（ロケール依存の排除）── /interrogate 2ラウンドで、読み側の修正が出力側の UnicodeEncodeError を到達可能にした所見と、docstring の DRIFT 主張の過大さを修正・宣言した。鏡は check-mirrors.md v013。あわせて本束の改訂ファイルは EOF 表記を版なし形へ移した（2026-12-21 の作法）。

更新記録（2026-12-29）：移植本数が変わっても pstack LANE の入口から同じ節を参照できるよう、移植レジストリに固定アンカーを追加した。Codex Bot の下書き提案（マージは人間の判断待ち）

EOF::PSTACK_BACKUP_README

