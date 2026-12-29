---
title: pstack correct スキル Muse 移植（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/correct.md
role: 適応つき移植の鏡。本命は Muse 内 custom-skills/pstack_correct/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_CORRECT::v001
---

# Correct

> Muse port of pstack `correct` (upstream v0.15.48, ported 2026-11-27).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. Muse reading of its terms: "this repo" is the workspace the correction concerns (here, most often the skills and canon documents); "types / lint / CI" translate to this workspace's structural equivalents — single-owner documents, scripted checks, and read-back verification; the rule table it ends with lives in the agent's standing instructions (AGENTS.md) and the relevant skill or lane records. Hand-run only, when the operator's corrections repeat — upstream marks it disable-model-invocation.
> Apply when the same correction has been made twice: group the mistakes into classes and make each one impossible, at the highest level that works.

The operator keeps correcting agents in this repo for the same mistakes. Change the repo so the next agent can't make them.

Assume every contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles. Design the repo so a change that looks right from one file is right for the whole repo.

## Find the mistake classes

First, read recent commits, reverts, review comments, agent instruction files, and comments that explain workarounds. Group the mistakes into classes. A class counts once it has happened twice.

## Fix each class at the highest level that works

1. **Eliminate it with architecture.** Give each piece of state one owner and each task one supported way. Hide internals so the wrong import fails. Replace hand-synced lists with one source of truth. Delete old ways and dead code an agent would copy.
2. **Enforce it with types so the bad state can't be written.** If bad code still compiles, add a lint or CI check whose error names the file, type, or function to use instead. If the pattern is already common, fail only when a change adds more.
3. **Test the behavior.** Fix or delete any test that still passes when the behavior it checks breaks, or that fails when only the internals change.
4. **Write docs or agent rules last, only for judgment calls.** Nothing fails when an agent skips them.

## Fix and prove

Then fix the most frequent classes now, one commit each. Prove each new check fails on a real past mistake. Run the same command locally and in CI. Exceptions go on the offending line with a reason, an expiry date, and a human's approval.

## Keep the rule table

Last, keep a table in the agent instruction file that pairs each rule with what enforces it. When the operator corrects you, fix the mistake and add the rule. If the rule was already there and nothing enforces it, that's a repeat, so fix it at the highest level in the same change. Drop a rule once its mistake can't happen.

**Reply:** each class with its evidence, the level you picked, and why a higher level didn't work.

EOF::PSTACK_BACKUP_CORRECT::v001
