#!/usr/bin/env python3
"""Fail when a live document's front matter version, expected_eof and trailing EOF line disagree.

Legacy documents carry their version by hand in three places: front matter "version:",
front matter "expected_eof:" (usually EOF::NAME::TOKEN, also NAME_EOF_TOKEN or END::NAME::TOKEN)
and the trailing marker line. A bump that edits one and not the others leaves a copy that lies.

The versionless form writes no version in the EOF marker (EOF::NAME, END::NAME or NAME_EOF).
There front matter "version:" is the single source of truth, so only the trailing line is
checked against expected_eof. 新規・更新は版数なし EOF::名前 を推奨.

In scope: tracked .md files whose leading front matter has expected_eof. Rules:
  eof-mismatch  the last non-blank line is the same marker (NAME) with another TOKEN
  eof-missing   the last non-blank line is not the expected_eof marker at all
  version-mismatch  versioned expected_eof only: version is set and differs from TOKEN, the
                    part of expected_eof after the last "::" or "_EOF_". A leading "v" is
                    optional on either side (1.14.0 == v1.14.0); suffixes such as -candidate
                    must match exactly.
TOKEN is a version when it starts with "v" and a digit; every versioned EOF on main does.
A trailing part that starts with a digit but not "v" (a date such as ::20261003) is part of
the NAME. Any other trailing part is a NAME, so the marker is versionless.
`__archives/` and `ark-project/` are frozen records and are not scanned, as in
check_markdown_links.py.

Existing mismatches live in tools/doc-versions-baseline.txt as "file -> problem". A new
mismatch fails. A baseline line that no longer occurs also fails, so the file only shrinks.
Fix a legacy mismatch by moving the document to the versionless form:
  python3 tools/check_doc_versions.py --fix <file>
Only complete markers are rewritten. Ambiguous inputs are reported and left untouched.

One-way ratchet for versioned EOF markers (tools/versioned-eof-baseline.txt):
  versioned-eof  a live .md file has a versioned expected_eof, or a
                 versioned trailing EOF line (EOF::...::vNNN, END::...::vNNN, NAME_EOF_vNNN or
                 the HTML comment form <!-- NAME_EOF_vNNN -->), and is not listed in
                 tools/versioned-eof-baseline.txt. New documents and documents that were
                 already versionless cannot (re)introduce a versioned EOF.
The list is shrink-only. A listed file that has migrated to the versionless form, or is gone,
does not fail, so a .md-only pull request that migrates a document needs no .txt change.
Remove such lines later with: python3 tools/check_doc_versions.py --prune-baseline

Usage:
  python3 tools/check_doc_versions.py [--root DIR] [--baseline FILE] [--versioned-baseline FILE]
  python3 tools/check_doc_versions.py --fix FILE [FILE ...] [--root DIR]
  python3 tools/check_doc_versions.py --prune-baseline [--root DIR] [--versioned-baseline FILE]
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

FROZEN = ("__archives/", "ark-project/")
TOKEN = re.compile(r"(?:::|_EOF_)([^:]+)$")
VERSION = re.compile(r"v\d")
HTML_COMMENT = re.compile(r"^<!--\s*(.*?)\s*-->$")
FENCE = re.compile(r"^---(?:[ \t]+#.*)?[ \t]*\r?$", re.M)
EXPECTED_KEY = re.compile(r"""(?:^|[{,])[ \t]*["']?expected_eof["']?[ \t]*:""")
# The ratchet flags any v-digit prefix. Editing requires a complete, known spelling.
VERSIONED_MARKER = re.compile(
    r"(?:(?:EOF|END)::[A-Za-z0-9_.-]+(?:::[A-Za-z0-9_.-]+)*::|[A-Za-z0-9_.-]+_EOF_)"
    r"(?P<version>v[0-9]+(?:\.[0-9]+)*(?:-[A-Za-z0-9]+(?:[.-][A-Za-z0-9]+)*)?)"
)
GUIDANCE = "新規・更新は版数なし EOF::名前 を推奨"
FIX_HINT = "strip the version suffix to use versionless EOF::NAME (run: python3 tools/check_doc_versions.py --fix <file>)"
VERSIONED_BASELINE = "tools/versioned-eof-baseline.txt"
SCAN_CHARS = 64 * 1024


def tracked_files(root: Path, *pathspec: str) -> list[str]:
    out = subprocess.check_output(["git", "-C", str(root), "ls-files", "--", *pathspec], text=True)
    return [f for f in out.splitlines() if f]


def front_matter(text: str) -> str | None:
    text = text.removeprefix("\ufeff")
    start = FENCE.match(text)
    if not start:
        return None
    end = FENCE.search(text, start.end() + 1)
    return text[start.end() + 1:end.start()].rstrip("\r\n") if end else None


def field(block: str, key: str) -> str | None:
    m = re.search(rf"^{key}:[ \t]*(.*?)[ \t]*\r?$", block, re.M)
    if not m:
        return None
    value = m.group(1)
    if value.startswith(('"', "'")):
        quoted = re.fullmatch(r"""(["'])(.*?)\1(?:[ \t]+#.*)?""", value)
        return quoted.group(2) if quoted else value
    return re.split(r"[ \t]+#", value, maxsplit=1)[0]


def version_token(expected: str) -> str:
    """The version in expected_eof, or "" when the marker is versionless."""
    m = TOKEN.search(expected)
    return m.group(1) if m and VERSION.match(m.group(1)) else ""


def marker_body(line: str) -> str:
    """The marker inside an HTML comment line, or the line itself."""
    m = HTML_COMMENT.match(line)
    return m.group(1) if m else line


def is_eof_marker(line: str) -> bool:
    body = marker_body(line)
    return body.startswith(("EOF::", "END::")) or "_EOF" in body


def strip_version(marker: str) -> str:
    """The marker without its version suffix; unchanged when it carries no version."""
    comment = HTML_COMMENT.fullmatch(marker)
    body = comment.group(1) if comment else marker
    match = VERSIONED_MARKER.fullmatch(body)
    if not match:
        return marker
    head = body[:match.start("version")]
    name = head[:-2] if head.endswith("::") else head[:-1]
    return marker[:comment.start(1)] + name + marker[comment.end(1):] if comment else name


def trailing_index(lines: list[str]) -> int | None:
    for i in range(len(lines) - 1, -1, -1):
        if lines[i].strip():
            return i
    return None


def last_nonblank_line(text: str) -> str:
    end = len(text.rstrip())
    if not end:
        return ""
    # splitlines also recognizes Unicode line separators within the final physical line.
    start = text.rfind("\n", 0, end) + 1
    return text[start:end].splitlines()[-1].strip()


def inspect_doc(text: str) -> tuple[list[str], str]:
    """Return mismatches and the versioned marker from the same document."""
    return inspect_markers(front_matter(text), last_nonblank_line(text))


def inspect_markers(block: str | None, last: str) -> tuple[list[str], str]:
    expected = field(block, "expected_eof") if block is not None else None
    token = version_token(expected) if expected else ""
    marker = expected if token else ""
    if not marker and is_eof_marker(last) and version_token(marker_body(last)):
        marker = last
    if not expected:
        return [], marker
    problems = []
    # The marker name with its separator: "EOF::NAME::" when versioned, else expected itself.
    name = expected[: len(expected) - len(token)] if token else expected
    if last != expected:
        same_marker = last.startswith(name) if token else (
            last.startswith(expected + "::") or last.startswith(expected + "_")
        )
        if same_marker:
            problems.append(f"eof-mismatch (expected_eof {expected}, last line {last})")
        else:
            problems.append(f"eof-missing (expected_eof {expected})")
    version = field(block, "version")
    if version and token and version.removeprefix("v") != token.removeprefix("v"):
        problems.append(f"version-mismatch (version {version}, expected_eof {token})")
    return problems, marker


def doc_problems(text: str) -> list[str]:
    return inspect_doc(text)[0]


def versioned_eof(text: str) -> str:
    return inspect_doc(text)[1]


def hint(problem: str) -> str:
    if problem.split(" -> ", 1)[-1].startswith("version-mismatch"):
        return f"migrate to the versionless form: {FIX_HINT}; {GUIDANCE}"
    expected = problem.split("expected_eof ", 1)[1].split(",")[0].rstrip(")")
    if "version-mismatch" not in problem and not version_token(expected):
        return f"make the trailing EOF line equal expected_eof; {GUIDANCE}"
    return f"make version, expected_eof and the trailing EOF line say the same version; {GUIDANCE}"


def live_docs(root: Path) -> list[str]:
    # Git's default '*' crosses directories. Global pathspec options can make
    # it literal or restrict it to a single directory, so keep the full scan there.
    overrides = {"GIT_LITERAL_PATHSPECS", "GIT_GLOB_PATHSPECS", "GIT_NOGLOB_PATHSPECS", "GIT_ICASE_PATHSPECS"}
    files = tracked_files(root) if overrides.intersection(os.environ) else tracked_files(root, "*.md")
    return [f for f in files if f.endswith(".md") and not f.startswith(FROZEN)]


def inspect_file(path: Path) -> tuple[list[str], str]:
    """Scan complete lines in chunks, retaining only the header and last nonblank chunk."""
    with path.open(encoding="utf-8", errors="replace") as source:
        text = source.read(SCAN_CHARS)
        if len(text) < SCAN_CHARS:
            return inspect_doc(text)
        # Complete the line so a prefix like "---" cannot masquerade as a fence.
        text += source.readline()
        block = front_matter(text)
        if block is None and FENCE.match(text.removeprefix("\ufeff")):
            # The header may be unusually long or unterminated.
            return inspect_doc(text + source.read())
        while chunk := source.read(SCAN_CHARS):
            chunk += source.readline()
            if not chunk.isspace():
                text = chunk
        return inspect_markers(block, last_nonblank_line(text))


def scan(root: Path) -> tuple[set[str], dict[str, str]]:
    mismatches = set()
    versioned = {}
    for f in live_docs(root):
        problems, marker = inspect_file(root / f)
        mismatches.update(f"{f} -> {p}" for p in problems)
        if marker:
            versioned[f] = marker
    return mismatches, versioned


def baseline_lines(path: Path) -> list[str]:
    if not path.exists():
        return []
    return [l for l in path.read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]


def check(root: Path, baseline: Path, versioned_baseline: Path | None = None) -> list[str]:
    allowed = set(baseline_lines(baseline))
    found, versioned = scan(root)
    problems = [f"{m}; {hint(m)}" for m in sorted(found - allowed)]
    problems += [f"stale-baseline: '{b}' is fixed or gone; delete it from {baseline.name}" for b in sorted(allowed - found)]
    if versioned_baseline is None:
        versioned_baseline = root / VERSIONED_BASELINE
    listed = set(baseline_lines(versioned_baseline))
    # Listed files that already migrated are tolerated: the list shrinks later via --prune-baseline.
    for f, marker in sorted(versioned.items()):
        if f not in listed:
            problems.append(f"{f} -> versioned-eof ({marker}); {FIX_HINT}")
    return problems


def expected_line(block: str) -> int | None:
    """Locate one simple declaration. Unsupported YAML must not look like an absent key."""
    index = None
    previous = None
    for i, line in enumerate(block.split("\n"), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if index is not None and previous == index and line.startswith((" ", "\t")):
            raise ValueError("multiline expected_eof declaration")
        if EXPECTED_KEY.search(line):
            if index is not None or not line.startswith("expected_eof:"):
                raise ValueError("duplicate or unsupported expected_eof declaration")
            index = i
        previous = i
    return index


def migrate(text: str) -> str:
    """Validate both markers before returning any edits, preserving the original lines."""
    lines = text.split("\n")
    block = front_matter(text)
    if block is None and FENCE.match(text.removeprefix("\ufeff")):
        raise ValueError("unterminated front matter")
    i = expected_line(block or "")

    t = trailing_index(lines)
    if t is None:
        return text
    last = lines[t].strip()
    new_last = strip_version(last)
    if is_eof_marker(last) and version_token(marker_body(new_last)):
        raise ValueError("ambiguous trailing EOF marker")
    if i is not None:
        expected = field(lines[i], "expected_eof")
        if not expected:
            raise ValueError("unsupported expected_eof declaration")
        new_expected = strip_version(expected)
        if new_expected != new_last or not is_eof_marker(new_expected):
            raise ValueError("expected_eof and trailing EOF marker cannot be matched")
        lines[i] = lines[i].replace(expected, new_expected, 1)
    lines[t] = lines[t].replace(last, new_last, 1)
    return "\n".join(lines)


def fix(root: Path, paths: list[str]) -> int:
    status = 0
    for raw in paths:
        path = Path(raw)
        full = path if path.is_absolute() else (Path.cwd() / path if (Path.cwd() / path).exists() else root / path)
        try:
            rel = full.resolve().relative_to(root.resolve()).as_posix()
        except ValueError:
            rel = full.as_posix()
        if rel.startswith(FROZEN):
            print(f"doc-versions: --fix refuses frozen path {raw}")
            status = 1
            continue
        if not full.is_file():
            print(f"doc-versions: --fix: no such file {raw}")
            status = 1
            continue
        try:
            text = full.read_bytes().decode("utf-8")
            updated = migrate(text)
        except ValueError as exc:
            print(f"doc-versions: --fix {rel}: skipped ({exc})")
            status = 1
            continue
        changed = updated != text
        if changed:
            full.write_bytes(updated.encode("utf-8"))
        print(f"doc-versions: --fix {rel}: {'updated' if changed else 'no change'}")
    return status


def prune_baseline(root: Path, versioned_baseline: Path) -> int:
    if not versioned_baseline.exists():
        print(f"doc-versions: --prune-baseline: no such file {versioned_baseline}")
        return 1
    lines = versioned_baseline.read_text(encoding="utf-8").splitlines()
    first_entry = next((i for i, l in enumerate(lines) if l and not l.startswith("#")), len(lines))
    header, entries = lines[:first_entry], [l for l in lines[first_entry:] if l and not l.startswith("#")]
    # Pruning can only remove listed paths. New violations belong to the full check.
    candidates = set(entries).intersection(live_docs(root))
    still = {f for f in candidates if inspect_file(root / f)[1]}
    removed = [l for l in entries if l not in still]
    kept = sorted(l for l in entries if l in still)
    versioned_baseline.write_text("".join(f"{l}\n" for l in header + kept), encoding="utf-8")
    for r in removed:
        print(f"doc-versions: --prune-baseline removed {r}")
    print(f"doc-versions: --prune-baseline: removed {len(removed)}, kept {len(kept)}")
    return 0


def main(argv: list[str] | None = None) -> int:
    default_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--baseline", type=Path, default=None)
    parser.add_argument("--versioned-baseline", type=Path, default=None)
    parser.add_argument("--fix", nargs="*", metavar="FILE", default=None)
    parser.add_argument("--prune-baseline", action="store_true")
    args = parser.parse_args(argv)
    root = args.root
    versioned_baseline = args.versioned_baseline or root / VERSIONED_BASELINE
    if args.fix is not None and args.prune_baseline:
        parser.error("--fix and --prune-baseline cannot be combined")
    if args.fix is not None:
        if not args.fix:
            parser.error("--fix needs at least one file path")
        return fix(root, args.fix)
    if args.prune_baseline:
        return prune_baseline(root, versioned_baseline)
    problems = check(root, args.baseline or root / "tools/doc-versions-baseline.txt", versioned_baseline)
    for p in problems:
        print(f"doc-versions: {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
