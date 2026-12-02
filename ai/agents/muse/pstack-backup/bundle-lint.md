---
title: "bundle-lint ── push 前ゲートの鏡"
version: v006
canonical_path: "ai/agents/muse/pstack-backup/bundle-lint.md"
role: "Mirror of the local pre-push gate ~/workspace/tools/bundle_lint.py (canonical original stays local). The gate is a standard step of the verify_repo_writes skill: every staged bundle passes it before push."
status: "mirror / restore by copying the fenced script back to ~/workspace/tools/bundle_lint.py"
created: "2026-12-01"
updated: "2026-12-01"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::PSTACK_BACKUP_BUNDLE_LINT::v006"
---

# bundle-lint ── push 前ゲート

push の前に束を機械検査するゲート。検査は4点 ── 全パスが ai/agents/muse 配下／front matter（version、expected_eof）と末尾マーカーの一致／版数が repo 現行より厳密に前進／旧住所への live 参照なし（履歴の言及は対象外）。ALL PASS のときだけ push する。標準手順としての位置づけは verify_repo_writes スキルの「Gate the bundle before you push」節。

初日の仕事（2026-12-01）: 試運転で、移行記録 v004・v005 の front matter の expected_eof が v002 のまま陳腐化している本物の欠陥を検出した。修正は移行記録 v006 として保存済み。

2026-12-02 の /interrogate 検査と修正: 別家系の Codex にゲート自身を攻撃させ、裏づけ済みの欠陥7件（repo 側の版が解析不能だと版前進チェックが静かに消える／front matter の実在を見ていない／.md 以外は無検査／版番号のない EOF が素通り／チルダ囲みフェンスを剥がさない／不正 UTF-8 でゲート全体が落ちる／引数省略でトレースバック）をすべて修正した。回帰確認は攻撃用フィクスチャ全10束＋単体確認で実施し、全件の修正を出力で裏づけた。この鏡は修正後の v006。

使い方: `python3 ~/workspace/tools/bundle_lint.py <bundle_dir>`（束のディレクトリは repo パスを写した構造）。終了コード 0 = 全合格、1 = 不合格あり。取得は raw 経由（API 枠を使わない）。取得失敗は UNKNOWN としてゲートを落とす ──「新規扱い」で通すことはしない（v002）。検査4はフェンス内コードを走査しない ── 引用されたコードは文書であり live 参照ではない。フェンスの除去は行単位で、開きフェンス以上のバッククォート数で閉じる。この鏡のフェンスは4つのバッククォート ── スクリプト自身が三連バッククォートを含むため、3つでは途中で閉じてしまう（v004）。

````python
#!/usr/bin/env python3
"""bundle_lint.py — pre-push gate for repo bundles (pstack LANE, 2026-12-01).

Usage: python3 bundle_lint.py <bundle_dir>
The bundle dir mirrors repo paths (files under <bundle_dir>/ai/agents/muse/...).

Checks (per .md file):
  1. Path is under ai/agents/muse/ (the free-change zone).
  2. A front-matter block (the leading --- ... --- section) exists and holds
     version + expected_eof; the file's last non-empty line equals
     expected_eof; expected_eof ends with a version and it matches the
     front-matter version. Keys written in the body do not count.
  3. Version is strictly greater than the version currently on repo main
     (a new file passes as NEW). Equal or lower fails — re-pushing the same
     version is exactly what this gate exists to stop. If the repo file's
     version cannot be parsed, that fails too: an unverifiable advance is
     not a pass.
  4. No live references to the old address: canonical_path must start with
     ai/agents/muse/, and no blob/main/agents/muse/ URLs outside fenced
     code blocks (backtick fences and tilde fences alike). Historical prose
     mentions of the old address are records, not references, and pass.

Non-.md files get checks 1 and 4 only (they carry no front matter or
version): a live old-address link in an .html file fails the gate.

A file that is not valid UTF-8 fails as a file problem; the gate still
prints its RESULT line. Missing arguments print usage, exit 1.

Exit code 0 = all pass, 1 = any fail.

Fetch route (fixed 2026-12-01): the current repo file is read from
raw.githubusercontent.com, NOT the unauthenticated REST API — the shared-IP
API quota (60/hour) was exhausted by a day of checks. Raw can lag behind
main; if check 3 fails unexpectedly, confirm the repo version through the
GitHub connector before concluding. A failed fetch is UNKNOWN and fails
the gate — it is never silently treated as "new file".

Fix history: 2026-12-02, the seven defects found by the /interrogate pass
(Codex, orchestrated from the TOWER) were fixed — repo-side version parse
no longer silently skips the advance check; front matter must be a real
leading block; non-.md files are checked for live old-address links; an
EOF without a version fails; tilde fences are stripped; invalid UTF-8
fails per-file instead of crashing the gate; missing argument prints
usage instead of a traceback.
"""
import pathlib, re, subprocess, sys

def repo_file(path):
    """Return (status, text): status is 'ok', 'absent', or 'unknown'."""
    r = subprocess.run(['curl', '-sL', '-w', '\n%{http_code}',
                        f'https://raw.githubusercontent.com/yusukefujiijp/ai-project/main/{path}'],
                       capture_output=True)
    out = r.stdout.decode('utf-8', 'replace')
    body, _, code = out.rpartition('\n')
    if code == '200':
        return 'ok', body
    if code == '404':
        return 'absent', None
    return 'unknown', None

def unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
        return value[1:-1]
    return value

def front_matter(text):
    """Return the leading front-matter block's text, or None.

    The block must open with a --- line at the very start of the file and
    close with another --- line. Keys anywhere else are body text.
    """
    lines = text.split('\n')
    if not lines or lines[0].strip() != '---':
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == '---':
            return '\n'.join(lines[1:i])
    return None

def parse_version(fm_text):
    """Version integer from a front-matter block, or None.

    Accepts every YAML quoting of the scalar (plain, double-quoted,
    single-quoted): the gate reads the format, not the house's current
    quoting habit.
    """
    if fm_text is None:
        return None
    m = re.search(r'^version:\s*(\S+)\s*$', fm_text, re.M)
    if not m:
        return None
    mv = re.fullmatch(r'v(\d+)', unquote(m.group(1)))
    return int(mv.group(1)) if mv else None

def fm_value(fm_text, key):
    if fm_text is None:
        return None
    m = re.search(r'^' + key + r':\s*(.+?)\s*$', fm_text, re.M)
    return unquote(m.group(1)) if m else None

def advance_problem(ver, status, cur_text):
    """Check 3 as a pure function: a problem string, or None to pass."""
    if status == 'unknown':
        return 'repo fetch failed (UNKNOWN) — version advance unverified; confirm via the connector'
    if status == 'absent':
        return None  # genuinely new file, nothing to advance over
    cver = parse_version(front_matter(cur_text))
    if cver is None:
        return 'repo version unparseable — version advance unverified; confirm via the connector'
    if ver <= cver:
        return f'version v{ver:03d} not advanced over repo v{cver:03d} (already pushed?)'
    return None

def strip_fences(text):
    """Remove fenced code blocks, line by line.

    Both fence markers count (backtick runs and tilde runs, per
    CommonMark). A closing fence uses the same marker character as its
    opener and is at least as long, so a script whose own text mentions
    fence markers stays inside a longer fence.
    """
    out, fence_char, fence_len = [], None, 0
    for line in text.split('\n'):
        stripped = line.lstrip()
        marker = None
        if stripped.startswith('```'):
            marker = '`'
        elif stripped.startswith('~~~'):
            marker = '~'
        if marker is not None:
            run = len(stripped) - len(stripped.lstrip(marker))
            if fence_char is None:
                fence_char, fence_len = marker, run
                continue
            if marker == fence_char and run >= fence_len:
                fence_char, fence_len = None, 0
                continue
        if fence_char is None:
            out.append(line)
    return '\n'.join(out)

def main(bundle):
    root = pathlib.Path(bundle)
    if not root.is_dir():
        print(f'bundle dir not found: {bundle}', file=sys.stderr)
        return 1
    files = sorted(p for p in root.rglob('*') if p.is_file())
    if not files:
        print('NO FILES'); return 1
    fails = 0
    for f in files:
        rel = str(f.relative_to(root))
        problems = []
        # 1. path zone (every file in the bundle)
        if not rel.startswith('ai/agents/muse/'):
            problems.append('path outside ai/agents/muse/')
        try:
            text = f.read_bytes().decode('utf-8')
        except UnicodeDecodeError:
            problems.append('file is not valid UTF-8')
            text = None
        if text is not None:
            # 4. live old-address references (every text file)
            prose = strip_fences(text)  # quoted code is documentation, not a live reference
            if 'blob/main/agents/muse/' in prose:
                problems.append('live blob/main link to the old address')
        if f.suffix == '.md' and text is not None:
            fm = front_matter(text)
            # 2. front matter + EOF
            ver = parse_version(fm)
            eof_expected = fm_value(fm, 'expected_eof')
            lines = [l for l in text.split('\n') if l.strip()]
            last = lines[-1].strip() if lines else ''
            if fm is None:
                problems.append('no front matter block')
            if ver is None:
                problems.append('no version in front matter')
            if eof_expected is None:
                problems.append('no expected_eof in front matter')
            elif last != eof_expected:
                problems.append(f'EOF mismatch: last line is "{last[:60]}"')
            else:
                mv = re.search(r'v(\d+)\s*$', eof_expected)
                if not mv:
                    problems.append('expected_eof carries no version')
                elif ver is not None and int(mv.group(1)) != ver:
                    problems.append(f'EOF version v{mv.group(1)} != front matter v{ver}')
            # 4 (cont). canonical_path, from the front matter only
            cp = fm_value(fm, 'canonical_path')
            if cp is not None and not cp.startswith('ai/agents/muse/'):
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
        elif f.suffix == '.md':
            print(f'PASS {rel} (v{parse_version(front_matter(text)):03d})')
        else:
            print(f'PASS {rel} (non-md: address checks only)')
    print('RESULT:', 'ALL PASS' if fails == 0 else f'{fails} FILE(S) FAILED')
    return 0 if fails == 0 else 1

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('usage: bundle_lint.py <bundle_dir>', file=sys.stderr)
        sys.exit(1)
    sys.exit(main(sys.argv[1]))
````

EOF::PSTACK_BACKUP_BUNDLE_LINT::v006
