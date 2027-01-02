---
title: "bundle-lint ── push 前ゲートの鏡"
version: v013
canonical_path: "ai/agents/muse/pstack-backup/bundle-lint.md"
role: "Mirror of the local pre-push gate ~/workspace/tools/bundle_lint.py (canonical original stays local). The gate is a standard step of the verify_repo_writes skill: every staged bundle passes it before push."
status: "mirror / restore by copying the fenced script back to ~/workspace/tools/bundle_lint.py"
created: "2026-12-01"
updated: "2027-01-02"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::PSTACK_BACKUP_BUNDLE_LINT::v013"
---

# bundle-lint ── push 前ゲート

push の前に束を機械検査するゲート。検査は5点＋skills ゾーン ── 全パスが ai/agents/muse 配下（skills ゾーンは共有検査のみ）／front matter（version、expected_eof）と末尾マーカーの一致／版数が repo 現行より厳密に前進／旧住所への live 参照なし（履歴の言及は対象外）／バイナリ混入なし（制御バイト検査）。ALL PASS のときだけ push する。標準手順としての位置づけは verify_repo_writes スキルの「Gate the bundle before you push」節。

初日の仕事（2026-12-01）: 試運転で、移行記録 v004・v005 の front matter の expected_eof が v002 のまま陳腐化している本物の欠陥を検出した。修正は移行記録 v006 として保存済み。

2026-12-02 の /interrogate 検査と修正: 別家系の Codex にゲート自身を攻撃させ、裏づけ済みの欠陥7件（repo 側の版が解析不能だと版前進チェックが静かに消える／front matter の実在を見ていない／.md 以外は無検査／版番号のない EOF が素通り／チルダ囲みフェンスを剥がさない／不正 UTF-8 でゲート全体が落ちる／引数省略でトレースバック）をすべて修正した。回帰確認は攻撃用フィクスチャ全10束＋単体確認で実施し、全件の修正を出力で裏づけた。この鏡は修正後の v006。

依存の宣言（2026-12-03）: このゲートは front matter の解析に PyYAML（yaml モジュール）を必要とする。本機の python3 には同梱済み（6.0.1、2026-12-02 実測）。読み込めない環境では弱い解析へ静かに降格せず、理由を名指しして停止する。

2026-12-03 の第2ラウンド修正: 変更後のゲートへの遡及 /interrogate（新ルール「検証器自身への変更が発動条件」の初回遡及実施）で裏づけられた新規6群を修正した ── front matter は正規表現をやめて実 YAML パーサで解析／フェンス処理は CommonMark の線引き（3空白まで・閉じフェンスに接尾辞なし・引用ブロック対応・4空白インデントはコード）に従い Markdown のみに適用／版番号は10桁上限／読み取りエラーはファイル単位で捕捉。回帰はフィクスチャ全20束＋実物ファイル8件（同版は前進なしで不合格、版上げは合格）で確認済み。

2026-12-08 の拡張（Skill LANE、Case 008）: 検査域に skills ゾーンが加わった ── skills/ 配下のファイルは家の記録とは別の形として、パスの域と共有検査のみを受ける。この拡張で local が先行し、鏡との DRIFT が続いていた。2026-12-11、Decision-pstack-20261211-1 行2（YusukeJP の判断）により pstack LANE が席を越えて同期し、この鏡は拡張後の v012。

使い方: `python3 ~/workspace/tools/bundle_lint.py <bundle_dir>`（束のディレクトリは repo パスを写した構造）。終了コード 0 = 全合格、1 = 不合格あり。取得は raw 経由（API 枠を使わない）。取得失敗は UNKNOWN としてゲートを落とす ──「新規扱い」で通すことはしない（v002）。検査4はフェンス内コードを走査しない ── 引用されたコードは文書であり live 参照ではない。フェンスの除去は行単位で、開きフェンス以上のバッククォート数で閉じる。この鏡のフェンスは4つのバッククォート ── スクリプト自身が三連バッククォートを含むため、3つでは途中で閉じてしまう（v004）。


2027-01-02 の同期（pstack LANE）: この鏡は 2027-01-01 の登録コピー拡張（GitHub LANE）から local が先行したまま未同期だった。本同期で現行 local に合わせる ── 登録コピーに加え、Grok 5 性能プロンプト展開 A2 の「版取得の一括並列先行取得」（repo_file の直列 curl を main() 冒頭の1プロセス並列取得へ。分類 ok/absent/unknown は従来と同一、出力は実走・フィクスチャ全件でバイト同一を確認）を含む。

