---
title: pstack investigation プレイブック Muse 移植（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/investigation.md
role: 適応つき移植の鏡。本命は Muse 内 custom-skills/pstack_playbook_investigation/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_INVESTIGATION::v001
---

# Investigation (playbook)

> Muse port of the pstack playbook `investigation` (upstream v0.15.48, ported 2026-11-27). Upstream this is a playbook inside poteto-mode, not a standalone skill; it is ported here as a skill so Muse can route to it.
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/investigation.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. Two references point at skills that are not ported yet — the **why** skill (step 1) and the **unslop** skill (step 4); treat them as upstream references. The Bug fix and Feature playbooks named at the end are also unported; on Muse, hand back to the user and re-route under this workspace's own discipline.

**You own the answer. Plan, route, write.**

Investigation requests are read-only. They produce a cited explanation or a recommendation, not a code change.

1. Trace the code the question is about. For motivation questions, also route through the **why** skill.
2. Throughput checkpoint stays one line: `throughput checkpoint: n/a, read-only investigation`.
3. Produce the output (Overview / Key Concepts / How It Works / Where Things Live / Gotchas), or a recommendation with a tradeoffs table if the request is a decision between alternatives.
4. Apply the **unslop** skill to the reply.

No PR, no babysit, no `architect` unless the investigation precedes a code change. If it does, hand back to the user and re-route to Bug fix or Feature.

**Reply:** the investigation output. For "are we sure?" answers, include your real judgment with reasons. Push back if the premise is wrong (see Autonomy).

EOF::PSTACK_BACKUP_INVESTIGATION::v001
