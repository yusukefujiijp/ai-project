---
title: "エージェント向けテキスト監査 ステップ1"
version: v001
canonical_path: ai/agents/muse/tower/lane/pstack-lane/artifacts/agent-text-audit-step1_2026-12-04.md
role: audit report (Lauren Tan /no-prose step 1)
status: preserved edition (2026-12-04)
created: 2026-12-04
updated: 2026-12-04
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_LANE_ARTIFACTS_AUDIT_STEP1::v001
---

# エージェント向けテキスト監査 ── ステップ1：棚卸しと3分類

- 実施: 2026-12-04（pstack LANE）／原案: Lauren Tan (@poteto) の監査プロンプト
- 対象: `ai/agents/muse/` の全 Markdown 文書（82件）、移植スキル38件の SKILL.md、`~/AGENTS.md` ── **計121文書・688,439 bytes**
- 分類: A＝コード／構造／他文書の言い換え（複製を含む）／ B＝機械的に強制可能（済＝既存の機構あり、未＝なし）／ C＝判断を要し削減不能 ／ 記録＝時点つき記録・履歴（指示テキストではない）／ 装丁＝front matter
- 方法: 節（見出し／段落ブロック）単位で全節を分類し、バイト数を節サイズで集計。分類の被覆は全節で照合済み（91文書・分類済み 518,409 bytes＋装丁 27,871＋端数 598＝546,878 が文書実バイトと一致）。鏡30件（141,561 bytes）は本命の複製として一括 A に分類した
- **範囲外（宣言）**: HTML 成果物33件（約48.5MB ── 上演物であり指示テキストではない）、JSONL／JSON データ4件（110,813 bytes ── 構造化データ）、avatar.webp（357,924 bytes ── 画像）
- 本書はステップ1のみ。削除・変換（ステップ2）・アブレーション（ステップ3）・削除の実施（ステップ4）は含まない

## 総計

| 分類 | bytes | 全体比 |
|---|---:|---:|
| A 言い換え・複製 | 218,665 | 31.8% |
| うち鏡（復元用の意図的複製） | 141,561 | 20.6% |
| B 機械的に強制可能・済 | 10,849 | 1.6% |
| B 機械的に強制可能・未 | 25,272 | 3.7% |
| C 判断（削減不能） | 128,181 | 18.6% |
| 記録 | 277,003 | 40.2% |
| 装丁（front matter） | 27,871 | 4.0% |
| 端数（節分割の丸め） | 598 | 0.1% |
| **合計** | **688,439** | 100% |

指示テキストだけ（記録・装丁・鏡を除く 241,406 bytes）に限ると ── **C 判断 53.1% ／ A 言い換え 31.9% ／ B 機械的強制可能 15.0%（うち70%は未機械化）**。

## 文書別 ── 家の核

| 文書 | bytes | A | B済 | B未 | C | 記録 |
|---|---:|---:|---:|---:|---:|---:|
| ai/agents/muse/HARNESS.md | 20,203 | 1,898 | 1,206 | 0 | 12,158 | 4,092 |
| ai/agents/muse/CONTROL.md | 16,526 | 4,439 | 0 | 0 | 4,453 | 6,777 |
| ai/agents/muse/DESIGN-LAW.md | 12,169 | 313 | 0 | 3,551 | 8,297 | 0 |
| ai/agents/muse/README.md | 10,353 | 3,486 | 0 | 964 | 583 | 4,588 |
| ai/agents/muse/CONCEPT.md | 8,129 | 52 | 0 | 0 | 7,611 | 0 |
| ~/AGENTS.md | 6,248 | 423 | 0 | 2,284 | 3,539 | 0 |
| ai/agents/muse/GOAL.md | 5,980 | 1,075 | 0 | 0 | 3,491 | 888 |
| ai/agents/muse/IDENTITY.md | 5,231 | 181 | 0 | 217 | 4,443 | 0 |

## 文書別 ── TOWER・LANE 系