````python
#!/usr/bin/env python3
"""bundle_lint.py — pre-push gate for repo bundles (pstack LANE, 2026-12-01).

Usage: python3 bundle_lint.py <bundle_dir>
The bundle dir mirrors repo paths (files under <bundle_dir>/ai/agents/muse/...
or, since 2026-12-08, under <bundle_dir>/skills/...).

Dependency: PyYAML (the yaml module), used to parse front matter. It is
part of this machine's python3 image (6.0.1, verified 2026-12-02). If the
module cannot be imported, this gate stops immediately and says so —
it never falls back to a weaker parser silently.

Checks (per .md file):
  1. Path is under ai/agents/muse/ (the free-change zone).
  2. A front-matter block exists: the file opens with a --- line at
     column 0 and the block closes with another column-0 --- line. The
     block is parsed as YAML; version + expected_eof are read from the
     parsed mapping (comments, quoting and escapes follow YAML, because
     a real parser reads them). The file's last non-empty line equals
     expected_eof. An expected_eof carrying a version suffix (at most
     10 digits) must match the front-matter version; a version-less
     expected_eof is also accepted — since YusukeJP's 2026-12-21 EOF
     notation the version lives in the front matter only, and the
     exact-match against the EOF line still binds the two.
  3. Version is strictly greater than the version currently on repo main
     (a new file passes as NEW). Equal or lower fails — re-pushing the
     same version is exactly what this gate exists to stop. If the repo
     file's version cannot be parsed, that fails too: an unverifiable
     advance is not a pass.
  4. No live references to the old address: canonical_path must start
     with ai/agents/muse/, and no blob/main/agents/muse/ URLs in prose.
     Prose means the text outside fenced code and outside the front
     matter: fenced blocks (backtick or tilde fences, indented at most
     3 spaces; a closing fence carries no info string; blockquote
     prefixes are stripped before detection; a fence opened inside a
     blockquote ends where the quote ends) are excluded, and so is
     the front-matter block — it is parsed structurally, its comments
     are not references, and canonical_path carries its own check.
     Declared limitation: a URL in an arbitrary front-matter string
     field is not scanned.
     Indented code is NOT excluded (round 3): an indented continuation
     of a paragraph or list item is prose, and no line-based rule can
     tell it from an indented code block — code examples belong in
     fences (house style), and an old-address example in indented code
     will fail. Historical prose mentions of the old address are
     records, not references, and pass. Known limitation: fences nested
     inside list items are not specially handled.
  5. No binary content: the repo holds text records only (house rule,
     2026-11-27). The test is the byte content itself, not the
     extension: a file fails when its bytes carry a NUL or any C0
     control byte other than TAB, LF, FF and CR, or a DEL — bytes that
     UTF-8 text records do not use. A .md carrying a NUL fails, and a
     binary file renamed to .txt fails the same way (round 6: a raw
     PGM whose bytes were all printable-or-high UTF-8 passed the
     NUL-only test; the control-byte test closes that). Declared
     limit: the test is a heuristic over byte values — a binary format
     crafted to avoid control bytes entirely would pass it; the rule
     it enforces exactly is "UTF-8 text without control bytes", which
     is the house's actual format. (A file that is not valid UTF-8
     also fails, under the read rule below.)

Non-.md files get checks 1, 4 and 5 only, and their text is scanned raw —
fence rules are a Markdown concept and are never applied to them (an
.html file has no fences to hide behind).

Skills zone (added 2026-12-08, Skill LANE Case 008): a bundle may also
carry files under skills/. Skill files are not house records — they
carry no version or EOF marker, and their front matter is the skill
loader's, not this gate's. For a path under skills/, check 1 accepts
the skills zone; checks 4 and 5 apply unchanged (a live link to the
old address is wrong in a skill too, and the repo holds text only);
checks 2 and 3 do not apply. Instead, a SKILL.md must open with a
front-matter mapping whose name is a non-empty string equal to its
folder's name and whose description is a non-empty string — the two
fields every reader of the federation relies on. Other Markdown files
in the zone (README.md and friends) carry no front matter by design
and get the shared checks only. No version advance is checked: skills
have no version to advance.

Registered copies (added 2027-01-01, GitHub LANE, design
bundle-lint-registered-copies-design_v001): a mirror bundle may carry
registered copies — files whose original lives locally and whose repo
form is a restoration mirror, byte-identical to the original. Framing
such a file with house front matter would destroy the sha256 identity
that makes it a mirror, so a declared copy forms a third class beside
the house and skills zones. The class exists ONLY by declaration: a
file named registered-copies.tsv at the bundle root (never pushed —
it sits outside every zone path), one line per copy with four
tab-separated fields: repo path, sha256 prefix (at least 16 hex
digits), the original's location, and the preparing LANE. For a
declared copy the shared checks (1 path, 4 old address, 5 binary)
apply unchanged; checks 2 and 3 do not. In their place: the staged
file's sha256 must start with the declared prefix, and the file must
not carry a HOUSE front-matter frame (a leading block holding both
version and expected_eof) — a house-framed "copy" is an adaptation,
not a copy, and takes the normal house path. A leading block without
that signature is the original's own format (a cron body, say) and
is no obstacle: the hash, not the shape, is the anchor. The
declaration is per
bundle and per file: it never carries over, a declared path missing
from the bundle fails, an undeclared unframed file fails exactly as
before, and a malformed declaration file fails the whole gate (no
silent fallback to a weaker reading — the same discipline as the
PyYAML requirement above).

A file that cannot be read, or is not valid UTF-8, fails as a file
problem; the gate still prints its RESULT line. Missing arguments print
usage, exit 1.

Exit code 0 = all pass, 1 = any fail.

Fetch route (fixed 2026-12-01): the current repo file is read from
raw.githubusercontent.com, NOT the unauthenticated REST API — the shared-IP
API quota (60/hour) was exhausted by a day of checks. Raw can lag behind
main; if check 3 fails unexpectedly, confirm the repo version through the
GitHub connector before concluding. A failed fetch is UNKNOWN and fails
the gate — it is never silently treated as "new file".

Fix history: 2026-12-02 round 1, the seven defects found by the first
/interrogate pass (Codex, orchestrated from the TOWER) were fixed.
2026-12-03 round 2, the six further groups found by the retrospective
/interrogate of the rewritten gate: front matter is now parsed with a
real YAML parser instead of regular expressions; fence handling follows
CommonMark lines and applies to Markdown only; version digits are
bounded; read errors are caught per file. Regression fixtures for both
rounds live in ~/workspace/codex-experiment/interrogate/fixtures/.
2026-12-03 round 3, the five further problems found after the PyYAML
rewrite, plus one of the same type the TOWER measured directly: the
indented-code exclusion is removed (it hid prose continuations);
fence state no longer crosses a blockquote boundary; parser failure
of any kind (including RecursionError) is a per-file failure, never
a dead gate; duplicate YAML keys are refused by a dedicated loader;
a non-string canonical_path fails instead of skipping the check; and
a curl that cannot be started makes the fetch UNKNOWN, not a crash.
Fixtures: the rounds' fixture directories under
~/workspace/codex-experiment/interrogate/.
2026-12-03 round 4, the five problems found in the round-3 mechanisms
themselves: the blockquote boundary is now asymmetric (only a fence
opened inside a quote ends at the boundary; quoted lines inside a
prose fence are literal content); the duplicate-key loader exempts
the merge key by its correct tag (2002:merge), restoring valid YAML
the round-3 scan had regressed; a tab after a blockquote marker is
accepted as the marker's blank; the front-matter block is excluded
from the prose scan; and a curl transfer failure (nonzero exit) is
UNKNOWN, its trailer untrusted.
2026-12-04 round 5, the seven problems found in the round-4
mechanisms, all false PASSes: blockquote nesting is tracked as a
depth (a literal > among fence content can no longer pose as a
marker, and the closer is judged at the fence's own depth); a
backtick fence's info string may not contain a backtick (the rule
check_mirrors learned in its round 2, now applied here too); tabs
expand to tab stops before column reasoning; the closing fence's
tail forgives only spaces and tabs, not Unicode whitespace; merge
sources are scanned recursively for duplicate keys; at most one
merge key per mapping; and the EOF comparison uses the raw last
line (the strictness check_mirrors adopted in its round 2).
2026-12-08 skills zone (Skill LANE, Case 008, on YusukeJP's
instruction after Case 006's bundle stopped at this gate): paths
under skills/ form a second zone with the skill format's own rules
(a SKILL.md's name must equal its folder and carry a description);
house-zone behaviour is unchanged, and the gate's regression
fixtures for the house zone still decide its house rules.
2027-01-01 registered copies (GitHub LANE, on YusukeJP's ignition;
design bundle-lint-registered-copies-design_v001, grounded in the
PR #356 mirror bundle whose five verbatim copies this gate could
only fail): a third class beside the house and skills zones —
declaration by registered-copies.tsv at the bundle root, sha256
prefix as the pass anchor, front matter on a declared copy refused,
shared checks unchanged, fail-closed throughout. Fixtures: the six
cases in ~/workspace/github-lane-watch/fixtures-bundle-lint/.
2027-01-02 batched version fetches (pstack LANE, Grok 5 perf prompts
rollout A2; the check_mirrors trial's shape applied to this gate):
check 3 needs one repo fetch per house-zone Markdown file, and the
fetches have no order dependence — only the report lines do. The
original ran them strictly serially, one curl process and one
connection setup per file (~0.36s each on this machine's route, the
bulk of the runtime). main() now prefetches every path the checks
can ask for in a single parallel curl process before the per-file
loop; repo_file() answers from that per-run cache, and any path not
in the batch falls back to the original serial fetch. The per-file
three-state classification (ok / absent / unknown) is exactly the
original's — see _prefetch_repo_files.
"""
import hashlib, pathlib, re, subprocess, sys

