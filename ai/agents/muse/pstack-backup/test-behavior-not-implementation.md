---
title: pstack 原則 test-behavior-not-implementation Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/test-behavior-not-implementation.md
role: 注記つき原則の鏡。本命は Muse 内 custom-skills/pstack_principle_test_behavior_not_implementation/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_TEST_BEHAVIOR::v001
---

# Test Behavior, Not Implementation

> Muse port of pstack `principle-test-behavior-not-implementation` (upstream v0.15.49, ported 2026-12-01).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-test-behavior-not-implementation/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. No environment-forced adaptations: the upstream text names no Cursor-only tools. Local resonance: our verification scripts are this principle's home ground — the mirror check asserts an observable claim (mirror equals original) and survives internal changes, while the herd deck's harness checks that passed as the device behavior failed were implementation-pinned assertions, the counterexample this principle names.

A test is a claim about what users of the code can observe through its interface: return values, errors, state they can read back, and effects on outside systems. Private helpers, internal call order, and intermediate data are implementation.

Judge each test against two imagined edits:

- **Break the behavior** (a wrong value, a skipped or doubled effect). If the test still passes, it proves nothing. The usual causes are a loose assertion, an expected value computed by the code under test, and an assertion on data the test built itself.
- **Change the internals** and keep every observable result. If the test fails, it is pinned to the implementation.

Keep a test that catches the first edit and survives the second. Rewrite or delete the rest. Drive the code through its public interface with a concrete input, and derive the expected value from the requirement. What an external service receives is behavior. A call to an internal helper is not. Pair "this never happens" with a case where it does happen. Assert the error type that callers branch on, not the message.

EOF::PSTACK_BACKUP_TEST_BEHAVIOR::v001
