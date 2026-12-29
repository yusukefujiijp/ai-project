---
title: pstack playbook pause-safely Muse 移植版（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/pause-safely.md
role: 適応ヘッダつきプレイブックの鏡。本命は Muse 内 custom-skills/pstack_playbook_pause_safely/。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_PAUSE_SAFELY::v001
---

# Pause Safely (playbook)

> Muse port of the pstack playbook `pause-safely` (upstream v0.15.49, ported 2026-12-01). Upstream this is a playbook inside poteto-mode, not a standalone skill; it is ported here as a skill so Muse can route to it.
> Source: https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/pause-safely.md
> Original by Lauren Tan (@poteto), MIT License. Body below is the upstream text, unmodified. Two adaptations, both forced by this environment: (1) the resume note NEVER goes to /tmp — on Muse, /tmp is wiped when the service restarts; write it under ~/workspace/ (the task's own folder or the goal's hidden_files) or, when it must survive a full reset, in the repo. (2) The `wip:` commit in step 3 reads, on Muse, as: get everything out of context and onto disk at once — files written, memory and state files updated — because repo pushes stay behind YusukeJP's seal even when pausing; nothing is pushed to stop. Its pair on the resume side is the ported Session Pickup playbook. The show-me-your-work skill named in step 4 is not ported; where a decision trail exists (a migration record, a state file, a daily log), point at it instead.

**You own a clean stop. Leave a checkpoint a cold-start agent can resume from.** This is explicit only. On "keep going", "going to bed, keep going", or "don't stop", do not pause.

1. Stop at a safe boundary. Finish the current atomic step or back out of it. Start nothing new, and cancel any nested subagents.
2. Take no irreversible action to pause. No PR and no push unless you already had one out.
3. Make the work durable. Commit uncommitted edits as one clear `wip:` commit on the current branch so nothing is lost. If the tree is broken, say so in the commit body in one line.
4. Write the resume note off-context. Capture intent, what you were doing, progress and what's verified, current state, next steps, key files, and gotchas. For the compaction trigger write it to a file like `/tmp/<slug>-resume.md`. If a show-me-your-work trail exists, point at it instead of duplicating it.

**Reply:** where you are in the loop, what's on disk versus still in your head (paths, no diff dumps), the commits you made and whether the tree is clean, and the first action on resume. This is a pause, not a final report.

EOF::PSTACK_BACKUP_PAUSE_SAFELY::v001