try:
    import yaml
except ImportError:
    print('FATAL: bundle_lint requires PyYAML (the "yaml" module) to parse '
          'front matter, and it is not importable by this python3. '
          'Install PyYAML or run with the platform image python3. '
          'The gate does not fall back to a weaker parser.',
          file=sys.stderr)
    sys.exit(1)

OLD_ADDR = 'blob/main/agents/muse/'
DELIM = re.compile(r'^---[ \t]*\r?$')
VERSION_RE = re.compile(r'^v(\d{1,10})$')

_prefetch_cache = {}

_REPO_RAW = 'https://raw.githubusercontent.com/yusukefujiijp/ai-project/main/'


def _prefetch_repo_files(paths):
    """Fetch every path check 3 can ask for, in one parallel curl.

    Fills _prefetch_cache with the same (status, text) repo_file
    would have returned per path: 'ok' with the decoded body on
    HTTP 200, 'absent' on 404, 'unknown' otherwise — a curl that
    cannot start makes every path 'unknown', exactly as the serial
    fetch made each one 'unknown'; a path whose status marker never
    arrives is 'unknown' too, never a guessed body. Each body goes
    to its own file (assigned by job order, so bodies cannot
    interleave) and each transfer's HTTP status arrives in a
    write-out marker keyed by its URL, so completion order does not
    matter. Bodies are decoded utf-8/replace, as the serial fetch
    decoded its stdout.
    """
    import tempfile
    unknown = {p: ('unknown', None) for p in paths}
    if not paths:
        return
    with tempfile.TemporaryDirectory() as td:
        cmd = ['curl', '-sL', '--parallel', '--parallel-max', '12',
               '-w', '\n@@BL@@%{url}@@%{http_code}@@\n']
        files = {}
        for i, path in enumerate(paths):
            fp = f'{td}/{i}'
            files[_REPO_RAW + path] = (path, fp)
            cmd += ['-o', fp, _REPO_RAW + path]
        try:
            r = subprocess.run(cmd, capture_output=True)
        except OSError:
            _prefetch_cache.update(unknown)
            return
        codes = {}
        for m in re.finditer(r'@@BL@@(.*?)@@(\d{3})@@',
                             r.stdout.decode('utf-8', 'replace')):
            codes[m.group(1)] = m.group(2)
        for url, (path, fp) in files.items():
            code = codes.get(url)
            if code == '200':
                try:
                    body = pathlib.Path(fp).read_bytes().decode(
                        'utf-8', 'replace')
                except OSError:
                    _prefetch_cache[path] = ('unknown', None)
                    continue
                _prefetch_cache[path] = ('ok', body)
            elif code == '404':
                _prefetch_cache[path] = ('absent', None)
            else:
                _prefetch_cache[path] = ('unknown', None)


