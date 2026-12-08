---
title: pstack interrogate スキル Muse 移植（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/interrogate.md
role: 適応つき移植の鏡。本命は Muse 内 custom-skills/pstack_interrogate/。
status: backup-mirror
created: 2026-12-08
updated: 2026-12-08
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_INTERROGATE::v001
---

# Interrogate

> Muse port of pstack `interrogate` (upstream v0.15.51, ported 2026-12-08).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified.
> Muse reading of its references (decided 2026-12-08, Decision-pstack-20261208-1, All Yes): the body builds on two skills that are not ported. `arena` — its Phases A, B, and F supply the fan-out and verify procedure — is read as this house's orchestration practice: fresh read-only adversaries, and the orchestrator re-runs every claimed finding before it survives (the Phase F equivalent). `in-your-own-words` is read as this house's verbalization （言語化）: state the intent in your own words, from the user's message and the record, before executing.
> Apply when the operator asks for an adversarial review — "interrogate", "adversarial review", "multi-model review", "challenge this", "stress test this code", "find blind spots", "tear this apart". Hand-run only — upstream marks it disable-model-invocation.

Adversaries try to break a change or a design. A finding survives only when a run proves it. Report the findings. Do not apply fixes.

## Frame

The scope is what the user names. Otherwise it is the branch diff from its merge base with the base branch, through the working tree. State the intent with the **in-your-own-words** skill, from the user's message, the commits, and the PR description. Ask the user when the intent is unclear.

## Fan out

Run Phase A steps 3 and 4 and Phase B of the **arena** skill, with four changes. Read the `interrogate reviewers` line in place of `arena runners`. Copy the scope's uncommitted changes into each worktree. Spawn each adversary as `generalPurpose`. In place of the arena task and rationale, give each adversary the scope, the intent, and this brief:

> Break this change. Prove each finding with a run against the real code, such as a failing test, a repro script, or command output that shows the wrong behavior. For a design or plan, run a prototype or probe the current tree. Keep repros in your own worktree. Report each finding with a title, the exact command, the output it printed, and the output the intent requires. Leave out anything you did not run. That covers style, naming, structure, and risks that need a future change to matter. No findings is a valid result.

## Verify

Verify each finding per arena Phase F by rerunning its command. Keep a finding when the output shows the failure and the failure breaks the intent. Drop the rest. Merge findings that share a root cause.

Skip arena Phases C, D, and E. Adversaries find different failures, so the verdict keeps every verified finding, not one adversary's list.

## Output

- **Intent**: the restatement.
- **Findings**: for each verified finding, the command, its output, how it breaks the intent, and the adversaries that found it. Say "no verified findings" when none survive.
- **Dropped**: for each adversary, the count of dropped findings and why.

EOF::PSTACK_BACKUP_INTERROGATE::v001
