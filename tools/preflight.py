#!/usr/bin/env python3
"""Run the repository's independent local checks and report results as they finish."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
# Keep commands explicit. Never interpret arbitrary workflow text as shell input.
COMMANDS = [
    ("-m", "unittest", "discover", "-s", "tools/tests"),
    ("tools/check_markdown_links.py",),
    ("tools/check_version_citations.py",),
    ("tools/check_doc_versions.py",),
    ("tools/check_json.py",),
    ("tools/check_payload_counts.py",),
    ("tools/check_skill_structure.py",),
    ("tools/check_count_claims.py",),
]


def run_check(command: tuple[str, ...]) -> tuple[int, str, float]:
    start = time.monotonic()
    try:
        result = subprocess.run([sys.executable, "-B", *command], cwd=ROOT,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    except (OSError, UnicodeDecodeError) as exc:
        code, output = 1, f"{type(exc).__name__}: {exc}"
    else:
        code, output = result.returncode, result.stdout
    return code, output, time.monotonic() - start


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=4, help="parallel checks (default 4, serial 1)")
    args = parser.parse_args(argv)
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    failed = 0
    start = time.monotonic()
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        pending = {pool.submit(run_check, cmd): cmd for cmd in COMMANDS}
        for future in as_completed(pending):
            command = pending.pop(future)
            code, output, seconds = future.result()
            failed += int(code != 0)
            print(f"[{'FAIL' if code else 'OK'} {seconds:.3f}s] {' '.join(command)}", flush=True)
            # Avoid copying a large report just to remove and restore its final newline.
            if len(output) > 1 and output.endswith("\n") and not output[-2].isspace():
                print(output, end="", flush=True)
            elif output:
                print(output.rstrip(), flush=True)
            # Release both references to the report before waiting for another check.
            del future, output
    print(f"{failed}/{len(COMMANDS)} failed in {time.monotonic() - start:.3f}s")
    return int(failed != 0)


if __name__ == "__main__":
    sys.exit(main())