def repo_file(path):
    """Return (status, text): status is 'ok', 'absent', or 'unknown'.

    If curl cannot even be started (missing binary, broken PATH), the
    fetch is UNKNOWN — the gate fails that file's advance check rather
    than dying with a traceback and no RESULT line.

    Answers from the per-run prefetch cache when main() filled it
    (see _prefetch_repo_files); a path outside the batch takes the
    original serial fetch below, unchanged.
    """
    if path in _prefetch_cache:
        return _prefetch_cache[path]
    try:
        r = subprocess.run(['curl', '-sL', '-w', '\n%{http_code}',
                            f'https://raw.githubusercontent.com/yusukefujiijp/ai-project/main/{path}'],
                           capture_output=True)
    except OSError:
        return 'unknown', None
    if r.returncode != 0:
        # curl ran but the transfer failed (interruption, DNS, TLS):
        # the trailer cannot be trusted, so the fetch is UNKNOWN —
        # the counterpart of "curl could not start" above.
        return 'unknown', None
    out = r.stdout.decode('utf-8', 'replace')
    body, _, code = out.rpartition('\n')
    if code == '200':
        return 'ok', body
    if code == '404':
        return 'absent', None
    return 'unknown', None

def parse_front_matter(text):
    """Return (mapping, error): the leading front-matter block as YAML.

    Delimiters count only at column 0, so an indented --- is content,
    and a --- inside a block scalar (whose lines are indented) cannot
    close the block early. Any YAML error is reported, never guessed at.
    """
    lines = text.split('\n')
    if not lines or not DELIM.match(lines[0]):
        return None, 'no front matter block'
    for i in range(1, len(lines)):
        if DELIM.match(lines[i]):
            block = '\n'.join(lines[1:i])
            break
    else:
        return None, 'front matter block never closes'
    try:
        data = yaml.load(block, Loader=_UniqueKeyLoader)
    except Exception:
        # YAMLError, and also the parser's own failure modes on hostile
        # input (e.g. RecursionError from pathological nesting): any of
        # them means "not parseable", a per-file failure — the gate
        # itself must never die without its RESULT line.
        return None, 'front matter is not valid YAML'
    if not isinstance(data, dict):
        return None, 'front matter is not a mapping'
    return data, None


