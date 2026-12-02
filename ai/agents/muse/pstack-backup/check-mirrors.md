---
title: "check-mirrors ── 鏡の新鮮度チェッカーの鏡"
version: v001
canonical_path: "ai/agents/muse/pstack-backup/check-mirrors.md"
role: "Mirror of the local mirror-freshness checker ~/workspace/pstack-port/check_mirrors.py (canonical original stays local). The daily watch runs it as its step 5; it compares every pstack-backup mirror against its local original and reconciles coverage against the registry README."
status: "mirror / restore by copying the fenced script back to ~/workspace/pstack-port/check_mirrors.py"
created: "2026-12-03"
updated: "2026-12-03"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::PSTACK_BACKUP_CHECK_MIRRORS::v001"
---

# check-mirrors ── 鏡の新鮮度チェッカー

pstack-backup の鏡がローカル原本と一致しているかを確認するチェッカーの鏡。標準ライブラリのみで動く（追加の依存なし）。使い方: `python3 ~/workspace/pstack-port/check_mirrors.py`。状態は MATCH／DRIFT／MISSING／UNKNOWN で名指しし、台帳（backup README）との突合で網羅性も担保する。宣言と射程（本文のみ比較、EOF の値は比較しない、台帳自身は唯一の宣言済み例外、watch-cron の正典ファイル経由の規約と残余）はスクリプト冒頭の docstring が持ち主。

この鏡は 2026-12-03 に新設した（YusukeJP の判断Task A）。それまで新鮮度チェッカーは、自家製の検証器の中で唯一バックアップの控えを持たない存在で、復元可能性の穴だった。チェッカーは自身の鏡もフェンス項目として検査する ── 抽出は行ベースなので、スクリプト自身が含むフェンス文字列で抽出が切れることはない。

````python
#!/usr/bin/env python3
"""Mirror freshness check (created 2026-12-01; rewritten 2026-12-03).

Compares each pstack-backup mirror in the repo (ai/agents/muse/pstack-backup/)
against its local original. One line per item, with the state named:

  MATCH    the bodies agree (see "scope" below)
  DRIFT    both sides were read and they disagree
  MISSING  the mirror is not in the repo (HTTP 404) — a real state of
           its own, never folded into DRIFT
  UNKNOWN  something could not be read or verified (fetch failure,
           unreadable local file, ambiguous mirror form); the line
           says what

RESULT counts each kind, so "everything drifted" and "the network is
down" never look alike. Exit code 0 when every item matches, else 1.

Scope — what is compared:
- Bodies only. Front matter and the trailing EOF marker line are
  stripped from mirrors before comparison, and the EOF marker's VALUE
  is not compared: it is a delimiter. A mirror's version lives in its
  front matter and in the registry (the backup README); duplicating
  that ownership here would create a second place for it to fossilize.
- Line endings and leading/trailing blank lines are normalized with
  ONE function applied to both sides (CRLF and LF copies of the same
  body match).
- Script mirrors carry their script in exactly one fence of the
  expected kind. Zero blocks, or two or more, is UNKNOWN (ambiguous
  form) — the checker never silently takes the first block.
- The rule table is compared as content: the table rows of the local
  AGENTS.md and of the mirror, normalized cell by cell, as an ordered
  list. (Until 2026-12-03 this item only checked that seven heading
  strings were present; the hand-written heading list was itself a
  second copy inside the checker, and it has been removed.)

Coverage — the registry is the inventory's single owner:
- The backup README (the registry) is fetched and its registered
  mirror file names are reconciled with the set this checker actually
  checks. A registered mirror with no check is UNCOVERED; a checked
  mirror the registry does not know is UNREGISTERED; both are named
  and fail the run.
- The one declared exception is README.md itself: the registry is the
  checker's input and cannot be its own checked item.
- Declared residual: a file placed in the repo folder with no registry
  row is invisible to this reconciliation. Registering a mirror in the
  registry is part of adding it (the registry row rides in the same
  bundle as the mirror).

The watch cron's mirror (watch-cron.md) is checked as a fence item:
its text fence holds the cron body, compared against the local
canonical copy at ~/workspace/pstack-port/watch-cron-body.txt. Cron
body edits flow through that file (file, then cron, then mirror).
Declared residual: the file and the live cron definition are not
machine-compared by this script.

Every item is read inside its own guard, so one item's failure never
stops the run and the RESULT line always prints.

The fetch is three-state (ok / missing / unknown) by HTTP status —
the same pattern as bundle_lint's repo_file, implemented independently
on purpose: the two verifiers check each other's worlds, and shared
code would put a single blind spot on that cross-check path.

Fix history: 2026-12-03, the eight findings of the overnight
/interrogate pass (Codex attacking, the TOWER re-verifying each with
fixtures; report in ~/workspace/codex-experiment/interrogate-mirrors/)
were fixed per the TOWER–LANE converged design. The same day, on
YusukeJP's judgment (Task A), this checker gained a mirror of its own
(check-mirrors.md in the backup) and checks it like the other fence
items — until then the freshness checker was the one custom verifier
with no backup copy, a hole in the restore story.
"""
import os, re, subprocess, sys, pathlib
HOME = pathlib.Path.home()
RAW = os.environ.get(
    'PSTACK_MIRROR_RAW_BASE',
    'https://raw.githubusercontent.com/yusukefujiijp/ai-project/main/ai/agents/muse/pstack-backup/')
