---
title: check_mirrors.py の鏡
version: v014
canonical_path: ai/agents/muse/pstack-backup/check-mirrors.md
role: ローカル原本 ~/workspace/pstack-port/check_mirrors.py の鏡（鏡の新鮮度チェッカー本体）
status: backup-mirror
created: 2026-12-03
updated: 2027-01-02
repository: yusukefujiijp/ai-project
expected_eof: "EOF::PSTACK_BACKUP_CHECK_MIRRORS"
---

````python
#!/usr/bin/env python3
"""Mirror freshness check (created 2026-12-01; rewritten 2026-12-03).

Compares each pstack-backup mirror in the repo (ai/agents/muse/pstack-backup/)
against its local original. One line per item, with the state named:

  MATCH    the bodies agree (see "scope" below)
  DRIFT    both sides were read and they disagree; the line carries a
           direction hint (which side looks ahead, from the newest
           date / highest semver in the compared texts) — a hint
           only, never part of the classification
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
  AGENTS.md and of the mirror, as an ordered list of CELL TUPLES
  (joining cells into a string for comparison would erase the very
  boundaries the split recovered). Rows inside a fence do not count
  — one fence map (fence_regions) serves every extractor in this
  script. (Until 2026-12-03 this item only checked that seven
  heading strings were present; the hand-written heading list was
  itself a second copy inside the checker, and it has been removed.)
  Declared premise: the table uses the leading-pipe format, and an
  extraction of zero rows on either side is UNKNOWN — empty is never
  evidence of agreement.
- Decoding is asymmetric on purpose: mirror text is decoded with
  replacement, while a local file that is not valid UTF-8 is
  UNKNOWN. Precisely: a replacement character retained in
  successfully extracted comparison content causes DRIFT unless
  the corresponding local content also contains U+FFFD.
  Corruption may instead alter extraction, cause UNKNOWN, or
  remain invisible in excluded content.

Coverage — the registry is the inventory's single owner:
- The backup README (the registry) is fetched and its registered
  mirror file names are reconciled with the set this checker actually
  checks. Names are extracted by structure, scoped to the registry's
  own section (the lines under its '## 保存物' heading): other tables
  in the document are not registrations. Within the section, only
  table rows outside any fence speak, and the name is the first cell
  taken RAW by an identity extraction kept separate from comparison
  normalization — no internal-whitespace compression (the reported
  name is the name as written), one pair of surrounding backticks
  unwrapped, the .md test case-insensitive. A registered mirror with
  no check is UNCOVERED; a checked mirror the registry does not know
  is UNREGISTERED; both are named and fail the run.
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
stops the run and the RESULT line prints — for an ordinary terminal
or pipe stdout; a replaced, detached or closed stdout is outside
this guarantee.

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
Still later the same day, the six groups of the second round were
fixed: rows compare as cell tuples (joining is display-only); one
fence_regions map serves every extractor, so a table or a registry
row quoted inside a code example no longer poses as the real thing;
registry extraction is scoped to the registry's '## 保存物' section
and takes names raw, by identity; cell splitting is a scan whose
escape test is the parity of the backslash run; a backtick fence
whose info string contains a backtick is not a fence; and the EOF
removal compares the raw line to the declared value, exactly as
declared. Note for the fixture models: the registry section heading
is part of the format this checker reads — a fixture README must
carry the '## 保存物' heading over its registry table.
Runtime mirrors (added 2026-12-08, Decision-tower-20261208-4 row 3):
three mirrors live outside this folder, under ai/agents/muse/
runtime-mirror/, and mirror SECTIONS of runtime-side originals
(~/AGENTS.md, ~/PROACTIVE_PREFERENCES.md, ~/SOUL.md). Their fetch
base is separate (PSTACK_RUNTIME_RAW_BASE). A section check compares
the mirror's copy — the content lines under the mirror body's first
unfenced level-2 heading (the mirror format carries exactly one
copy section, below its preamble; a level-1 heading ends the copy,
as it ends a local section) — against the original section's
content lines (blank lines dropped on both sides, fenced lines not
interpreted, headings recognized only at up to three leading
spaces, so indented code cannot impersonate a heading). Two modes,
per the registry's own declaration of each mirror's scope: 'block'
— the copy must equal the section's leading bullet block (its
bullets — -, *, + markers — and their indented continuation lines,
up to the first column-0 non-bullet content line; later material in
the section is outside the declared scope); 'extract' — the copy
must equal a
PREFIX of the section's content lines (the registry declares this
mirror an extraction, not the full text: additions after the copied
block are outside its scope by design, and any change to a line the
mirror currently copies, or to the section's first content line, is
DRIFT — while the extraction's completeness is NOT checked: a
mirror-side shortening redefines what is copied, and is a reviewed
registry act, not a divergence this checker can see). An empty
extraction on either side is UNKNOWN, never agreement. Coverage for
the runtime mirrors reconciles against the runtime-mirror README's
'## 鏡の一覧' table, separately from the backup registry above.
On 2026-12-04, the six groups of the third round were fixed:
separator recognition is positional (only a run's first
separator-shaped row is the delimiter; later ones are data); masked
lines are not interpreted at all, not even as headings; the registry
section heading matches exactly; fence lines are indent-aware (at
most 3 leading spaces on the raw line, as bundle_lint has always
required); the declared expected_eof is read by parsing the front
matter with PyYAML — this script now depends on the yaml module,
like bundle_lint, and stops loudly without it; an unparseable front
matter makes its item UNKNOWN; and _first_cell_raw consumes
backslash pairs with the same parity as split_cells.
On 2026-12-26 (Decision-pstack-20261226-1 row 4), the three local
reads (local_body, the rule-table's AGENTS.md read, and
check_section's local read) gained an explicit encoding='utf-8':
the declared semantics — a local file that is not valid UTF-8 is
UNKNOWN — no longer depend on the platform default encoding, so a
forced non-UTF-8 locale cannot silently change what is compared.
The same day's /interrogate round found the output side still
locale-dependent: under a forced ASCII locale a report line
carrying non-ASCII detail raised UnicodeEncodeError and killed
the run before RESULT — a path the read fix had just made
reachable. stdout is therefore reconfigured to UTF-8 with
replacement at startup, restoring — for ordinary terminal/pipe
capture — the guarantee below that the RESULT line prints. The
second round's residual: a stdout replaced by a wrapper without
reconfigure, a PYTHONIOENCODING override, or a closed stream can
still defeat it; those are declared outside the guarantee. The
fixture harness (cmtest) has its own locale-dependent capture and
fixture writes — a harness limitation, recorded in the audit
report, not the checker's production path.
"""
import os, re, subprocess, sys, pathlib
from datetime import datetime
try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass
try:
    import yaml