class _UniqueKeyLoader(yaml.SafeLoader):
    """SafeLoader that refuses duplicate mapping keys.

    Plain safe_load silently keeps the last value, so a file declaring
    `version` twice would be checked against a value nobody declared
    on purpose. A duplicate is invalid input for a gate: fail it.
    """

    def construct_mapping(self, node, deep=False):
        self._scan_mapping(node)
        return super().construct_mapping(node, deep=deep)

    def _scan_mapping(self, node):
        seen, merges = [], 0
        for key_node, val_node in node.value:
            if key_node.tag == 'tag:yaml.org,2002:merge':
                # The merge key '<<' is not a literal key (PyYAML tags
                # it 2002:merge), and merged-in keys are never counted
                # as duplicates of an explicit key — explicit wins,
                # per the spec. But the exemption is not a blind spot:
                # at most ONE merge key per mapping (the canonical
                # multi-source form is one '<<' with a sequence), and
                # each merge SOURCE is scanned recursively — a source
                # is spliced into the parent without ever passing
                # through construct_mapping itself, so duplicates
                # inside it would otherwise never be seen.
                merges += 1
                if merges > 1:
                    raise yaml.YAMLError('more than one merge key in one mapping')
                sources = (val_node.value if isinstance(val_node, yaml.SequenceNode)
                           else [val_node])
                for src in sources:
                    if isinstance(src, yaml.MappingNode):
                        self._scan_mapping(src)
                continue
            key = self.construct_object(key_node, deep=True)
            try:
                hash(key)
            except TypeError:
                continue  # unhashable keys fail later, in the mapping build
            if key in seen:
                raise yaml.YAMLError(f'duplicate key in front matter: {key!r}')
            seen.append(key)

def version_of(fm):
    """Version integer from a parsed front-matter mapping, or None."""
    if not fm:
        return None
    v = fm.get('version')
    if not isinstance(v, str):
        return None
    m = VERSION_RE.match(v.strip())
    return int(m.group(1)) if m else None

def str_of(fm, key):
    if not fm:
        return None
    v = fm.get(key)
    return v if isinstance(v, str) else None

def advance_problem(ver, status, cur_text):
    """Check 3 as a pure function: a problem string, or None to pass."""
    if status == 'unknown':
        return 'repo fetch failed (UNKNOWN) — version advance unverified; confirm via the connector'
    if status == 'absent':
        return None  # genuinely new file, nothing to advance over
    cur_fm, err = parse_front_matter(cur_text)
    cver = version_of(cur_fm) if err is None else None
    if cver is None:
        return 'repo version unparseable — version advance unverified; confirm via the connector'
    if ver <= cver:
        return f'version v{ver:03d} not advanced over repo v{cver:03d} (already pushed?)'
    return None

def _unquote_block(line):
    """Strip leading blockquote markers (up to 3 spaces, >, one blank).

    The blank after > may be a space or a tab — CommonMark accepts a
    tab there, so '>\t```' opens a fence inside the quote just as
    '> ```' does.
    """
    s = line
    while True:
        m = re.match(r'^[ ]{0,3}>[ \t]?', s)
        if not m:
            return s
        s = s[m.end():]

def _quote_depth(line):
    """How many blockquote markers lead this line (0 = not quoted)."""
    depth, s = 0, line
    while True:
        m = re.match(r'^[ ]{0,3}>[ \t]?', s)
        if not m:
            return depth
        depth += 1
        s = s[m.end():]

def _unquote_n(line, n):
    """Strip at most n leading blockquote markers."""
    s = line
    for _ in range(n):
        m = re.match(r'^[ ]{0,3}>[ \t]?', s)
        if not m:
            break
        s = s[m.end():]
    return s