| 文書 | bytes | A | B済 | B未 | C | 記録 |
|---|---:|---:|---:|---:|---:|---:|
| ai/agents/muse/tower/lane/pstack-lane/migration_2026-11-27.md | 68,339 | 0 | 0 | 0 | 0 | 67,640 |
| ai/agents/muse/tower/lane/github-lane/diagnoses/002_post-bundle-rescan.md | 10,108 | 0 | 0 | 0 | 2,317 | 7,154 |
| ai/agents/muse/tower/lane/skill-lane/cases/004_skills-living-reference-audit.md | 9,990 | 0 | 0 | 0 | 0 | 9,035 |
| ai/agents/muse/tower/lane/skill-lane/README.md | 9,505 | 3,359 | 0 | 0 | 1,863 | 3,312 |
| ai/agents/muse/tower/lane/github-lane/README.md | 9,096 | 5,146 | 0 | 0 | 1,964 | 1,300 |
| ai/agents/muse/tower/lane/github-lane/diagnoses/001_initial-composition-inventory.md | 8,584 | 1,032 | 0 | 0 | 932 | 6,017 |
| ai/agents/muse/tower/lane/skill-lane/cases/002_canon-defects-repair.md | 7,908 | 0 | 0 | 0 | 2,632 | 4,653 |
| ai/agents/muse/tower/lane/github-lane/standards/001_every-folder-readme.md | 6,187 | 0 | 1,293 | 909 | 1,436 | 1,782 |
| ai/agents/muse/tower/lane/skill-lane/cases/003_question-count-fossil.md | 5,991 | 0 | 0 | 0 | 1,543 | 3,803 |
| ai/agents/muse/tower/lane/pstack-lane/README.md | 5,015 | 2,836 | 0 | 0 | 1,595 | 0 |
| ai/agents/muse/tower/lane/skill-lane/cases/005_case004-count-correction.md | 4,769 | 0 | 0 | 0 | 1,223 | 2,914 |
| ai/agents/muse/tower/lane/skill-lane/cases/001_yomiyasu-living-reference.md | 4,317 | 0 | 0 | 0 | 1,189 | 2,543 |
| ai/agents/muse/tower/lane/README.md | 3,985 | 2,314 | 0 | 0 | 0 | 1,057 |
| ai/agents/muse/tower/lane/github-lane/standards/002_charter-inside-readme.md | 3,815 | 0 | 1,105 | 0 | 1,489 | 570 |
| ai/agents/muse/tower/lane/github-lane/standards/003_one-bundle-one-recognition.md | 2,732 | 0 | 0 | 1,290 | 422 | 414 |
| ai/agents/muse/tower/lane/skill-lane/cases/README.md | 2,077 | 1,514 | 0 | 0 | 0 | 0 |
| ai/agents/muse/tower/lane/github-lane/diagnoses/README.md | 2,037 | 1,460 | 0 | 0 | 0 | 0 |
| ai/agents/muse/tower/lane/github-lane/standards/README.md | 1,795 | 1,343 | 0 | 0 | 0 | 0 |
| ai/agents/muse/tower/README.md | 1,567 | 745 | 0 | 0 | 0 | 379 |

## 文書別 ── 成果物・参照系