except ImportError:
    sys.exit('check_mirrors.py needs PyYAML (the yaml module) to read '
             'front matter; it never guesses at YAML with a weaker reader.')
HOME = pathlib.Path.home()
RAW = os.environ.get(
    'PSTACK_MIRROR_RAW_BASE',
    'https://raw.githubusercontent.com/yusukefujiijp/ai-project/main/ai/agents/muse/pstack-backup/')
RAW_RUNTIME = os.environ.get(
    'PSTACK_RUNTIME_RAW_BASE',
    'https://raw.githubusercontent.com/yusukefujiijp/ai-project/main/ai/agents/muse/runtime-mirror/')
CS = HOME / "workspace/custom-skills"

counts = {'MATCH': 0, 'DRIFT': 0, 'MISSING': 0, 'UNKNOWN': 0, 'UNCOVERED': 0, 'UNREGISTERED': 0}

def report(kind, label, detail=''):
    counts[kind] += 1
    print(f"{kind} {label}" + (f" ({detail})" if detail else ""))

_prefetch_cache = {}

def fetch(name, base=None):
    """Return (status, text): 'ok', 'missing' (404), or 'unknown'.

    A curl that cannot even be started (missing binary, broken PATH)
    is 'unknown', never a traceback: the RESULT line prints.

    Trial change (grok5-perf trial, 2027-01-02): fetch consults a
    per-run prefetch cache first. The cache is filled once, inside
    this process, by prefetch_all() before the checks run, and dies
    with the process — nothing is carried across runs, so freshness
    semantics are unchanged (gate G3 probes exactly this). A name not
    in the cache falls through to the original fetch, unchanged.
    """
    key = (name, base if base is not None else RAW)
    if key in _prefetch_cache:
        return _prefetch_cache[key]
    return _fetch_uncached(name, base)

