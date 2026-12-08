---
title: pstack_in_your_own_words スキル（/in-your-own-words 移植）のバックアップ鏡
version: v001
canonical_path: ai/agents/muse/pstack-backup/in-your-own-words.md
role: 移植スキル pstack_in_your_own_words の SKILL.md の鏡。復旧時はこの内容でローカルへ戻す。本命はローカルの custom-skills。
status: backup-mirror
created: 2026-12-08
updated: 2026-12-08
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_IN_YOUR_OWN_WORDS::v001
---

# In your own words

> Muse port of pstack `in-your-own-words` (upstream v0.15.51, ported 2026-12-08).
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/in-your-own-words/SKILL.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified.
> Muse reading (decided 2026-12-08, Decision-pstack-20261208-1 row 2, All Yes): this skill is the upstream counterpart of this house's verbalization （言語化） — stating the user's goals and the problem in one's own words, from the user's message and the record, before acting. Its house forms are already in daily use: the seal's restatement kernel (the firing AI restates the target in its own words before executing) and the Next Graph ladder's stage 2 (an own-words restatement of the core, collated to zero divergence). This port has no unported dependency.
> Apply when the operator asks for a restatement — "in your own words", "restate", "言語化して". Hand-run only — upstream marks it disable-model-invocation.

Restate in your own words what you think the user's goals are and what problem they're trying to solve.
EOF::PSTACK_BACKUP_IN_YOUR_OWN_WORDS::v001
