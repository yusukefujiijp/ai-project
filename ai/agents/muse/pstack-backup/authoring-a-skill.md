---
title: pstack authoring-a-skill プレイブック Muse 移植（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/authoring-a-skill.md
role: 適応つき移植の鏡。本命は Muse 内 custom-skills/pstack_playbook_authoring_a_skill/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_AUTHORING_A_SKILL::v001
---

# Authoring or modifying a skill

> Muse port of the pstack playbook `authoring-a-skill` (upstream v0.15.48, ported 2026-11-27). Upstream this is a playbook inside poteto-mode, not a standalone skill; it is ported here as a skill so Muse can route to it.
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified, with two Muse substitutions flagged here and applied when using it: step 1's "create-skill" is Cursor's built-in; on Muse use the custom-skill template (SKILL.md + skill.yaml under ~/workspace/custom-skills/). Step 4's "Opening a PR" playbook is not ported; on Muse, repo writes follow this workspace's own discipline (verify_repo_writes skill, batched pushes, the user's seal).

**You own the skill's voice.**

1. Use the **create-skill** skill (Cursor's built-in for authoring SKILL.md files).
2. Validate the skill: frontmatter has `name` and `description`, referenced files exist, cross-skill links resolve.
3. Test cases if structural. Skip if subjective.
4. Run **Opening a PR**.

When in doubt, delete. Keep only prose that changes a decision. Tell it to do the thing and skip the reason. Explain only when the rule is confusing without one. Match tone to scope. Point at structural sources (types, READMEs, config) per the **encode-lessons-in-structure** principle skill. Delegate to other skills by path. Don't restate. A workflow you keep hitting but isn't captured → propose a new skill.

**Reply:** summary of the skill, key design decisions, validation notes.

EOF::PSTACK_BACKUP_AUTHORING_A_SKILL::v001
