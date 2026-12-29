---
title: pstack playbook multi-phase-plan Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/multi-phase-plan.md
role: 適応ヘッダつきプレイブックの鏡。本命は Muse 内 custom-skills/pstack_playbook_multi_phase_plan/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_MULTI_PHASE_PLAN::v001
---

# Multi-Phase Plan (playbook)

> Muse port of the pstack playbook `multi-phase-plan` (upstream v0.15.49, ported 2026-12-01). Upstream this is a playbook inside poteto-mode, not a standalone skill; it is ported here as a skill so Muse can route to it.
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. Adaptation notes: on Muse, a "PR" is one push bundle under this workspace's discipline (Standard 003: one bundle, one recognition), and "the operator's explicit go" is YusukeJP's seal — the plan is presented, never self-executed. Where a unit has no meaningful perf dimension, write the perf box as n/a with the reason rather than inventing a metric. The prototype playbook it routes to in step 2 is ported (`pstack_playbook_prototype`).

**You own the plan, not the code. The plan is a checklist an owner runs box by box and the operator audits from the evidence.** The plan is the deliverable. Do not implement.

1. When the change is one or two files with an obvious approach, skip the plan. Say so and stop.
2. Settle open questions by prototype before you write, per `playbooks/prototype.md`. Ask the operator only about a product or preference call that no run can settle.
3. Write the plan file. Open with what changes, the PR ids in landing order, and the dependency graph, which says which PRs are independent and branch from trunk, which wait for which, and the files each may touch. Then one section per PR. One PR is one change with its own evidence (the **sequence-verifiable-units** principle skill). Each section has checkboxes for what it depends on, the files it edits, the one change it builds, the result you see, and its verification.
4. Tests alone are not sufficient verification. A PR is verified only when its unit, live, and perf boxes are all checked. Each live box drives the real surface with a concrete scenario and a pass predicate. The perf box names the metric, the probe, the trunk baseline measured first, and the number that fails. A PR that changes an interaction waits for the operator's review before merge.
5. Hand back the plan path and stop. Execution starts on the operator's explicit go.

**Reply:** the plan path, the PR ids with their dependencies and the review-gated set, and what stays unproven.

EOF::PSTACK_BACKUP_MULTI_PHASE_PLAN::v001