def _fetch_uncached(name, base=None):
    if base is None:
        base = RAW
    try:
        r = subprocess.run(['curl', '-sL', '-w', '\n%{http_code}', base + name],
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

def mirror_body(text):
    """The mirror's body: front matter and the EOF marker line removed.

    The front matter's EXTENT is found by lines (the first line if it
    is a --- delimiter, a trailing space allowed, through the next
    delimiter line — an EMPTY front matter therefore swallows nothing
    behind it), but its declared expected_eof VALUE is read by parsing
    the block with PyYAML: a regex over the scalar's source spelling
    cannot decode YAML quoting and escapes, and comparing spellings
    instead of values lets a marker be removed that the declaration
    never named. An unparseable front matter raises ValueError — the
    caller reports the item UNKNOWN, never a silent fallback.
    The EOF removal takes at most one trailing line, and only when it
    is exactly the declared value (a mirror without the declaration
    falls back to one trailing line starting with EOF::).
    """
    text = normalize(text)
    lines = text.split('\n')
    expected = None
    if lines and FM_DELIM.match(lines[0]):
        for i in range(1, len(lines)):
            if FM_DELIM.match(lines[i]):
                try:
                    fm = yaml.safe_load('\n'.join(lines[1:i]))
                except yaml.YAMLError:
                    raise ValueError('front matter is not valid YAML')
                if isinstance(fm, dict) and isinstance(fm.get('expected_eof'), str):
                    expected = fm['expected_eof']
                lines = lines[i + 1:]
                break
    for j in range(len(lines) - 1, -1, -1):
        if lines[j].strip():
            # The comparison is against the RAW line, exactly as
            # declared: a marker padded with spaces is not the marker,
            # and stays in the body where the comparison can see it.
            if expected is not None:
                if lines[j] == expected:
                    del lines[j]
            elif lines[j].startswith('EOF::'):
                del lines[j]
            break
    return '\n'.join(lines).strip('\n')

def local_body(path):
    return normalize(pathlib.Path(path).read_text(encoding='utf-8')).strip('\n')

FENCE_OPEN = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')

def _fence_open(line):
    """(char, run_length, opener_text) if the RAW line opens a fence.

    A fence line may be indented by at most 3 spaces (CommonMark); a
    line indented 4 or more — or led by a tab — is an indented code
    block, never a fence. A backtick fence's info string may not
    contain a backtick: such a line is not a fence at all. Tilde
    fences carry no such restriction.
    """
    m = FENCE_OPEN.match(line)
    if not m:
        return None
    run, rest = m.group(1), m.group(2)
    if run[0] == '`' and '`' in rest:
        return None
    return run[0], len(run), (run + rest).strip()

def _fence_close(line, char, length):
    """True if the RAW line closes a fence of the given kind: at most
    3 leading spaces, a run of the same marker at least as long as
    the opener, and nothing after it but spaces and tabs."""
    m = re.match(r'^ {0,3}(' + re.escape(char) + r'+)[ \t]*$', line)
    return bool(m) and len(m.group(1)) >= length

def fence_regions(text):
    """(regions, masked): every fence region of the document, once.

    A region is (start_line, end_line, opener_text); end_line is None
    when the fence never closes. masked is the set of line indexes
    that delimit or sit inside any fence. ONE scan of the document's
    fence structure, shared by every extractor in this script — the
    round-2 report's core finding was a lesson applied to one
    extractor and left unapplied in its siblings. Fence lines are
    judged on the RAW line with the CommonMark indent limit (at most
    3 spaces): an indented code block is not a fence, however much
    its stripped form looks like one.
    """
    lines = normalize(text).split('\n')
    regions, masked = [], set()
    open_run = None  # (char, length, start_idx, opener_text)
    for idx, line in enumerate(lines):
        if open_run is not None:
            masked.add(idx)
            char, length, start, opener = open_run
            if _fence_close(line, char, length):
                regions.append((start, idx, opener))
                open_run = None
            continue
        parsed = _fence_open(line)
        if parsed is not None:
            char, length, opener = parsed
            open_run = (char, length, idx, opener)
            masked.add(idx)
    if open_run is not None:
        regions.append((open_run[2], None, open_run[3]))
    return regions, masked


def fence_blocks(text, fence):
    """(blocks, unterminated): the closed blocks of one fence kind,
    and whether a block of that kind was still open at the end.

    Built on fence_regions: a block counts only when its opener line
    is exactly the fence string and the region is its own — a script
    quoted as an example inside another fence is inside THAT fence's
    region and has no adoptable block. An unterminated target block
    counts against the item (the caller reports UNKNOWN): "exactly
    one block" must never be satisfied by not closing the second one.
    """
    regions, _ = fence_regions(text)
    lines = normalize(text).split('\n')
    blocks, unterminated = [], False
    for start, end, opener in regions:
        if opener != fence:
            continue
        if end is None:
            unterminated = True
        else:
            blocks.append('\n'.join(lines[start + 1:end]))
    return blocks, unterminated

def split_cells(line):
    """The cells of a leading-pipe table row, as a list of strings.

    The split is a scan, not a pattern: a backslash pair is consumed
    as one literal backslash and an escaped pipe as one literal pipe,
    so a pipe is
    a delimiter exactly when the backslash run before it is EVEN —
    a one-character lookbehind gets the parity of longer runs wrong.
    Escapes are resolved during the scan, symmetrically for both
    sides of every comparison. Exactly one leading and one trailing
    pipe (the row's frame) are removed, not all of them.
    """
    core = line.strip()[1:]
    cells, cur, i = [], [], 0
    ended_on_delim = False
    while i < len(core):
        ch = core[i]
        if ch == '\\' and i + 1 < len(core) and core[i + 1] in '\\|':
            cur.append(core[i + 1])
            i += 2
            ended_on_delim = False
            continue
        if ch == '|':
            cells.append(''.join(cur))
            cur = []
            i += 1
            ended_on_delim = True
            continue
        cur.append(ch)
        i += 1
        ended_on_delim = False
    cells.append(''.join(cur))
    if ended_on_delim:
        cells.pop()  # the trailing frame pipe leaves an empty cell
    return [re.sub(r'\s+', ' ', c.strip()) for c in cells]


def table_rows(text):
    """Table rows as TUPLES of cells: separator rows dropped.

    Rows are compared as cell tuples, never joined back into a
    string — joining with ' | ' would erase exactly the cell
    boundaries the split worked to recover (a cell containing a
    literal pipe must not read as two cells). Joining happens only
    when a row is displayed in a report line.

    Lines inside any fence are skipped (the shared fence_regions
    map): a table quoted inside a code example is not the table.
    Declared premise: the table uses the leading-pipe format. An
    extraction of ZERO rows is never evidence of agreement — the
    caller treats an empty side as UNKNOWN (see check_rule_table).
    Separator recognition is POSITIONAL: within one run of
    consecutive table rows, only the first separator-shaped row is
    the delimiter; a separator-shaped row after it is data.
    """
    _, masked = fence_regions(text)
    rows = []
    in_run, sep_seen = False, False
    for idx, line in enumerate(normalize(text).split('\n')):
        if idx in masked or not line.strip().startswith('|'):
            in_run, sep_seen = False, False
            continue
        cells = split_cells(line)
        if all(re.fullmatch(r':?-+:?', c) for c in cells):
            if not sep_seen:
                sep_seen = True
                in_run = True
                continue  # this run's one delimiter row
            # A separator-shaped row AFTER the delimiter is a data
            # row (in GFM the delimiter occurs once, as the table's
            # second row) — position is information, and dropping it
            # would let an appended dash-only row vanish silently.
        in_run = True
        rows.append(tuple(cells))
    return rows

pairs = [
    ("router poteto-mode", CS/"pstack_poteto_mode/SKILL.md", "poteto-mode.md"),
    ("adapter", CS/"pstack_muse_adapter/SKILL.md", "muse-adapter.md"),
    ("never-block", CS/"pstack_principle_never_block_on_the_human/SKILL.md", "never-block-on-the-human.md"),
    ("figure-it-out", CS/"pstack_figure_it_out/SKILL.md", "figure-it-out.md"),
    ("correct", CS/"pstack_correct/SKILL.md", "correct.md"),
    ("interrogate", CS/"pstack_interrogate/SKILL.md", "interrogate.md"),
    ("no-prose", CS/"pstack_no_prose/SKILL.md", "no-prose.md"),
    ("in-your-own-words", CS/"pstack_in_your_own_words/SKILL.md", "in-your-own-words.md"),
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

DATE_RE = re.compile(r'\b(20\d{2}-\d{2}-\d{2})\b')
SEMVER_RE = re.compile(r'\bv(\d{1,9})\.(\d{1,9})\.(\d{1,9})\b')


def direction_hint(local_text, mirror_text):
    """A diagnostic hint for a DRIFT: which side looks ahead.

    The edit-direction rule (backup README) is one-way, local ->
    repo; a drift where the MIRROR is ahead suggests a reverse edit
    and deserves a human look. The hint compares the newest VALID
    date and the highest semver found in each side's compared text.
    It is a hint only: it never changes the MATCH/DRIFT
    classification, and when the evidence is tied or absent it says
    UNKNOWN. Declared limitations (round 4, 2026-12-04): a quoted
    version or date inside the compared text counts like any other
    (the hint cannot tell an item's own version from a quotation),
    and for pair items the hint inherits the comparison's scope —
    mirror front matter is stripped before comparison, local front
    matter (today: none) would not be.
    """
    def newest(text):
        dates = []
        for cand in DATE_RE.findall(text):
            try:
                datetime.strptime(cand, '%Y-%m-%d')
            except ValueError:
                continue  # an impossible date is not evidence
            dates.append(cand)
        vers = [tuple(int(x) for x in m) for m in SEMVER_RE.findall(text)]
        return (max(dates) if dates else None,
                max(vers) if vers else None)
    ld, lv = newest(local_text)
    md, mv = newest(mirror_text)
    if ld != md:
        if ld is None:
            return 'direction hint: mirror ahead — check for a reverse edit'
        if md is None:
            return 'direction hint: local ahead — pending sync'
        return ('direction hint: mirror ahead — check for a reverse edit'
                if md > ld else 'direction hint: local ahead — pending sync')
    if lv != mv:
        if lv is None:
            return 'direction hint: mirror ahead — check for a reverse edit'
        if mv is None:
            return 'direction hint: local ahead — pending sync'
        return ('direction hint: mirror ahead — check for a reverse edit'
                if mv > lv else 'direction hint: local ahead — pending sync')
    return 'direction hint: UNKNOWN'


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
    try:
        mb = mirror_body(text)
    except ValueError as e:
        report('UNKNOWN', label, str(e)); return
    if lb == mb:
        report('MATCH', label)
    else:
        report('DRIFT', label, direction_hint(lb, mb))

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
    if blocks[0].strip('\n') == lb:
        report('MATCH', label)
    else:
        report('DRIFT', label, direction_hint(lb, blocks[0]))

def check_rule_table():
    label = 'rule-table'
    try:
        agents = pathlib.Path(HOME/"AGENTS.md").read_text(encoding='utf-8')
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
            # Display the tuples themselves: a joined display would
            # erase the boundary difference that made the rows differ.
            detail = f'row {i + 1} differs: {b!r} vs {a!r}'
            break
    # The hint reads the same evidence as the comparison — the
    # extracted rows, not the full documents (a fenced example in
    # either document must not move it). Round 4, 2026-12-04.
    rows_text = lambda rows: '\n'.join(' | '.join(r) for r in rows)
    detail += '; ' + direction_hint(rows_text(local_rows),
                                    rows_text(mirror_rows))
    report('DRIFT', label, detail)

def _first_cell_raw(line):
    """The first cell of a table row, RAW: edge-trimmed only.

    Identity extraction, kept separate from the comparison
    normalization in split_cells on purpose: a name is an identity,
    so its internal spacing is never compressed (a compressed name
    would be reported as a name nobody wrote), and the scan stops at
    the first unescaped pipe.
    """
    core = line.strip()[1:]
    out, i = [], 0
    while i < len(core):
        ch = core[i]
        if ch == '\\' and i + 1 < len(core) and core[i + 1] in '\\|':
            # Consume the pair, exactly as split_cells does: a pipe
            # after an EVEN backslash run is the cell boundary, so
            # the scan must not let the second backslash of a pair
            # pose as an escape for it. The raw spelling is kept.
            out.append(core[i:i + 2])
            i += 2
            continue
        if ch == '|':
            break
        out.append(ch)
        i += 1
    return ''.join(out).strip()


def registered_names(text, section='## 保存物'):
    """Registered mirror names, extracted by structure.

    Scope: the registry's own section of the registry README — the
    lines under its section heading ('## 保存物' for the backup
    registry, '## 鏡の一覧' for the runtime registry), matched
    EXACTLY, up to the
    next '## ' heading. Other tables in the document (inventories,
    retirement lists — including a '## 保存物（廃止済み）' section)
    are not registrations, whatever their first cells say; if the
    section is missing, the registered set is empty and every
    checked item reports UNREGISTERED — loud, never silent. Masked
    (fenced) lines are not interpreted at all, not even as headings.

    Within the section, only table rows outside any fence speak (the
    shared fence_regions map: a row inside a code example is not a
    registration). The name is the first cell taken raw — surrounding
    backticks (a code span around the file name) are presentation and
    are unwrapped once; the .md test is case-insensitive, because a
    registered UPPER.MD must be just as visible to the reconciliation
    as any other name. Names are reported exactly as written.
    """
    lines = normalize(text).split('\n')
    _, masked = fence_regions(text)
    names = set()
    in_section = False
    for idx, line in enumerate(lines):
        if idx in masked:
            # A masked line is not interpreted AT ALL — not even as
            # a heading: a heading quoted inside a code example must
            # not switch the section scope.
            continue
        s = line.strip()
        hm = HEADING.match(line)
        if hm:
            # Headings are recognized on the raw line at up to three
            # leading spaces (four or more is indented code, never a
            # heading — it must not end the section early and hide
            # the rows below it). The section heading matches
            # EXACTLY: a prefixed test would let a retired section
            # ('## 保存物（廃止済み）') pose as the registry. A
            # level-1 heading also ends the section (it outranks
            # it), it never starts it.
            in_section = ('#' * len(hm.group(1)) + ' '
                          + heading_text(hm) == section)
            continue
        if not in_section or not re.match(r'^ {0,3}\|', line):
            # Rows are read on the raw line too: a row indented four
            # or more spaces is indented code, not a registration.
            continue
        name = _first_cell_raw(line)
        if len(name) >= 2 and name.startswith('`') and name.endswith('`'):
            name = name[1:-1].strip()
        if name.lower().endswith('.md'):
            names.add(name)
    return names


HEADING = re.compile(r'^ {0,3}(#{1,2})(?:[ \t]+(.*))?$')


def heading_text(m):
    """A heading match's text: stripped, with any closing hash
    sequence removed ('## Rules ##' and '## Rules' are the same
    heading text; the closing sequence needs a space before the
    hashes, so a text like 'C#' keeps its hash)."""
    return re.sub(r'[ \t]+#+$', '', (m.group(2) or '').strip())


def section_content(text, heading, prefix=False):
    """Content lines of a section: non-blank, unfenced lines under
    the '## <heading>' line, up to the next heading of level 1 or 2.
    Headings are recognized at up to three leading spaces (four or
    more is indented code, never a heading). With prefix=True the
    heading text need only START the heading (for a heading whose
    tail is a date stamp).
    """
    lines = normalize(text).split('\n')
    _, masked = fence_regions(text)
    out, in_section = [], False
    for idx, line in enumerate(lines):
        if idx in masked:
            continue
        m = HEADING.match(line)
        if m:
            if in_section:
                break
            if len(m.group(1)) == 2:
                htext = heading_text(m)
                in_section = (htext == heading) or (
                    prefix and htext.startswith(heading))
            continue
        if in_section and line.strip():
            out.append(line)
    return out


def mirror_copy(text):
    """The mirror's copy: content lines under the mirror body's FIRST
    unfenced '## ' heading (the mirror format carries exactly one
    copy section, below its preamble). Raises ValueError on an
    unparseable front matter (via mirror_body) — the caller reports
    UNKNOWN.
    """
    body = mirror_body(text)
    lines = body.split('\n')
    _, masked = fence_regions(body)
    start = -1
    for i, line in enumerate(lines):
        if i in masked:
            continue
        m = HEADING.match(line)
        if m and len(m.group(1)) == 2:
            start = i
            break
    if start < 0:
        return []
    # Masked (fenced) lines are not copy content either — the same
    # doctrine as the local side, so an identical fenced block in
    # both compares equal instead of drifting on the fence lines. A
    # level-1 heading ends the copy, as it ends a local section.
    out = []
    for i in range(start + 1, len(lines)):
        if i in masked:
            continue
        m = HEADING.match(lines[i])
        if m and len(m.group(1)) == 1:
            break
        if lines[i].strip():
            out.append(lines[i])
    return out


def check_section(label, local_path, heading, mirror_name, mode,
                  heading_prefix=False):
    try:
        local_text = pathlib.Path(local_path).read_text(encoding='utf-8')
    except Exception as e:
        report('UNKNOWN', label, f'local unreadable ({e})'); return
    status, text = fetch(mirror_name, RAW_RUNTIME)
    if status == 'missing':
        report('MISSING', label); return
    if status != 'ok':
        report('UNKNOWN', label, 'fetch failed'); return
    try:
        copy = mirror_copy(text)
    except ValueError:
        report('UNKNOWN', label, 'mirror front matter unparseable'); return
    content = section_content(local_text, heading, heading_prefix)
    if not content or not copy:
        report('UNKNOWN', label,
               'section extraction empty on one side — empty is not agreement')
        return
    if mode == 'block':
        local_cmp = []
        for l in content:
            if re.match(r'^[-*+]([ \t]|$)', l.lstrip()):
                local_cmp.append(l)
            elif local_cmp and l[0] in ' \t':
                # An indented continuation belongs to the bullet
                # above it; it does not end the block.
                local_cmp.append(l)
            else:
                break
        if not local_cmp:
            report('UNKNOWN', label,
                   'section opens with no bullet block — extraction failed')
            return
    else:  # extract: the copy is a declared prefix of the section
        local_cmp = content[:len(copy)]
    if local_cmp == copy:
        report('MATCH', label); return
    detail = f'{len(copy)} copy lines vs {len(local_cmp)} local lines'
    for i, (a, b) in enumerate(zip(local_cmp, copy)):
        if a != b:
            detail = f'line {i + 1} differs: {b!r} vs {a!r}'
            break
    detail += '; ' + direction_hint('\n'.join(local_cmp), '\n'.join(copy))
    report('DRIFT', label, detail)


RUNTIME_CHECKED = {'agents-conventions.md', 'proactive-practices.md',
                   'soul-persona.md'}


def check_runtime_coverage():
    status, text = fetch('README.md', RAW_RUNTIME)
    if status != 'ok':
        report('UNKNOWN', 'runtime registry coverage',
               'runtime registry fetch failed'); return
    registered = registered_names(text, '## 鏡の一覧')
    uncovered = sorted(registered - RUNTIME_CHECKED - {'README.md'})
    unregistered = sorted(RUNTIME_CHECKED - registered)
    for name in uncovered:
        report('UNCOVERED', name, 'registered runtime mirror with no check')
    for name in unregistered:
        report('UNREGISTERED', name,
               'checked runtime mirror not in the runtime registry')
    if not uncovered and not unregistered:
        print(f"MATCH runtime registry coverage ({len(RUNTIME_CHECKED)} "
              f"mirrors checked, {len(registered)} registered)")
        counts['MATCH'] += 1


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

def prefetch_all():
    """Fetch every document the checks will need, in one batch.

    Root cause of the original runtime (profiled 2027-01-02): 42
    independent fetches ran strictly serially, each paying a full
    connection setup (~0.21s average), for 8.71s of the ~11.3s run,
    while the comparison work itself is 0.05s. The fetches have no
    order dependence — only the REPORT lines do, and those still
    print in main()'s original order — so all fetches happen up
    front in a single batched curl process (see _fetch_batch) and
    the checks consume the results in the original sequence.
    """
    jobs = {(name, RAW) for _, _, name in pairs}
    jobs |= {(name, RAW) for name in (
        'renderer-smoke.md', 'bundle-lint.md', 'check-mirrors.md',
        'watch-cron.md', 'skill-lint.md', 'eval-scan.md',
        'reply-lint.md', 'proc-check.md', 'rule-table.md', 'README.md')}
    jobs |= {(name, RAW_RUNTIME) for name in (
        'agents-conventions.md', 'proactive-practices.md',
        'soul-persona.md', 'README.md')}
    _prefetch_cache.update(_fetch_batch(sorted(jobs)))

def _fetch_batch(jobs):
    """Fetch every (name, base) job in ONE curl process, in parallel.

    Iteration 3 of the trial (each iteration measured; slower ones
    were discarded): threaded per-file curls stall near 1.8s because
    parallel connection setups inflate each other's latency, and a
    serial single-curl batch measured SLOWER (2.9s median — one slow
    transfer blocks the queue). One curl process with --parallel
    reuses warm connections across transfers AND overlaps them.
    Each body goes to its own file (-o per URL, assigned by job
    order, so bodies can never interleave or be misattributed);
    each transfer's HTTP status arrives in the write-out marker
    keyed by the URL it belongs to, so completion order does not
    matter. The three-state classification (ok / missing / unknown
    by status) is exactly the original fetch's, per file; a curl
    that cannot start makes every job 'unknown', as the original
    made each fetch 'unknown'; a job whose marker never arrives is
    'unknown' too — loud, never a silent wrong body.
    """
    import tempfile
    unknown = {k: ('unknown', None) for k in jobs}
    with tempfile.TemporaryDirectory() as td:
        cmd = ['curl', '-sL', '--parallel', '--parallel-max', '12',
               '-w', '\n@@CM@@%{url}@@%{http_code}@@\n']
        files = {}
        for i, (name, base) in enumerate(jobs):
            fp = os.path.join(td, str(i))
            files[base + name] = ((name, base), fp)
            cmd += ['-o', fp, base + name]
        try:
            r = subprocess.run(cmd, capture_output=True)
        except OSError:
            return unknown
        codes = {}
        for m in re.finditer(r'@@CM@@(.*?)@@(\d{3})@@',
                             r.stdout.decode('utf-8', 'replace')):
            codes[m.group(1)] = m.group(2)
        results = {}
        for url, (key, fp) in files.items():
            code = codes.get(url)
            if code == '200':
                try:
                    body = pathlib.Path(fp).read_bytes().decode(
                        'utf-8', 'replace')
                except OSError:
                    results[key] = ('unknown', None)
                    continue
                results[key] = ('ok', body)
            elif code == '404':
                results[key] = ('missing', None)
            else:
                results[key] = ('unknown', None)
        return results

def main():
    prefetch_all()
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
    check_fence('skill-lint', HOME/"workspace/tools/skill_lint.py",
                'skill-lint.md', '````python')
    check_fence('eval-scan', HOME/"workspace/tools/eval_scan.py",
                'eval-scan.md', '````python')
    check_fence('reply-lint', HOME/"workspace/tools/reply_lint.py",
                'reply-lint.md', '````python')
    check_fence('proc-check', HOME/"workspace/tools/proc_check.py",
                'proc-check.md', '````python')
    check_rule_table()
    check_section('agents-conventions', HOME/"AGENTS.md", 'Conventions',
                  'agents-conventions.md', 'block')
    check_section('proactive-practices', HOME/"PROACTIVE_PREFERENCES.md",
                  'How', 'proactive-practices.md', 'extract')
    check_section('soul-persona', HOME/"SOUL.md",
                  'Ark Project — design persona', 'soul-persona.md', 'block',
                  heading_prefix=True)
    check_runtime_coverage()
    checked = {name for _, _, name in pairs} | {
        'renderer-smoke.md', 'bundle-lint.md', 'check-mirrors.md',
        'watch-cron.md', 'rule-table.md', 'skill-lint.md', 'eval-scan.md',
        'reply-lint.md', 'proc-check.md'}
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

EOF::PSTACK_BACKUP_CHECK_MIRRORS