def _fm_block_lines(text):
    """How many leading lines form the front-matter block (0 if none).

    The block is the column-0 --- line through its closing --- line.
    A block that never closes has no well-defined extent and returns
    0, so the caller scans the whole text (the safe direction; the
    file fails the front-matter check anyway).
    """
    lines = text.split('\n')
    if not lines or not DELIM.match(lines[0]):
        return 0
    for i in range(1, len(lines)):
        if DELIM.match(lines[i]):
            return i + 1
    return 0


def prose_of_md(text):
    """The prose of a Markdown text: fenced code removed, line by line.

    Fences (backtick runs or tilde runs) open with at most 3 leading
    spaces and may carry an info string (a backtick fence's info may
    not itself contain a backtick); a closing fence uses the same
    marker, is at least as long, and carries nothing after it but
    spaces and tabs. Blockquote nesting is tracked as a DEPTH, not a
    boolean: a fence remembers the depth at which it opened; a line
    of lesser depth ends its container (and the fence with it), a
    line of greater depth is literal content, and at equal depth the
    closer is judged on the line unquoted by exactly that depth.
    Tabs are expanded to tab stops of 4 before any of this, so
    column arithmetic follows CommonMark.

    Indented code is NOT excluded (round 3, decided with the LANE):
    an indented line that continues a paragraph or a list item is
    prose in CommonMark, and a line-based rule cannot tell it apart
    from an indented code block — the old exclusion hid live links in
    exactly those lines. House style writes code examples in fences;
    an old-address example placed in indented code will fail this
    gate, so fence it. Known limitation: fences nested inside list
    items are not specially handled, and a change of blockquote depth
    (not just quoted / not-quoted) is not treated as a boundary.
    """
    out, fence_char, fence_len, fence_depth = [], None, 0, 0
    for raw0 in text.split('\n'):
        # Tabs expand to tab stops of 4 BEFORE any column reasoning:
        # a tab after a quote marker advances to the next multiple
        # of 4, so what follows it can sit at indent 4 (indented
        # code), not at the 2 the raw characters suggest.
        raw = raw0.expandtabs(4)
        depth = _quote_depth(raw)
        if fence_char is not None and depth != fence_depth:
            if depth > fence_depth:
                # A more deeply quoted line inside the fence is
                # literal content: its extra markers are code, never
                # structure. (Depth, not a quoted boolean — a literal
                # > among the content must not pose as a marker.)
                continue
            # A less deeply quoted line: the container that held the
            # fence has ended, so the fence ends with it; the line
            # itself is processed fresh below.
            fence_char, fence_len = None, 0
        if fence_char is not None:
            # Same depth as the opener: only a closing fence matters,
            # judged on the line unquoted by exactly the fence's own
            # depth. The closer's tail may hold spaces and tabs only
            # (str.strip() would also forgive a nonbreaking space,
            # which CommonMark counts as content).
            line = _unquote_n(raw, fence_depth)
            stripped = line.lstrip(' ')
            if len(line) - len(stripped) <= 3 and stripped.startswith(fence_char * 3):
                run = len(stripped) - len(stripped.lstrip(fence_char))
                if run >= fence_len and stripped[run:].strip(' \t') == '':
                    fence_char, fence_len = None, 0
            continue
        line = _unquote_block(raw)
        stripped = line.lstrip(' ')
        indent = len(line) - len(stripped)
        marker = None
        if stripped.startswith('```'):
            marker = '`'
        elif stripped.startswith('~~~'):
            marker = '~'
        if marker is not None and indent <= 3:
            run = len(stripped) - len(stripped.lstrip(marker))
            rest = stripped[run:]
            if marker == '`' and '`' in rest:
                pass  # not a fence: a backtick fence's info string
                      # may not contain a backtick (CommonMark)
            else:
                fence_char, fence_len, fence_depth = marker, run, depth
                continue
        out.append(line)
    return '\n'.join(out)

DECL_NAME = 'registered-copies.tsv'

