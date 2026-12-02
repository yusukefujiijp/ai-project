---
title: "check-mirrors ── 鏡の新鮮度チェッカーの鏡"
version: v002
canonical_path: "ai/agents/muse/pstack-backup/check-mirrors.md"
role: "Mirror of the local mirror-freshness checker ~/workspace/pstack-port/check_mirrors.py (canonical original stays local). The daily watch runs it as its step 5; it compares every pstack-backup mirror against its local original and reconciles coverage against the registry README."
status: "mirror / restore by copying the fenced script back to ~/workspace/pstack-port/check_mirrors.py"
created: "2026-12-03"
updated: "2026-12-03"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::PSTACK_BACKUP_CHECK_MIRRORS::v002"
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
  form) — the checker never silently takes the first block. A block
  left open at the end of the file is UNKNOWN too, and a target fence
  appearing inside some OTHER fence (a script quoted as an example)
  does not count as a block at all.
- The rule table is compared as content: the table rows of the local
  AGENTS.md and of the mirror, normalized cell by cell, as an ordered
  list. (Until 2026-12-03 this item only checked that seven heading
  strings were present; the hand-written heading list was itself a
  second copy inside the checker, and it has been removed.) Declared
  premise: the table uses the leading-pipe format, and an extraction
  of zero rows on either side is UNKNOWN — empty is never evidence
  of agreement.
- Decoding is asymmetric on purpose: mirror text is decoded with
  replacement, so corruption in a mirror surfaces as DRIFT (the safe
  direction), while a local file that is not valid UTF-8 is UNKNOWN.

Coverage — the registry is the inventory's single owner:
- The backup README (the registry) is fetched and its registered
  mirror file names are reconciled with the set this checker actually
  checks. Names are extracted by line structure — table rows only,
  first column, any name characters — never by a character pattern
  over the prose: a registered name the pattern cannot spell would
  be invisible to the reconciliation, and a name in prose must not
  pose as a registration. A registered mirror with no check is
  UNCOVERED; a checked mirror the registry does not know is
  UNREGISTERED; both are named and fail the run.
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
with no backup copy, a hole in the restore story. Later the same day,
the six groups of the post-change /interrogate round were fixed:
registry extraction is line-structural; the table comparison refuses
empty extractions and splits cells on unescaped pipes only; fence
extraction counts unterminated blocks and does not adopt a target
fence nested inside another fence; mirror_body strips front matter
by lines and removes only the declared EOF line; a curl that cannot
start is UNKNOWN; and the decode asymmetry is declared above.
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
    """Return (status, text): 'ok', 'missing' (404), or 'unknown'.

    A curl that cannot even be started (missing binary, broken PATH)
    is 'unknown', never a traceback: the RESULT line always prints.
    """
    try:
        r = subprocess.run(['curl', '-sL', '-w', '\n%{http_code}', RAW + name],
                           capture_output=True)
    except OSError:
        return 'unknown', None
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

FM_DELIM = re.compile(r'^---[ \t]*$')
EOF_DECL = re.compile(r'^expected_eof:\s*(.+?)\s*$')

def mirror_body(text):
    """The mirror's body: front matter and the EOF marker line removed.

    Both removals are line-based, never a pattern over the whole text:
    the front matter is the first line if it is a --- delimiter (a
    trailing space is allowed, as in bundle_lint's DELIM) through the
    next delimiter line — an EMPTY front matter therefore swallows
    nothing behind it. The EOF removal takes at most one trailing
    line, and only when it is exactly the expected_eof value the
    front matter declares (a mirror without the declaration falls
    back to one trailing line starting with EOF::).
    """
    text = normalize(text)
    lines = text.split('\n')
    expected = None
    if lines and FM_DELIM.match(lines[0]):
        for i in range(1, len(lines)):
            if FM_DELIM.match(lines[i]):
                for bl in lines[1:i]:
                    m = EOF_DECL.match(bl)
                    if m:
                        expected = m.group(1).strip().strip('"').strip("'")
                lines = lines[i + 1:]
                break
    for j in range(len(lines) - 1, -1, -1):
        if lines[j].strip():
            tail = lines[j].strip()
            if expected is not None:
                if tail == expected:
                    del lines[j]
            elif tail.startswith('EOF::'):
                del lines[j]
            break
    return '\n'.join(lines).strip('\n')

def local_body(path):
    return normalize(pathlib.Path(path).read_text()).strip('\n')

