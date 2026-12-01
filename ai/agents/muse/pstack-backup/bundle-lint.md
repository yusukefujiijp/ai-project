---
title: "bundle-lint ── push 前ゲートの鏡"
version: v001
canonical_path: "ai/agents/muse/pstack-backup/bundle-lint.md"
role: "Mirror of the local pre-push gate ~/workspace/tools/bundle_lint.py (canonical original stays local). The gate is a standard step of the verify_repo_writes skill: every staged bundle passes it before push."
status: "mirror / restore by copying the fenced script back to ~/workspace/tools/bundle_lint.py"
created: "2026-12-01"
updated: "2026-12-01"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::PSTACK_BACKUP_BUNDLE_LINT::v001"
---

# bundle-lint ── push 前ゲート

push の前に束を機械検査するゲート。検査は4点 ── 全パスが ai/agents/muse 配下／front matter（version、expected_eof）と末尾マーカーの一致／版数が repo 現行より厳密に前進／旧住所への live 参照なし（履歴の言及は対象外）。ALL PASS のときだけ push する。標準手順としての位置づけは verify_repo_writes スキルの「Gate the bundle before you push」節。

初日の仕事（2026-12-01）: 試運転で、移行記録 v004・v005 の front matter の expected_eof が v002 のまま陳腐化している本物の欠陥を検出した。修正は移行記録 v006 として保存済み。

使い方: `python3 ~/workspace/tools/bundle_lint.py <bundle_dir>`（束のディレクトリは repo パスを写した構造）。終了コード 0 = 全合格、1 = 不合格あり。

```python
#!/usr/bin/env python3
"""bundle_lint.py — pre-push gate for repo bundles (pstack LANE, 2026-12-01).

Usage: python3 bundle_lint.py <bundle_dir>
The bundle dir mirrors repo paths (files under <bundle_dir>/ai/agents/muse/...).

Checks (per .md file):
  1. Path is under ai/agents/muse/ (the free-change zone).
  2. Front matter exists with version + expected_eof, and the file's last
     non-empty line equals expected_eof; the EOF marker's version matches
     the front-matter version.
  3. Version is strictly greater than the version currently on repo main
     (a new file passes as NEW). Equal or lower fails — re-pushing the same
     version is exactly what this gate exists to stop.
  4. No live references to the old address: canonical_path must start with
     ai/agents/muse/, and no blob/main/agents/muse/ URLs. Historical prose
     mentions of the old address are records, not references, and pass.

Exit code 0 = all pass, 1 = any fail.
"""
import base64, json, pathlib, re, subprocess, sys

def repo_file(path):
    r = subprocess.run(['curl', '-s', f'https://api.github.com/repos/yusukefujiijp/ai-project/contents/{path}?ref=main'],
                       capture_output=True)
    try:
        d = json.loads(r.stdout)
        return base64.b64decode(d['content']).decode()
    except Exception:
        return None

def parse_version(text):
    m = re.search(r'^version:\s*"?v(\d+)"?\s*$', text, re.M)
    return int(m.group(1)) if m else None

def main(bundle):
    root = pathlib.Path(bundle)
    files = sorted(root.rglob('*.md'))
    if not files:
        print('NO FILES'); return 1
    fails = 0
    for f in files:
        rel = str(f.relative_to(root))
        text = f.read_text()
        problems = []
        # 1. path zone
        if not rel.startswith('ai/agents/muse/'):
            problems.append('path outside ai/agents/muse/')
        # 2. front matter + EOF
        ver = parse_version(text)
        m = re.search(r'^expected_eof:\s*"?([^"\n]+)"?\s*$', text, re.M)
        eof_expected = m.group(1).strip() if m else None
        lines = [l for l in text.split('\n') if l.strip()]
        last = lines[-1].strip() if lines else ''
        if ver is None:
            problems.append('no version in front matter')
        if eof_expected is None:
            problems.append('no expected_eof in front matter')
        elif last != eof_expected:
            problems.append(f'EOF mismatch: last line is "{last[:60]}"')
        else:
            mv = re.search(r'v(\d+)\s*$', eof_expected)
            if mv and ver is not None and int(mv.group(1)) != ver:
                problems.append(f'EOF version v{mv.group(1)} != front matter v{ver}')
        # 4. live old-address references
        cp = re.search(r'^canonical_path:\s*"?([^"\s]+)"?\s*$', text, re.M)
        if cp and not cp.group(1).startswith('ai/agents/muse/'):
            problems.append(f'canonical_path points outside the new address: {cp.group(1)}')
        if 'blob/main/agents/muse/' in text:
            problems.append('live blob/main link to the old address')
        # 3. version advance (needs the repo; checked after local checks)
        if ver is not None:
            cur = repo_file(rel)
            if cur is None:
                print(f'PASS {rel} (NEW file; local checks ok)' if not problems else f'FAIL {rel}: ' + '; '.join(problems))
                fails += 1 if problems else 0
                continue
            cver = parse_version(cur)
            if cver is not None and ver <= cver:
                problems.append(f'version v{ver:03d} not advanced over repo v{cver:03d} (already pushed?)')
        if problems:
            fails += 1
            print(f'FAIL {rel}: ' + '; '.join(problems))
        else:
            print(f'PASS {rel} (v{ver:03d})')
    print('RESULT:', 'ALL PASS' if fails == 0 else f'{fails} FILE(S) FAILED')
    return 0 if fails == 0 else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
```

EOF::PSTACK_BACKUP_BUNDLE_LINT::v001