CS = HOME / "workspace/custom-skills"

counts = {'MATCH': 0, 'DRIFT': 0, 'MISSING': 0, 'UNKNOWN': 0, 'UNCOVERED': 0, 'UNREGISTERED': 0}

def report(kind, label, detail=''):
    counts[kind] += 1
    print(f"{kind} {label}" + (f" ({detail})" if detail else ""))

def fetch(name):
    """Return (status, text): 'ok', 'missing' (404), or 'unknown'."""
    r = subprocess.run(['curl', '-sL', '-w', '\n%{http_code}', RAW + name],
                       capture_output=True)
    if r.returncode != 0:
        return 'unknown', None
    out = r.stdout.decode('utf-8', 'replace')
    body, _, code = out.rpartition('\n')
    if code == '200':
        return 'ok', body
    if code == '404':
        return 'missing', None
    return 'unknown', None

def normalize(text):
    return text.replace('\r\n', '\n').replace('\r', '\n')

def mirror_body(text):
    # strip front matter (--- ... ---) and trailing EOF marker line
    text = normalize(text)
    text = re.sub(r'\A---\n.*?\n---\n', '', text, flags=re.S)
    text = re.sub(r'\nEOF::[^\n]*\n?$', '', text)
    return text.strip('\n')

def local_body(path):
    return normalize(pathlib.Path(path).read_text()).strip('\n')

def fence_blocks(text, fence):
    """All blocks of one fence kind ('```python', '````python', '```text').

    Extraction is line-based, never a delimiter pattern over the whole
    text: a block opens on a line that is exactly the fence string and
    closes on a line of only backticks, at least as many as the opener.
    A script that itself mentions fence strings mid-line (this checker
    does, for the items it checks) therefore cannot truncate its own
    extraction — the same structural lesson as bundle_lint's fences.
    """
    ticks = len(fence) - len(fence.lstrip('`'))
    blocks, current = [], None
    for line in normalize(text).split('\n'):
        s = line.strip()
        if current is None:
            if s == fence:
                current = []
        elif s and set(s) == {'`'} and len(s) >= ticks:
            blocks.append('\n'.join(current))
            current = None
        else:
            current.append(line)
    return blocks

def table_rows(text):
    """Normalized table rows: separator rows dropped, cells collapsed."""
    rows = []
    for line in normalize(text).split('\n'):
        s = line.strip()
        if not s.startswith('|'):
            continue
        cells = [re.sub(r'\s+', ' ', c.strip()) for c in s.strip('|').split('|')]
        if all(re.fullmatch(r':?-+:?', c) for c in cells):
            continue  # separator row
        rows.append(' | '.join(cells))
    return rows

pairs = [
    ("router poteto-mode", CS/"pstack_poteto_mode/SKILL.md", "poteto-mode.md"),
    ("adapter", CS/"pstack_muse_adapter/SKILL.md", "muse-adapter.md"),
    ("never-block", CS/"pstack_principle_never_block_on_the_human/SKILL.md", "never-block-on-the-human.md"),
    ("figure-it-out", CS/"pstack_figure_it_out/SKILL.md", "figure-it-out.md"),
    ("correct", CS/"pstack_correct/SKILL.md", "correct.md"),
    ("eval", CS/"pstack_playbook_eval/SKILL.md", "eval.md"),
    ("session-pickup", CS/"pstack_playbook_session_pickup/SKILL.md", "session-pickup.md"),
    ("investigation", CS/"pstack_playbook_investigation/SKILL.md", "investigation.md"),
    ("authoring-a-skill", CS/"pstack_playbook_authoring_a_skill/SKILL.md", "authoring-a-skill.md"),
    ("explain-the-number", CS/"pstack_principle_explain_the_number/SKILL.md", "explain-the-number.md"),
    ("bug-fix", CS/"pstack_playbook_bug_fix/SKILL.md", "bug-fix.md"),
    ("multi-phase-plan", CS/"pstack_playbook_multi_phase_plan/SKILL.md", "multi-phase-plan.md"),
    ("prototype", CS/"pstack_playbook_prototype/SKILL.md", "prototype.md"),
    ("pause-safely", CS/"pstack_playbook_pause_safely/SKILL.md", "pause-safely.md"),
    ("subtract-before-you-add", CS/"pstack_principle_subtract_before_you_add/SKILL.md", "subtract-before-you-add.md"),
    ("make-operations-idempotent", CS/"pstack_principle_make_operations_idempotent/SKILL.md", "make-operations-idempotent.md"),
    ("foundational-thinking", CS/"pstack_principle_foundational_thinking/SKILL.md", "foundational-thinking.md"),
    ("model-the-domain", CS/"pstack_principle_model_the_domain/SKILL.md", "model-the-domain.md"),
    ("redesign-from-first-principles", CS/"pstack_principle_redesign_from_first_principles/SKILL.md", "redesign-from-first-principles.md"),
    ("outcome-oriented-execution", CS/"pstack_principle_outcome_oriented_execution/SKILL.md", "outcome-oriented-execution.md"),
    ("boundary-discipline", CS/"pstack_principle_boundary_discipline/SKILL.md", "boundary-discipline.md"),
    ("experience-first", CS/"pstack_principle_experience_first/SKILL.md", "experience-first.md"),
    ("exhaust-the-design-space", CS/"pstack_principle_exhaust_the_design_space/SKILL.md", "exhaust-the-design-space.md"),
    ("test-behavior-not-implementation", CS/"pstack_principle_test_behavior_not_implementation/SKILL.md", "test-behavior-not-implementation.md"),
    ("type-system-discipline", CS/"pstack_principle_type_system_discipline/SKILL.md", "type-system-discipline.md"),
    ("migrate-callers-then-delete-legacy-apis", CS/"pstack_principle_migrate_callers_then_delete_legacy_apis/SKILL.md", "migrate-callers-then-delete-legacy-apis.md"),
]

