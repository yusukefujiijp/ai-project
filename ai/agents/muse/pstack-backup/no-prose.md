---
title: pstack_no_prose スキル（/no-prose 移植）のバックアップ鏡
version: v003
canonical_path: ai/agents/muse/pstack-backup/no-prose.md
role: 移植スキル pstack_no_prose の SKILL.md の鏡。復旧時はこの内容でローカルへ戻す。本命はローカルの custom-skills。
status: backup-mirror
created: 2026-12-08
updated: 2026-12-08
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_NO_PROSE::v003
---

# No prose

> Muse port of pstack `no-prose` (upstream v0.15.51, ported 2026-12-08).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified, except one link: the Eval playbook points at the local port `pstack_playbook_eval` (`../pstack_playbook_eval/SKILL.md`). Upstream the href was `../poteto-mode/playbooks/eval.md`. (In the pstack-backup mirror of this file, that href does not resolve as a relative path; the sibling mirror `eval.md` there is the same playbook.)
> Muse reading of its references: the **principle-encode-lessons-in-structure** skill is ported as pstack_principle_encode_lessons_in_structure, and the Eval playbook of **poteto-mode** is ported as pstack_playbook_eval (updated to upstream v0.15.51) — this port has no unported dependency. In this house the audit it formalizes is already standing practice: on 2026-12-04 the author's own audit prompt ran over the house's documents (inventory and classification, then mechanization of the enforceable claims); this skill is that practice's named, invocable form.
> Apply when the operator asks for a prose audit — "no-prose", "audit the docs", "prune the instructions". Hand-run only — upstream marks it disable-model-invocation.

# No prose

Audit unstructured agent-facing text in scope, replace enforceable rules with executable code, types, lints, or tests, and keep only prose that proves its value under blinded ablation.

Scope defaults to the repository root, or to the directories and files the caller names.

## 1. Inventory and classify

List every unstructured agent-facing file in scope, including `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/**`, `.cursor/skills/**`, and architecture or spec docs. For multi-file audits, record each file's byte size and total bytes before and after edits. Classify each individual claim, not just whole files, into restates code or types, mechanically enforceable, or irreducible judgment call.

## 2. Enforce first and delete dead prose

Apply the **principle-encode-lessons-in-structure** skill before ablating any prose.

1. Delete claims that restate code, types, package scripts, or rules an existing linter or compiler check already enforces.
2. Convert remaining mechanically enforceable claims in scope into types, typed APIs, lints whose error messages name the replacement, or tests. Verify each new check fails on a real violation, then delete the replaced prose completely. Never leave duplicate prose beside the check.
3. Never delete an operational, runtime, or security rule based on a speculative sketch for code you did not inspect or edit. Keep operational, risk, and policy guardrails until real enforcing code exists and passes verification.
4. Shrink always-on root files such as `AGENTS.md` and `CLAUDE.md` to concise survivors that checks cannot catch. Keep task-specific judgment calls in on-demand skills or path-scoped rules instead of moving them into always-on root files.

If zero prose survives Step 2, or if you are reviewing a single short file whose only survivors are concise unencodable operational or policy guardrails, stop here and reply concisely without adding an ablation section or byte-count ceremony. When the caller only asked for an audit and pruned files across multiple docs, close with a brief next-step pointer to Step 3 for the surviving prose instead of padding the reply with an unrun plan.

## 3. Run a blinded ablation eval on surviving prose

Follow the [Eval playbook](../pstack_playbook_eval/SKILL.md) of the **poteto-mode** skill for blinding and grading hygiene whenever surviving prose remains to justify.

1. Pick 1 or 2 representative real tasks from the repository, each with an objective rubric and automated stress or probe tests.
2. Pre-register the prune rule before running any arm. For example, drop the larger text set unless its median beats the smaller set by at least 2 points with no probe regressions.
3. Run 3 fresh isolated replicates per condition on clean commits that differ only in the text under test:
   - Condition A has the full current instructions and skills.
   - Condition B has domain-only instructions.
   - Condition C has minimal root instructions only, with zero skills and zero extra docs.
4. Audit every run's raw transcript for actual file opens and leaks. Distinguish files the agent actually opened from files merely sitting in the system prompt, and flag any cross-condition read of git history, sibling branches, or other runs.
5. Grade blinded diffs and built artifacts only. Strip branch names, commit SHAs, and agent notes before grading. Score with automated probe tests plus a separate judge model from another vendor, counterbalancing order for pairwise comparisons.

## 4. Report, prune by the rule, and encode failures

1. Report the scorecard across Conditions A, B, and C with medians, replicate spreads, probe pass rates, and byte sizes before and after.
2. List every doc and skill that was never opened, every leak or blinding defect found in transcripts or artifacts, and every case where extra text helped or hurt.
3. Delete every doc, rule, or skill that fails the pre-registered prune rule. Never rationalize keeping prose that missed the bar.
4. Convert every recurring failure mode seen across replicates into a test, type, or lint instead of adding new prose.

EOF::PSTACK_BACKUP_NO_PROSE::v003