| 文書 | bytes | A | B済 | B未 | C | 記録 |
|---|---:|---:|---:|---:|---:|---:|
| ai/agents/muse/artifacts/herd-cards/README.md | 38,078 | 2,241 | 1,610 | 0 | 0 | 34,221 |
| ai/agents/muse/artifacts/herd-cards/judgment-tasks.md | 18,865 | 878 | 0 | 0 | 16,369 | 1,604 |
| ai/agents/muse/artifacts/report/2026-11-07-1127_report-002_ark-project-topology.md | 13,309 | 0 | 0 | 0 | 0 | 12,703 |
| ai/agents/muse/artifacts/report/README.md | 12,308 | 4,042 | 0 | 1,239 | 0 | 6,217 |
| ai/agents/muse/artifacts/herd-cards/experiments/experiment-deck-v001-bottleneck-map.md | 9,643 | 0 | 0 | 0 | 550 | 9,081 |
| ai/agents/muse/artifacts/report/2026-11-07-1431_report-004_neighbors-and-periphery.md | 9,337 | 0 | 0 | 0 | 0 | 8,746 |
| ai/agents/muse/artifacts/report/2026-10-25-0728_report-001_ark-core-understanding.md | 9,165 | 0 | 0 | 0 | 0 | 8,613 |
| ai/agents/muse/artifacts/report/2026-11-07-1418_report-003_change-history-and-tools.md | 9,038 | 0 | 0 | 0 | 0 | 8,430 |
| ai/agents/muse/artifacts/report/2026-11-07-1700_report-007_two-walkings.md | 8,965 | 0 | 0 | 0 | 0 | 8,302 |
| ai/agents/muse/artifacts/report/2026-11-07-1755_report-010_center-reading-saved-dream.md | 8,950 | 0 | 0 | 0 | 0 | 8,252 |
| ai/agents/muse/artifacts/report/2026-11-07-1504_report-006_living-review-genealogy.md | 7,487 | 0 | 0 | 0 | 0 | 6,804 |
| ai/agents/muse/artifacts/report/2026-11-07-1445_report-005_mechanism-and-craft.md | 7,481 | 0 | 0 | 0 | 0 | 6,790 |
| ai/agents/muse/artifacts/report/2026-11-07-1822_report-011_silence-reading.md | 6,666 | 0 | 0 | 0 | 0 | 5,971 |
| ai/agents/muse/artifacts/herd-cards/render-check-report_v001.md | 6,426 | 0 | 0 | 0 | 0 | 6,421 |
| ai/agents/muse/artifacts/report/2026-11-07-1739_report-009_verification-reading.md | 6,065 | 0 | 0 | 0 | 0 | 5,364 |
| ai/agents/muse/artifacts/report/2026-11-07-1706_report-008_implementation-reading.md | 5,903 | 0 | 0 | 0 | 0 | 5,241 |
| ai/agents/muse/references/README.md | 5,546 | 2,393 | 0 | 636 | 479 | 1,558 |
| ai/agents/muse/references/lessons/README.md | 2,959 | 565 | 0 | 1,539 | 249 | 207 |
| ai/agents/muse/references/success-cases/README.md | 2,944 | 520 | 0 | 1,358 | 412 | 219 |
| ai/agents/muse/references/feedback/README.md | 2,835 | 431 | 0 | 1,447 | 343 | 209 |
| ai/agents/muse/artifacts/herd-cards/experiments/experiment-design-principles.md | 2,791 | 0 | 0 | 518 | 2,268 | 0 |
| ai/agents/muse/artifacts/herd-cards/brushup/README.md | 2,283 | 1,776 | 0 | 0 | 0 | 0 |
| ai/agents/muse/artifacts/herd-cards/experiments/README.md | 1,965 | 1,218 | 0 | 0 | 0 | 217 |
| ai/agents/muse/artifacts/README.md | 1,412 | 989 | 0 | 0 | 0 | 0 |
| ai/agents/muse/assets/README.md | 968 | 556 | 0 | 0 | 0 | 0 |

## 文書別 ── pstack-backup

| 文書 | bytes | A | B済 | B未 | C | 記録 |
|---|---:|---:|---:|---:|---:|---:|
| ai/agents/muse/pstack-backup/README.md | 13,294 | 465 | 5,378 | 1,251 | 2,711 | 2,915 |
| ai/agents/muse/pstack-backup/check-mirrors.md（鏡） | 29,035 | 29,035 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/bundle-lint.md（鏡） | 25,571 | 25,571 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/poteto-mode.md（鏡） | 13,628 | 13,628 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/watch-cron.md（鏡） | 5,443 | 5,443 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/figure-it-out.md（鏡） | 5,192 | 5,192 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/muse-adapter.md（鏡） | 4,855 | 4,855 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/eval.md（鏡） | 4,098 | 4,098 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/rule-table.md（鏡） | 3,986 | 3,986 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/bug-fix.md（鏡） | 3,946 | 3,946 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/prototype.md（鏡） | 3,587 | 3,587 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/correct.md（鏡） | 3,421 | 3,421 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/session-pickup.md（鏡） | 3,031 | 3,031 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/pause-safely.md（鏡） | 2,785 | 2,785 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/never-block-on-the-human.md（鏡） | 2,481 | 2,481 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/test-behavior-not-implementation.md（鏡） | 2,371 | 2,371 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/experience-first.md（鏡） | 2,199 | 2,199 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/outcome-oriented-execution.md（鏡） | 2,121 | 2,121 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/investigation.md（鏡） | 2,120 | 2,120 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/authoring-a-skill.md（鏡） | 2,118 | 2,118 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/explain-the-number.md（鏡） | 2,068 | 2,068 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/type-system-discipline.md（鏡） | 1,980 | 1,980 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/model-the-domain.md（鏡） | 1,917 | 1,917 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/make-operations-idempotent.md（鏡） | 1,897 | 1,897 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/boundary-discipline.md（鏡） | 1,805 | 1,805 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/migrate-callers-then-delete-legacy-apis.md（鏡） | 1,761 | 1,761 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/redesign-from-first-principles.md（鏡） | 1,740 | 1,740 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/subtract-before-you-add.md（鏡） | 1,720 | 1,720 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/renderer-smoke.md（鏡） | 1,706 | 1,706 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/foundational-thinking.md（鏡） | 1,610 | 1,610 | 0 | 0 | 0 | 0 |
| ai/agents/muse/pstack-backup/exhaust-the-design-space.md（鏡） | 1,369 | 1,369 | 0 | 0 | 0 | 0 |