def check_pair(label, local_path, mirror_name):
    try:
        lb = local_body(local_path)
    except Exception as e:
        report('UNKNOWN', label, f'local unreadable ({e})'); return
    status, text = fetch(mirror_name)
    if status == 'missing':
        report('MISSING', label); return
    if status != 'ok':
        report('UNKNOWN', label, 'fetch failed'); return
    report('MATCH' if lb == mirror_body(text) else 'DRIFT', label)

def check_fence(label, local_path, mirror_name, fence):
    try:
        lb = local_body(local_path)
    except Exception as e:
        report('UNKNOWN', label, f'local unreadable ({e})'); return
    status, text = fetch(mirror_name)
    if status == 'missing':
        report('MISSING', label); return
    if status != 'ok':
        report('UNKNOWN', label, 'fetch failed'); return
    blocks = fence_blocks(text, fence)
    if len(blocks) != 1:
        report('UNKNOWN', label, f'expected exactly 1 {fence} block, found {len(blocks)}'); return
    report('MATCH' if blocks[0].strip('\n') == lb else 'DRIFT', label)

def check_rule_table():
    label = 'rule-table'
    try:
        agents = pathlib.Path(HOME/"AGENTS.md").read_text()
    except Exception as e:
        report('UNKNOWN', label, f'local unreadable ({e})'); return
    status, text = fetch('rule-table.md')
    if status == 'missing':
        report('MISSING', label); return
    if status != 'ok':
        report('UNKNOWN', label, 'fetch failed'); return
    local_rows, mirror_rows = table_rows(agents), table_rows(text)
    if local_rows == mirror_rows:
        report('MATCH', label); return
    detail = f'{len(mirror_rows)} rows in mirror vs {len(local_rows)} local'
    for i, (a, b) in enumerate(zip(local_rows, mirror_rows)):
        if a != b:
            detail = f'row {i + 1} differs'; break
    report('DRIFT', label, detail)

def check_coverage(checked_names):
    status, text = fetch('README.md')
    if status != 'ok':
        report('UNKNOWN', 'registry coverage', 'registry fetch failed'); return
    registered = set(re.findall(r'\|\s*([a-z0-9][a-z0-9\-]*\.md)\s*\|', text))
    uncovered = sorted(registered - checked_names - {'README.md'})
    unregistered = sorted(checked_names - registered)
    for name in uncovered:
        report('UNCOVERED', name, 'registered mirror with no check')
    for name in unregistered:
        report('UNREGISTERED', name, 'checked but not in the registry')
    if not uncovered and not unregistered:
        print(f"MATCH registry coverage ({len(checked_names)} mirrors checked, "
              f"{len(registered)} registered)")
        counts['MATCH'] += 1

def main():
    for label, local_path, mirror_name in pairs:
        check_pair(label, local_path, mirror_name)
    check_fence('renderer-smoke', HOME/"workspace/tools/renderer_smoke.py",
                'renderer-smoke.md', '```python')
    check_fence('bundle-lint', HOME/"workspace/tools/bundle_lint.py",
                'bundle-lint.md', '````python')
    check_fence('check-mirrors', HOME/"workspace/pstack-port/check_mirrors.py",
                'check-mirrors.md', '````python')
    check_fence('watch-cron', HOME/"workspace/pstack-port/watch-cron-body.txt",
                'watch-cron.md', '```text')
    check_rule_table()
    checked = {name for _, _, name in pairs} | {
        'renderer-smoke.md', 'bundle-lint.md', 'check-mirrors.md',
        'watch-cron.md', 'rule-table.md'}
    check_coverage(checked)
    bad = sum(v for k, v in counts.items() if k != 'MATCH')
    if bad == 0:
        print('RESULT: ALL MATCH')
    else:
        parts = ', '.join(f'{v} {k}' for k, v in counts.items() if k != 'MATCH' and v)
        print(f'RESULT: {parts}')
    return 0 if bad == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
````

EOF::PSTACK_BACKUP_CHECK_MIRRORS::v001