def load_declarations(root):
    """Read the bundle's registered-copy declarations, if any.

    Return (declarations, error): declarations maps repo path ->
    sha256 prefix (lowercase, at least 16 hex digits). The file is
    the gate's own input, never bundle content: it sits at the
    bundle root, outside every zone path, and is never pushed. A
    malformed file is an error, never a weaker reading — the class
    exists only by a declaration this gate can fully parse.
    """
    decl_file = root / DECL_NAME
    if not decl_file.is_file():
        return {}, None
    try:
        text = decl_file.read_bytes().decode('utf-8')
    except (OSError, UnicodeDecodeError) as e:
        return None, f'{DECL_NAME} cannot be read as UTF-8 ({e})'
    declarations = {}
    for lineno, line in enumerate(text.split('\n'), 1):
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        fields = [f.strip() for f in line.split('\t')]
        if len(fields) < 4:
            return None, (f'{DECL_NAME} line {lineno}: expected 4 tab-separated '
                          'fields (path, sha256 prefix, original, preparing LANE)')
        path, prefix = fields[0], fields[1].lower()
        if not path.startswith('ai/agents/muse/'):
            return None, (f'{DECL_NAME} line {lineno}: path outside the house '
                          f'zone: {path} (a declaration cannot widen the zones)')
        if len(prefix) < 16 or any(c not in '0123456789abcdef' for c in prefix):
            return None, (f'{DECL_NAME} line {lineno}: sha256 prefix must be at '
                          f'least 16 hex digits: {fields[1]!r}')
        if path in declarations:
            return None, f'{DECL_NAME} line {lineno}: duplicate declaration for {path}'
        declarations[path] = prefix
    return declarations, None