## 文書別 ── 移植スキル（ローカル）

| 文書 | bytes | A | B済 | B未 | C | 記録 |
|---|---:|---:|---:|---:|---:|---:|
| custom-skills/pstack_poteto_mode/SKILL.md | 13,184 | 10,717 | 0 | 0 | 2,460 | 0 |
| custom-skills/pstack_figure_it_out/SKILL.md | 4,747 | 1,270 | 0 | 1,047 | 2,424 | 0 |
| custom-skills/pstack_muse_adapter/SKILL.md | 4,432 | 4,427 | 0 | 0 | 0 | 0 |
| custom-skills/pstack_playbook_eval/SKILL.md | 3,680 | 1,034 | 0 | 949 | 1,682 | 0 |
| custom-skills/pstack_playbook_bug_fix/SKILL.md | 3,499 | 1,161 | 0 | 112 | 2,215 | 0 |
| custom-skills/pstack_playbook_prototype/SKILL.md | 3,130 | 980 | 0 | 234 | 1,905 | 0 |
| custom-skills/pstack_correct/SKILL.md | 3,006 | 0 | 257 | 449 | 2,296 | 0 |
| custom-skills/pstack_playbook_session_pickup/SKILL.md | 2,563 | 824 | 0 | 130 | 1,600 | 0 |
| custom-skills/pstack_playbook_multi_phase_plan/SKILL.md | 2,401 | 892 | 0 | 111 | 1,389 | 0 |
| custom-skills/pstack_playbook_pause_safely/SKILL.md | 2,313 | 1,192 | 0 | 1,112 | 0 | 0 |
| custom-skills/pstack_principle_never_block_on_the_human/SKILL.md | 1,981 | 415 | 0 | 0 | 1,557 | 0 |
| custom-skills/pstack_principle_test_behavior_not_implementation/SKILL.md | 1,859 | 775 | 0 | 0 | 1,073 | 0 |
| custom-skills/pstack_principle_experience_first/SKILL.md | 1,741 | 956 | 0 | 0 | 774 | 0 |
| custom-skills/pstack_playbook_investigation/SKILL.md | 1,657 | 752 | 0 | 262 | 630 | 0 |
| custom-skills/pstack_playbook_authoring_a_skill/SKILL.md | 1,635 | 836 | 0 | 345 | 443 | 0 |
| custom-skills/pstack_principle_outcome_oriented_execution/SKILL.md | 1,624 | 861 | 0 | 0 | 752 | 0 |
| custom-skills/pstack_principle_explain_the_number/SKILL.md | 1,591 | 982 | 0 | 0 | 602 | 0 |
| custom-skills/pstack_reframe/SKILL.md | 1,509 | 429 | 0 | 102 | 967 | 0 |
| custom-skills/pstack_principle_type_system_discipline/SKILL.md | 1,502 | 911 | 0 | 492 | 90 | 0 |
| custom-skills/pstack_principle_model_the_domain/SKILL.md | 1,440 | 0 | 0 | 0 | 1,440 | 0 |
| custom-skills/pstack_principle_make_operations_idempotent/SKILL.md | 1,394 | 0 | 0 | 1,394 | 0 | 0 |
| custom-skills/pstack_principle_boundary_discipline/SKILL.md | 1,342 | 0 | 0 | 0 | 1,342 | 0 |
| custom-skills/pstack_principle_build_the_lever/SKILL.md | 1,330 | 0 | 0 | 1,330 | 0 | 0 |
| custom-skills/pstack_principle_fix_root_causes/SKILL.md | 1,263 | 0 | 0 | 0 | 1,263 | 0 |
| custom-skills/pstack_principle_redesign_from_first_principles/SKILL.md | 1,244 | 0 | 0 | 0 | 1,244 | 0 |
| custom-skills/pstack_principle_subtract_before_you_add/SKILL.md | 1,230 | 0 | 0 | 0 | 1,230 | 0 |
| custom-skills/pstack_principle_migrate_callers_then_delete_legacy_apis/SKILL.md | 1,224 | 0 | 0 | 0 | 1,224 | 0 |
| custom-skills/pstack_principle_minimize_reader_load/SKILL.md | 1,212 | 0 | 0 | 0 | 1,212 | 0 |
| custom-skills/pstack_principle_separate_before_serializing_shared_state/SKILL.md | 1,175 | 0 | 0 | 0 | 1,175 | 0 |
| custom-skills/pstack_principle_attack_the_premise/SKILL.md | 1,164 | 0 | 0 | 0 | 1,164 | 0 |
| custom-skills/pstack_principle_foundational_thinking/SKILL.md | 1,118 | 0 | 0 | 0 | 1,118 | 0 |
| custom-skills/pstack_principle_sequence_verifiable_units/SKILL.md | 1,096 | 0 | 0 | 0 | 1,096 | 0 |
| custom-skills/pstack_sharpen/SKILL.md | 1,086 | 0 | 0 | 0 | 1,086 | 0 |
| custom-skills/pstack_principle_prove_it_works/SKILL.md | 970 | 0 | 0 | 0 | 970 | 0 |
| custom-skills/pstack_principle_exhaust_the_design_space/SKILL.md | 893 | 0 | 0 | 0 | 893 | 0 |
| custom-skills/pstack_principle_guard_the_context_window/SKILL.md | 774 | 0 | 0 | 0 | 774 | 0 |
| custom-skills/pstack_principle_encode_lessons_in_structure/SKILL.md | 773 | 0 | 0 | 0 | 773 | 0 |
| custom-skills/pstack_principle_laziness_protocol/SKILL.md | 757 | 0 | 0 | 0 | 757 | 0 |

