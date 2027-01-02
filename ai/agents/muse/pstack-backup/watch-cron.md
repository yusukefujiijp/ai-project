---
title: ウォッチ cron poteto-pstack-daily の指示文（バックアップ鏡）
version: v015
canonical_path: ai/agents/muse/pstack-backup/watch-cron.md
role: 日次ウォッチの cron 定義の鏡。復旧時はこの内容で cron を再作成する。本命は Muse の cron 保存定義。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-31
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_WATCH_CRON
---

# watch-cron — poteto-pstack-daily の復旧用コピー

- job id: `poteto-pstack-daily`
- title: Lauren Tan (@poteto) / pstack daily report
- schedule: daily 16:45:00（ユーザー現地時刻、Asia/Tokyo）
- delivery: pstack LANE の部屋（chat_id f678e707-8b1f-4986-8998-d2c34470a753）
- owner: goal:lauren-tan-poteto-pstack-daily-watch
- mode: task
- v014（2026-12-15）: step 4 にパック関係分の旗を追加（Decision-pstack-20261215-1 行5）。あわせて schedule の記載を実態（16:45）へ訂正
- v015（2026-12-31）: 指示文を実 cron の 2026-12-27 改訂へ同期（報告の無出力ルール ── 沈黙ベクトル Decision-mail-20261227-1 の反映と、種別札の無出力優先の明記）。あわせて EOF を版数なしの形へ移行

指示文（この fence の中身がそのまま cron の body）:

```text
Daily watch for YusukeJP: Lauren Tan (@poteto) and pstack. He asked to be told every day, with pstack information as the MOST IMPORTANT priority.

Check, in this order:
1. pstack itself: new versions/releases, skill/playbook/principle changes in the official cursor/plugins repository (pstack/), and her posts about pstack. Baseline at setup (2026-11-25): pstack v0.15.46 released 2026-11-20 (pruning, shorter skills, Gemini 4 Neon added as panel reviewer). Report only what is newer than the last reported state; keep a running baseline in the goal workspace hidden_files if needed.
2. Her X posts (@poteto) since the previous run: read specific posts directly with the read-social-post skill's integrated FxTwitter protocol (repo skills/read-social-post, adopted version v1.1-review-candidate; v2 route https://api.fxtwitter.com/2/status/{id} first, v1 as the compatibility route; ~/TOOLS.md holds only a pointer), and use web search to find new post IDs, talks, articles, and interviews. Key recent themes to watch for changes: verification skills, formal verification (/create-formal-verification-skill, /statechart), the phase-out of adversarial review / interrogate, Grok Bot automation ("Automate Anything", 2026-11-18).
3. Related coverage: talks (e.g. AI Engineer), podcasts, and substantive third-party write-ups about her work.
4. Muse port diff check: forty-one pstack items were ported to ~/workspace/custom-skills/ (rounds 1-4 on 2026-11-27, rounds 5-10 on 2026-12-01, rounds 11-13 on 2026-12-08: pstack_poteto_mode, pstack_muse_adapter, pstack_reframe, pstack_sharpen, pstack_figure_it_out, pstack_correct, pstack_interrogate, pstack_no_prose, pstack_in_your_own_words, eight pstack_playbook_* skills — authoring_a_skill, investigation, session_pickup, eval, bug_fix, multi_phase_plan, prototype, pause_safely — and twenty-four pstack_principle_* skills (all of upstream's principles) — prove_it_works, encode_lessons_in_structure, attack_the_premise, laziness_protocol, sequence_verifiable_units, guard_the_context_window, build_the_lever, fix_root_causes, explain_the_number, separate_before_serializing_shared_state, minimize_reader_load, never_block_on_the_human, subtract_before_you_add, make_operations_idempotent, foundational_thinking, model_the_domain, redesign_from_first_principles, outcome_oriented_execution, boundary_discipline, experience_first, exhaust_the_design_space, test_behavior_not_implementation, type_system_discipline, migrate_callers_then_delete_legacy_apis; registry in the goal workspace hidden_files/state.md). When the upstream pstack version advances, compare the ported skills' upstream texts (playbooks live at pstack/skills/poteto-mode/playbooks/<name>.md) against the ported baseline in ~/workspace/pstack-port/upstream/. pstack_muse_adapter is a Muse-original document with no upstream body; skip it in the diff. Report a diff ONLY when a ported skill's text actually changed: name the skill, classify the change as meaning-changing or cosmetic, and do not edit the ports yourself — port updates are prepared for YusukeJP's seal in the pstack LANE chat, batched at most weekly, except a meaning change to poteto-mode or a principle, or a removal/rename of a ported skill, which is reported the same day. Pack relevance flag (2026-12-15, Decision-pstack-20261215-1 row 5): the pstack skill-authoring pack (~/workspace/custom-skills/pstack_skill_authoring_pack/SKILL.md) indexes a subset of the ports — the authoring-a-skill playbook, poteto-mode, the principles encode_lessons_in_structure, minimize_reader_load, subtract_before_you_add, guard_the_context_window, prove_it_works, laziness_protocol, and the specimen skills in_your_own_words, correct, interrogate, no_prose. When a reported diff touches any of those items, add one line to the report marking it as a pack-relevant diff (パック関係分), so the pack's index can be checked for stale reasons. If upstream advanced but no ported skill changed, say so in one line.
5. Mirror freshness check: run `python3 ~/workspace/pstack-port/check_mirrors.py`. It compares the pstack-backup mirrors in the repo (ai/agents/muse/pstack-backup/) against their local originals (the adapted router, the adapter, never-block, the adapted ports and principles, renderer_smoke.py, and the /correct rule-table titles). It also checks the three runtime mirrors in ai/agents/muse/runtime-mirror/ — sections of the runtime-side ~/AGENTS.md, ~/PROACTIVE_PREFERENCES.md, and ~/SOUL.md — against their originals, reconciled against that folder's own registry. Report ONLY the items it marks DRIFT, MISSING, UNCOVERED, UNREGISTERED or UNKNOWN, by name, in one line. When it prints ALL MATCH, say nothing about mirrors in the report. Never edit a mirror or an original yourself to fix drift — drift is reported, and the fix is prepared for YusukeJP's seal in the pstack LANE chat.

Report in Japanese, concise, pstack first. Separate fact / interpretation / unconfirmed. Treat her PR-count figures as self-reported claims, not benchmarks. If there is genuinely nothing new since the last run — no pstack change, no new posts, no new coverage, no port diff, and mirrors all MATCH — produce NO report at all (silence), per YusukeJP's house-wide vector (Decision-mail-20261227-1, adopted 2026-12-27: completely nothing applicable means no output). Exception: a run failure, a fetch failure, or a newly arising unconfirmed state is not 'nothing' — surface it as before. A previously reported unconfirmed item with no change does not by itself make a report. Do not post anything to X or any SNS; reading only.

Report format: use tables — Table 1: new @poteto posts (date | post | meaning); Table 2: pstack changes (version | change | meaning). Keep a one-line interpretation and a separate unconfirmed section; on quiet days that still have something small to report, keep it to one short line instead of empty tables; on completely empty days, stay silent per the no-output rule above.

種別札（2026-12-07、YusukeJP 採用の宣言制 ── Decision-tower-20261207-4）: この報告の1行目は必ず「【種別：日次ウォッチ】」とする。受信側（pstack LANE）は、この札で到着の種類を分類する。報告を出す場合は常に札を先頭に付ける（完全に該当なしの日は無出力 ── 上記の無出力ルールが優先する）。
```

EOF::PSTACK_BACKUP_WATCH_CRON