def main(bundle):
    root = pathlib.Path(bundle)
    if not root.is_dir():
        print(f'bundle dir not found: {bundle}', file=sys.stderr)
        return 1
    declarations, decl_err = load_declarations(root)
    if decl_err is not None:
        print(f'FAIL {DECL_NAME}: {decl_err}')
        print('RESULT: 1 FILE(S) FAILED')
        return 1
    files = sorted(p for p in root.rglob('*')
                   if p.is_file() and str(p.relative_to(root)) != DECL_NAME)
    if not files:
        print('NO FILES'); return 1
    # Batch the version fetches up front (see _prefetch_repo_files):
    # every house-zone Markdown file that is not a declared copy can
    # reach repo_file() in check 3; fetching a superset is harmless
    # (an unused result decides nothing), and the report lines still
    # print in the loop's original order.
    _prefetch_repo_files([str(f.relative_to(root)) for f in files
                          if str(f.relative_to(root)).startswith(
                              'ai/agents/muse/')
                          and f.suffix == '.md'
                          and str(f.relative_to(root)) not in declarations])
    fails = 0
    seen_copies = set()
    for f in files:
        rel = str(f.relative_to(root))
        problems = []
        # 1. path zone (every file in the bundle): the house zone
        # (ai/agents/muse/) and the skills zone (skills/), each with
        # its own format rules below. Any other path is outside every
        # zone this gate knows.
        if rel.startswith('ai/agents/muse/'):
            zone = 'house'
        elif rel.startswith('skills/'):
            zone = 'skills'
        else:
            zone = None
            problems.append('path outside ai/agents/muse/ and skills/')
        is_copy = rel in declarations
        if is_copy:
            seen_copies.add(rel)
        text = None
        try:
            raw = f.read_bytes()
        except OSError as e:
            problems.append(f'cannot read file ({e.strerror or e})')
            raw = None
        if raw is not None:
            # 5. binary content (the repo holds text records only):
            # NUL, C0 controls other than TAB/LF/FF/CR, and DEL are
            # the binary markers, whatever the extension (round 6).
            if any(b < 0x09 or b == 0x0B or 0x0E <= b <= 0x1F or b == 0x7F
                   for b in raw):
                problems.append('binary content (control bytes present; the repo holds text records only)')
            try:
                text = raw.decode('utf-8')
            except UnicodeDecodeError:
                problems.append('file is not valid UTF-8')
        if text is not None:
            # 4. live old-address references (every text file). For
            # Markdown, the front-matter block is excluded from the
            # scan (round 4): front matter is parsed structurally,
            # its comments are not references, and the one field that
            # carries an address (canonical_path) has its dedicated
            # check below. Declared limitation: a URL written into an
            # arbitrary front-matter string field is not scanned.
            if f.suffix == '.md':
                body = '\n'.join(text.split('\n')[_fm_block_lines(text):])
                prose = prose_of_md(body)
            else:
                prose = text
            if OLD_ADDR in prose:
                problems.append('live blob/main link to the old address')
        if is_copy and raw is not None and text is not None:
            # Registered copy: the sha256 identity with the original
            # is the pass anchor, and the file must carry no house
            # frame — a framed "copy" is an adaptation and takes the
            # normal house path below, never this class. Checks 2
            # (frame/EOF) and 3 (version advance) do not apply; the
            # shared checks (1, 4, 5) have already run above.
            digest = hashlib.sha256(raw).hexdigest()
            if not digest.startswith(declarations[rel]):
                problems.append(f'sha256 mismatch with the declaration: file '
                                f'hashes to {digest[:16]}, declared '
                                f'{declarations[rel][:16]}')
            if f.suffix == '.md':
                copy_fm, copy_fm_err = parse_front_matter(text)
                if copy_fm_err is None and 'version' in copy_fm \
                        and 'expected_eof' in copy_fm:
                    problems.append('declared registered copy carries a house '
                                    'front-matter frame (version + expected_eof) '
                                    '— a framed copy is an adaptation; use the '
                                    'normal house path')
                elif copy_fm_err not in (None, 'no front matter block'):
                    problems.append(f'declared registered copy opens with an '
                                    f'unreadable frame ({copy_fm_err})')
        if f.suffix == '.md' and text is not None and zone == 'skills':
            # Skills zone: a SKILL.md carries the loader's front
            # matter (name + description); other Markdown files in
            # the zone carry none by design. The shared checks (4 and
            # 5) have already run above.
            if f.name == 'SKILL.md':
                fm, fm_err = parse_front_matter(text)
                if fm_err is not None:
                    problems.append(fm_err)
                else:
                    name = fm.get('name')
                    desc = fm.get('description')
                    folder = pathlib.PurePosixPath(rel).parent.name
                    if not isinstance(name, str) or not name.strip():
                        problems.append('skill has no name in front matter')
                    elif name.strip() != folder:
                        problems.append(f'skill name "{name.strip()}" != folder "{folder}"')
                    if not isinstance(desc, str) or not desc.strip():
                        problems.append('skill has no description in front matter')
        if f.suffix == '.md' and text is not None and zone != 'skills' and not is_copy:
            fm, fm_err = parse_front_matter(text)
            # 2. front matter + EOF
            ver = version_of(fm)
            eof_expected = str_of(fm, 'expected_eof')
            lines = [l for l in text.split('\n') if l.strip()]
            # The comparison is against the RAW line, exactly as
            # declared ("the last non-empty line equals expected_eof"):
            # strip() decides emptiness only — a marker padded with
            # spaces is not the marker.
            last = lines[-1] if lines else ''
            if fm_err is not None:
                problems.append(fm_err)
            if ver is None:
                problems.append('no version in front matter')
            if eof_expected is None:
                problems.append('no expected_eof in front matter')
            elif last != eof_expected:
                if last == eof_expected + '\r':
                    problems.append('EOF line ends with CR (CRLF line endings; the house writes LF)')
                else:
                    problems.append(f'EOF mismatch: last line is "{last[:60]}"')
            else:
                mv = re.search(r'v(\d{1,10})\s*$', eof_expected)
                if not mv:
                    # Version-less EOF (YusukeJP, 2026-12-21): the version
                    # lives in the front matter only. The exact-match check
                    # above already binds expected_eof to the EOF line, and
                    # the version-advance check below still applies.
                    pass
                elif ver is not None and int(mv.group(1)) != ver:
                    problems.append(f'EOF version v{mv.group(1)} != front matter v{ver}')
            # 4 (cont). canonical_path, from the front matter only.
            # Absence is fine (not every file declares one); a present
            # but non-string value, or one pointing outside the new
            # address, is a failure — symmetric with version and
            # expected_eof, whose wrong types are refused too.
            if fm is not None and 'canonical_path' in fm:
                cp = fm.get('canonical_path')
                if not isinstance(cp, str):
                    problems.append('canonical_path is not a string')
                elif not cp.startswith('ai/agents/muse/'):
                    problems.append(f'canonical_path points outside the new address: {cp}')
            # 3. version advance (needs the repo; checked after local checks)
            if ver is not None:
                status, cur = repo_file(rel)
                problem = advance_problem(ver, status, cur)
                if problem:
                    problems.append(problem)
        if problems:
            fails += 1
            print(f'FAIL {rel}: ' + '; '.join(problems))
        elif is_copy:
            print(f'PASS {rel} (registered copy: sha256 '
                  f'{declarations[rel][:16]} verified)')
        elif f.suffix == '.md':
            if zone == 'skills':
                print(f'PASS {rel} (skills zone)')
            else:
                fm, _ = parse_front_matter(text)
                print(f'PASS {rel} (v{version_of(fm):03d})')
        else:
            print(f'PASS {rel} (non-md: address + binary checks only)')
    for path in sorted(set(declarations) - seen_copies):
        fails += 1
        print(f'FAIL {path}: declared as a registered copy in {DECL_NAME} '
              'but absent from the bundle')
    print('RESULT:', 'ALL PASS' if fails == 0 else f'{fails} FILE(S) FAILED')
    return 0 if fails == 0 else 1

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('usage: bundle_lint.py <bundle_dir>', file=sys.stderr)
        sys.exit(1)
    sys.exit(main(sys.argv[1]))
````

EOF::PSTACK_BACKUP_BUNDLE_LINT::v013