## 所見

1. **最大の分類は「記録」（40.2%）** ── 移行記録（68KB）・Report 001–011・ケースファイル群。家は指示の家である前に、履歴の家である。これは Lauren の分類では指示テキストの外側にあり、削減の問い自体が違う（証跡としての価値）。
2. **B済は全体の1.6%しかない** ── 機械化済みの核は bundle_lint／check_mirrors／next_version と群れのゲートに限られる。2026-12-01 の dune 抽出時の自己診断（決定層が薄い）と一致する。
3. **B未（25,272 bytes）の所在** ── 家の核（HARNESS／CONTROL の規則群 4,732）、成果物系（JSONL 契約・命名・Report 作法 6,737）、原則3件の一部（3,216）、プレイブックの手順（3,255）、再建手順（917）など。ステップ2の変換候補はここから取るのが筋。
4. **A の固まり（鏡を除く）** ── ルーターの索引節（原則・プレイブック・ルーティング先の要約 約9.5KB）、アダプタのプラットフォーム事実（約4KB）、家の核の文書間重複（11,444）。索引は「原本へ参照せよ」という我々自身の原則からすると、要約を削ってポインタ化する候補。
5. **C が指示テキストの過半（53.1%）** ── 原則24件の本体、家の憲章・設計法・封の規律。彼女の分類でも「削減不能な判断」が残る設計であり、我々の家ではその核が厚い ── これは欠陥ではなく構成の事実として記録する。

EOF::AGENT_TEXT_AUDIT_STEP1::v001

EOF::PSTACK_LANE_ARTIFACTS_AUDIT_STEP1::v001