FENCE_LINE = re.compile(r'(`{3,}|~{3,})')

def fence_blocks(text, fence):
    """(blocks, unterminated): the closed blocks of one fence kind,
    and whether a block of that kind was still open at the end.

    Extraction is line-based, never a delimiter pattern over the whole
    text: a block opens on a line whose stripped form is exactly the
    fence string and closes on a line of only backticks, at least as
    many as the opener. A script that itself mentions fence strings
    mid-line (this checker does, for the items it checks) therefore
    cannot truncate its own extraction — the same structural lesson
    as bundle_lint's fences.

    The scan tracks the document's fence structure generally: while
    inside ANY other fence, target openers do not count — a script
    quoted as an example inside another fence has no adoptable block.
    An unterminated target block counts against the item (the caller
    reports UNKNOWN): "exactly one block" must never be satisfied by
    simply not closing the second one.
    """
    ticks = len(fence) - len(fence.lstrip('`'))
    blocks, current = [], None
    other = None  # (char, run length) of a non-target fence being skipped
    for line in normalize(text).split('\n'):
        s = line.strip()
        if current is not None:
            if s and set(s) == {'`'} and len(s) >= ticks:
                blocks.append('\n'.join(current))
                current = None
            else:
                current.append(line)
            continue
        if other is not None:
            if s and set(s) == {other[0]} and len(s) >= other[1]:
                other = None
            continue
        if s == fence:
            current = []
            continue
        m = FENCE_LINE.match(s)
        if m and (m.end() == len(s) or s[m.end()] not in '`~'):
            other = (m.group(1)[0], len(m.group(1)))
    return blocks, current is not None

def split_cells(line):
    """The cells of a leading-pipe table row.

    Split on UNESCAPED pipes only; an escaped pipe is cell content and
    is restored to a literal | — so a cell containing a pipe can never
    be silently re-read as two cells. Exactly one leading and one
    trailing pipe (the row's frame) are removed, not all of them.
    """
    core = line.strip()[1:]
    if core.endswith('|') and not core.endswith('\\|'):
        core = core[:-1]
    return [re.sub(r'\s+', ' ', c.strip()).replace('\\|', '|')
            for c in re.split(r'(?<!\\)\|', core)]


def table_rows(text):
    """Normalized table rows: separator rows dropped, cells collapsed.

    Declared premise: the table uses the leading-pipe format. An
    extraction of ZERO rows is never evidence of agreement — the
    caller treats an empty side as UNKNOWN (see check_rule_table).
    A data row made only of dashes and colons is indistinguishable
    from a separator row in Markdown itself; that is a property of
    the format, declared here rather than silently absorbed.
    """
    rows = []
    for line in normalize(text).split('\n'):
        if not line.strip().startswith('|'):
            continue
        cells = split_cells(line)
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
    blocks, unterminated = fence_blocks(text, fence)
    if unterminated:
        report('UNKNOWN', label, f'unterminated {fence} block — form not closed'); return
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
    if not local_rows or not mirror_rows:
        report('UNKNOWN', label,
               'table extraction empty on one side — empty is not agreement'); return
    if local_rows == mirror_rows:
        report('MATCH', label); return
    detail = f'{len(mirror_rows)} rows in mirror vs {len(local_rows)} local'
    for i, (a, b) in enumerate(zip(local_rows, mirror_rows)):
        if a != b:
            detail = f'row {i + 1} differs'; break
    report('DRIFT', label, detail)

def registered_names(text):
    """Registered mirror names, extracted by line structure.

    Only table rows (lines starting with a pipe) speak, and the
    registry's first column is the file name — that is the registry's
    own format, read structurally. Any name characters are accepted:
    a pattern that only knows lowercase-hyphen names would make a
    legally registered mirror invisible to the very reconciliation
    meant to catch it, and a name appearing in prose (an example line)
    must not pose as a registration.
    """
    names = set()
    for line in normalize(text).split('\n'):
        if not line.strip().startswith('|'):
            continue
        cells = split_cells(line)
        if cells and cells[0].endswith('.md'):
            names.add(cells[0])
    return names


def check_coverage(checked_names):
    status, text = fetch('README.md')
    if status != 'ok':
        report('UNKNOWN', 'registry coverage', 'registry fetch failed'); return
    registered = registered_names(text)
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

EOF::PSTACK_BACKUP_CHECK_MIRRORS::v002
