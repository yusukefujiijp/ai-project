---
title: レンダラ煙テスト renderer_smoke.py（バックアップ鏡）
version: v001
canonical_path: ai/agents/muse/pstack-backup/renderer-smoke.md
role: B0 再発検知の煙テストの鏡。復旧時はこの中身を ~/workspace/tools/renderer_smoke.py として戻す。本命は Muse 内の実ファイル。
status: backup-mirror
created: 2026-12-01
updated: 2026-12-01
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_RENDERER_SMOKE::v001
---

# renderer-smoke — 煙テストの復旧用コピー

使い方: `~/workspace/tools/renderer-venv/bin/python ~/workspace/tools/renderer_smoke.py` ── 「RENDERER PASS, WebGL: WebGL 2.0」と出れば正常。venv の再建手順は backup README の復旧シードにある。

```python
#!/usr/bin/env python3
"""Renderer smoke check (B0 guard, created 2026-11-27).
Launches the stock Playwright chromium in ~/workspace/tools/renderer-venv,
renders a probe page with WebGL, and prints PASS/FAIL. Run before any
visual-verification task. The preinstalled /opt/meta-chromium/chrome is
policy-gated for the Muse browser product and will never work here."""
import sys
from playwright.sync_api import sync_playwright
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--no-sandbox'])
        pg = b.new_page()
        pg.set_content('<h1>smoke</h1>')
        gl = pg.evaluate("() => { const g = document.createElement('canvas').getContext('webgl2'); return g ? g.getParameter(g.VERSION) : null; }")
        b.close()
    print('RENDERER PASS, WebGL:', gl)
except Exception as e:
    print('RENDERER FAIL:', type(e).__name__, str(e)[:200]); sys.exit(1)
```

EOF::PSTACK_BACKUP_RENDERER_SMOKE::v001
