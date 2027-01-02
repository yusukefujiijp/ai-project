#!/usr/bin/env python3
"""Check file overlap with open PRs using read-only gh API calls.

Before assigning work: python3 tools/check_overlap.py --files tools/ README.md
In pull_request CI:    python3 tools/check_overlap.py --pr 123
Set GH_TOKEN or GITHUB_TOKEN with pull request read access in CI.
"""
from __future__ import annotations

import argparse
from bisect import bisect_right
from dataclasses import dataclass
from datetime import datetime, timezone
import json
from pathlib import PurePosixPath
import subprocess
import sys

REPO = "yusukefujiijp/ai-project"
INLINE_FILE_LIMIT = 20
OPEN_PRS = """
query($owner: String!, $repo: String!, $endCursor: String) {
  repository(owner: $owner, name: $repo) {
    pullRequests(states: [OPEN], first: 100, after: $endCursor) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        number createdAt isDraft changedFiles
        files(first: %d) { totalCount nodes { path changeType } }
      }
    }
  }
}
""" % INLINE_FILE_LIMIT


@dataclass(frozen=True)
class PullRequest:
    number: int
    created: datetime
    draft: bool
    changed_files: int
    paths: frozenset[str] | None = None


def is_append_only(path: str) -> bool:
    # 暫定・登録先は未決（auto-merge.md §3、samwise の論点と一緒に決める）
    return PurePosixPath(path).name == "lessons.jsonl"


def pages(*args: str) -> list:
    output = subprocess.check_output(
        ["gh", "api", "--hostname", "github.com", "--paginate", "--slurp", *args],
        stdin=subprocess.DEVNULL, stderr=subprocess.PIPE, timeout=120,
    )
    result = json.loads(output)
    if not isinstance(result, list) or not result:
        raise ValueError("missing GitHub API pages")
    return result


def inline_paths(files: object, changed: int) -> frozenset[str] | None:
    # GraphQL omits the old name of a rename. Fetch the full REST list for
    # those PRs and whenever the nested file list cannot prove completeness.
    if not isinstance(files, dict) or changed > INLINE_FILE_LIMIT:
        return None
    total, nodes = files.get("totalCount"), files.get("nodes")
    if type(total) is not int or total != changed or not isinstance(nodes, list) or len(nodes) != changed:
        return None
    paths = set()
    for item in nodes:
        if not isinstance(item, dict) or item.get("changeType") not in ("ADDED", "DELETED", "MODIFIED"):
            return None
        path = item.get("path")
        if not isinstance(path, str) or not path or path in paths:
            return None
        paths.add(path)
    return frozenset(paths)


def open_prs() -> dict[int, PullRequest]:
    owner, repo = REPO.split("/")
    responses = pages("graphql", "-f", "query=" + OPEN_PRS,
                      "-f", "owner=" + owner, "-f", "repo=" + repo)
    prs = {}
    total = None
    for index, response in enumerate(responses):
        if not isinstance(response, dict) or response.get("errors"):
            raise ValueError("incomplete GraphQL response")
        connection = response["data"]["repository"]["pullRequests"]
        count = connection["totalCount"]
        if type(count) is not int or (total is not None and total != count):
            raise ValueError("invalid or changing open PR count")
        total = count
        more = index + 1 < len(responses)
        nodes = connection["nodes"]
        if connection["pageInfo"]["hasNextPage"] is not more or not isinstance(nodes, list):
            raise ValueError("incomplete open PR pages")
        for node in nodes:
            number, draft, changed = node["number"], node["isDraft"], node["changedFiles"]
            created = datetime.fromisoformat(node["createdAt"])
            if (created.tzinfo is None or type(number) is not int or number <= 0 or number in prs
                    or type(draft) is not bool or type(changed) is not int or changed < 0):
                raise ValueError("invalid or duplicate open PR")
            prs[number] = PullRequest(number, created, draft, changed, inline_paths(node.get("files"), changed))
    if len(prs) != total:
        raise ValueError("incomplete open PR list")
    return prs


def changed_paths(pr: PullRequest) -> set[str]:
    if pr.paths is not None:
        return set(pr.paths)

    # Count file records before including both sides of a rename. The REST
    # endpoint can stop at its file limit even when pagination succeeds.
    filenames = set()
    previous = set()
    for page in pages(f"repos/{REPO}/pulls/{pr.number}/files?per_page=100"):
        if not isinstance(page, list):
            raise ValueError("invalid file page")
        for item in page:
            name = item["filename"]
            if not isinstance(name, str) or not name or name in filenames:
                raise ValueError("invalid or duplicate filename")
            filenames.add(name)
            status = item["status"]
            if not isinstance(status, str) or not status:
                raise ValueError("missing file status")
            if status == "renamed":
                old = item["previous_filename"]
                if not isinstance(old, str) or not old:
                    raise ValueError("missing previous filename")
                previous.add(old)
    if len(filenames) != pr.changed_files:
        raise ValueError(f"incomplete file list for #{pr.number}")
    return filenames | previous


def repo_path(value: str) -> str:
    path = PurePosixPath(value)
    if not value or path.is_absolute() or ".." in path.parts:
        raise argparse.ArgumentTypeError("expected a repository-relative path")
    return str(path)


def check(files: list[str], number: int | None) -> int:
    prs = open_prs()
    if number is not None:
        if number not in prs:
            raise ValueError(f"#{number} is missing from open PRs")
        target = prs.pop(number)
        paths = changed_paths(target)
        candidates = [pr for pr in prs.values() if pr.created < target.created]
    else:
        paths = set(files)
        candidates = list(prs.values())
        # For a short list, startswith is faster than a binary search.
        prefixes = ("",) if "." in paths else tuple(path + "/" for path in files)
        roots = []
        if len(prefixes) > 64:
            # Drop nested folders so only the last prefix <= a Git path can match.
            for prefix in sorted(prefixes):
                if not roots or not prefix.startswith(roots[-1]):
                    roots.append(prefix)

    now = datetime.now(timezone.utc)
    failed = False
    for pr in sorted(candidates, key=lambda item: (item.created, item.number)):
        state = "draft" if pr.draft else "ready"
        days = (now - pr.created).days
        for path in sorted(changed_paths(pr)):
            if path not in paths:
                if number is not None:
                    continue
                if roots:
                    index = bisect_right(roots, path)
                    if not index or not path.startswith(roots[index - 1]):
                        continue
                elif not path.startswith(prefixes):
                    continue
            warning = is_append_only(path)
            if not warning:
                failed = True
            display = path if path.isprintable() else repr(path)
            print(f"{'WARN ' if warning else ''}#{pr.number}｜{state}｜{days}日｜{display}")
    return int(failed)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--files", nargs="+", type=repo_path, help="repository-relative paths or folders")
    mode.add_argument("--pr", type=int, help="check an open PR against earlier PRs only")
    args = parser.parse_args(argv)
    if args.files is None and args.pr is None:
        print("overlap: skipped (no --files or --pr)")
        return 0
    if args.pr is not None and args.pr <= 0:
        parser.error("--pr must be positive")
    try:
        return check(args.files or [], args.pr)
    except (OSError, subprocess.SubprocessError, ValueError, TypeError, KeyError) as exc:
        print(f"overlap: GitHub check failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
