---
title: pstack playbook bug-fix Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/bug-fix.md
role: 適応ヘッダつきプレイブックの鏡。本命は Muse 内 custom-skills/pstack_playbook_bug_fix/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_BUG_FIX::v001
---

# Bug Fix (playbook)

> Muse port of the pstack playbook `bug-fix` (upstream v0.15.49, ported 2026-12-01). Upstream this is a playbook inside poteto-mode, not a standalone skill; it is ported here as a skill so Muse can route to it.
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/bug-fix.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. Adaptation notes: the "control skill" is, on Muse, the surface that matches the bug — the Playwright renderer and smoke test for HTML work, the live browser for web work, the real device report where only the device can judge. Cursor's `/loop` command does not exist on Muse; drive a stubborn hunt with repeated subagent passes instead. The `architect`, `interrogate`, `why`, and `tdd` skills and the Opening a PR playbook are not ported; where the body names them, treat them as upstream references — on Muse the fix lands through this workspace's own discipline (one bundle, YusukeJP's seal, read-back verification), and the configured-model slug names a Muse subagent at the reasoning level the job needs (see the Muse adapter).

**You own this task. Plan, review, verify.** Delegate investigation and the fix to subagents, stay in the lead. Pick each subagent's reasoning level for the job, per the Subagents section.

Be scientific. Every shipped line traces to runtime evidence. Belt-and-suspenders that "might help" is a hypothesis, not a fix. It does not ship. When evidence refutes a hypothesis, revert what it motivated. The smallest change the evidence justifies ships, nothing more.

1. Reproduce it yourself on the matching surface via the control skill (Non-negotiables), even when a debug or instrumentation protocol says to ask the user to reproduce. Ask the user only with a stated, specific reason the control surface cannot reach the target, and only after driving it as far as it goes. If it won't reproduce directly, synthesize the trigger, tighten conditions, or instrument until it fires.
2. Binary-search the cause. Form the candidate hypotheses, then rule them out until one survives. Seed them with a trace of the affected subsystem and the **why** skill for regression history. Each pass, take the split that cuts the most remaining problem space, get runtime evidence, eliminate. When program state is unclear, add instrumentation or logging and read it as the code runs. Don't guess. Drive a long or stubborn hunt with Cursor's `/loop` command. Confirm the surviving *mechanism* with runtime evidence before step 3's `architect` or an `interrogate` fan-out.
3. Plan the fix. If it crosses a function boundary, `architect` first. Delegate implementation to a subagent using your configured bug-fix model (default `claude-opus-5-5-xhigh-fast`) with a specific scope.
4. Verify on the same surface. The original repro now passes. "Inconclusive" or wrong-surface is not a pass. Flag it. Unit tests show branch behavior, not bug absence.
5. Stage the commits so the failing repro lands before the fix in git history. See the **tdd** skill for the failing-test-first cadence when the bug has a cheap local test path. Skip it when the test would be expensive, integration-heavy, or unclear.
   This is the canonical **sequence-verifiable-units** principle skill, the failing test first and the fix on top.
6. Run **Opening a PR**.

**Reply:** what was broken, root cause, fix, how you verified. Paste failing-then-passing repro output verbatim.

EOF::PSTACK_BACKUP_BUG_FIX::v001
