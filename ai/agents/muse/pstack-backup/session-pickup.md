---
title: pstack session-pickup プレイブック Muse 移植（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/session-pickup.md
role: 適応つき移植の鏡。本命は Muse 内 custom-skills/pstack_playbook_session_pickup/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_SESSION_PICKUP::v001
---

# Session pickup (playbook)

> Muse port of the pstack playbook `session-pickup` (upstream v0.15.48, ported 2026-11-27). Upstream this is a playbook inside poteto-mode, not a standalone skill; it is ported here as a skill so Muse can route to it.
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/session-pickup.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified, with one Muse substitution flagged here: step 1's local transcript under `agent-transcripts/` and `~/.cursor/projects/` are Cursor paths. On Muse, the prior trail is the chat history (read it back with the chat tools), saved memory, and the workspace files and goal records. The two principle skills it cites — guard-the-context-window and prove-it-works — are both ported.

**You own the resume point. Read the prior trail, don't redo it.**

1. Locate the prior trail. A local transcript under the active workspace's `agent-transcripts/` directory (the system prompt names the path. Do not glob across `~/.cursor/projects/*/`, that crosses workspace boundaries and reads private chats from unrelated projects), a cloud-agent URL, or a pushed branch. Read the metadata overview and last messages first, then scan back for the decision points. Parse a long transcript in a subagent and keep the reduced timeline in the main thread (the **principle-guard-the-context-window** skill). Pick each subagent's reasoning level for the job, per the Subagents section.
2. Reconstruct operational state. The branch and worktree, what already landed (`git log`, `git diff` against the base), the open todos, the decisions made. The prior trail is authoritative input. Resist the bias to re-derive it.
3. Diff done vs pending. Compare what shipped against what was planned, name the resume point, do not re-run the prior repro or redo completed work. A "let me verify from scratch" pass means you're treating the trail as untrustworthy when it's authoritative.
4. Route the remaining work to the matching playbook and pick the verdict: continue the execution, ship a finished recommendation, ratify or override a prior conclusion, or postmortem a failed run. The pickup playbook ends here. The routed playbook owns the rest.
5. Verify the inherited claims against the original goal on the real artifact (the **principle-prove-it-works** skill). A passing prior self-report is not the proof.

**Reply:** where the prior agent stopped, what you inherited vs redid (ideally nothing redone), the resume point, and the outcome.

EOF::PSTACK_BACKUP_SESSION_PICKUP::v001
