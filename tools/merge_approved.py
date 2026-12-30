#!/usr/bin/env python3
"""Merge explicitly approved PRs in order. Supply verified approvals, not PR text.

Dry-run by default. Use --apply to update and merge.
Example: python3 tools/merge_approved.py --repo yusukefujiijp/ai-project --dry-run \
    --approved '168:894edab:t501s2599:08:23,169:27c1afd:t501s2599:08:23'
"""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import time

REPO = "yusukefujiijp/ai-project"
JST = timezone(timedelta(hours=9))


class Skip(Exception):
    """Stop processing this PR only."""


def approvals(value):
    records = []
    seen = set()
    today = datetime.now(JST).date()
    for item in value.split(","):
        fields = item.split(":", 3)
        if len(fields) != 4:
            raise argparse.ArgumentTypeError("expected PR:SHA:CARD:HH:MM")
        number, sha, card, clock = fields
        if not (re.fullmatch(r"[1-9][0-9]*", number)
                and re.fullmatch(r"[a-fA-F0-9]{7,40}", sha)
                and re.fullmatch(r"t\d+s\d+", card, re.ASCII)
                and re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", clock)):
            raise argparse.ArgumentTypeError("invalid PR number, SHA, card ID or time")
        if number in seen:
            raise argparse.ArgumentTypeError("duplicate PR number")
        seen.add(number)
        records.append(dict(number=int(number), approved_sha=sha, card_id=card,
                            approved_time=f"{today}T{clock}:00+09:00", actions=[]))
    return records


def gh(*args, timeout=60):
    # Keep the diff in bytes, including line endings. Never print gh output.
    return subprocess.check_output(["gh", *args], stdin=subprocess.DEVNULL,
                                   stderr=subprocess.PIPE, timeout=timeout)


def main_sha(repo):
    sha = json.loads(gh("api", f"repos/{repo}/git/ref/heads/main"))["object"]["sha"]
    if not re.fullmatch("[0-9a-f]{40}", sha):
        raise Skip("invalid_sha")
    return sha


def workflow_jobs(source):
    """Read this repo's block-style jobs and literal names. Reject unknown layouts."""
    jobs = {}
    in_jobs = False
    indent = None
    for raw in source.splitlines():
        line = re.sub(r"(^|\s)#.*", "", raw).rstrip()
        if not line:
            continue
        depth = len(line) - len(line.lstrip(" "))
        if depth == 0:
            in_jobs = line == "jobs:"
            continue
        if not in_jobs:
            continue
        if indent is None:
            indent = depth
        if depth <= indent:
            match = re.fullmatch(r"([a-zA-Z_][a-zA-Z_0-9-]*):", line.strip())
            if depth != indent or not match or match[1] in jobs:
                raise Skip("invalid_workflows")
            job = match[1]
            jobs[job] = job
            field_indent = None
        else:
            if field_indent is None:
                field_indent = depth
            if depth == field_indent and line.lstrip().startswith("name:"):
                jobs[job] = line.split(":", 1)[1].strip()

    def literal(name):
        if not name or not re.fullmatch(r"""(['"]?)[\w .-]+\1""", name):
            raise Skip("invalid_workflows")
        return name.strip("\"'")

    if not jobs:
        raise Skip("invalid_workflows")
    return [literal(name) for name in jobs.values()]


def required_checks(repo, base):
    # Read every workflow from the exact main commit, never from the PR checkout.
    query = """query($owner:String!, $repo:String!, $path:String!) {
      repository(owner:$owner, name:$repo) {
        object(expression:$path) {
          ... on Tree { entries { name object { ... on Blob { text isTruncated } } } }
        }
      }
    }"""
    owner, name = repo.split("/")
    response = json.loads(gh("api", "graphql", "-f", "query=" + query, "-f", "owner=" + owner,
                             "-f", "repo=" + name, "-f", f"path={base}:.github/workflows"))
    if response.get("errors"):
        raise Skip("invalid_workflows")
    required = set()
    for entry in response["data"]["repository"]["object"]["entries"]:
        if entry["name"].endswith((".yml", ".yaml")):
            blob = entry["object"]
            if blob["isTruncated"] is not False:
                raise Skip("invalid_workflows")
            for job in workflow_jobs(blob["text"]):
                pair = (".github/workflows/" + entry["name"], job)
                if pair in required:
                    raise Skip("ambiguous_checks")
                required.add(pair)
    if not required:
        raise Skip("invalid_workflows")
    return required


def workflow_path(check, head, paths):
    # gh pr view exposes the Actions run URL, not the workflow file path.
    match = re.fullmatch(rf"https://github\.com/{re.escape(REPO)}/actions/runs/(\d+)(?:/job/\d+)?",
                         check.get("detailsUrl") or "")
    if not match:
        return ""  # External checks cannot satisfy an Actions requirement.
    run_id = match[1]
    if run_id not in paths:
        run = json.loads(gh("api", f"repos/{REPO}/actions/runs/{run_id}"))
        if run["head_sha"] != head:
            raise Skip("head_mismatch")
        paths[run_id] = run["path"]
    return paths[run_id]


def checks_passed(checks, required, record, paths):
    successful = set()
    pending = set()
    seen = set()
    for check in checks:
        if check["__typename"] == "StatusContext":
            if check["state"] in ("ERROR", "FAILURE"):
                raise Skip("check_failed")
            if check["state"] != "SUCCESS":
                pending.add(("StatusContext", check.get("context", "")))
            continue
        path = workflow_path(check, record["head"], paths)
        pair = (path, check["name"])
        if path and pair in seen:
            raise Skip("ambiguous_checks")
        seen.add(pair)
        if check["status"] != "COMPLETED":
            pending.add(pair)
        elif check["conclusion"] == "SUCCESS":
            successful.add(pair)
        elif pair in required or check["conclusion"] not in ("NEUTRAL", "SKIPPED"):
            record["failed_check"] = pair
            raise Skip("check_failed")
    record["waiting_for"] = sorted((required - successful) | pending)
    return not record["waiting_for"]


def poll(args, read):
    deadline = time.monotonic() + args.timeout
    remaining = args.timeout
    while remaining > 0:
        try:
            snapshot = read(timeout=min(60, remaining))
        except subprocess.TimeoutExpired:
            raise Skip("timeout")
        if time.monotonic() >= deadline:
            raise Skip("timeout")
        yield snapshot
        remaining = deadline - time.monotonic()
        if remaining > 0:
            time.sleep(min(args.interval, remaining))
        remaining = deadline - time.monotonic()
    raise Skip("timeout")


def process(args, record):
    repo = args.repo
    number = str(record["number"])
    api = f"repos/{repo}"
    actions = record["actions"]

    def pr(command, *flags, timeout=60):
        return gh("pr", command, number, "--repo", repo, *flags, timeout=timeout)

    def view(checks=False, timeout=60):
        fields = "state,baseRefName,headRefOid,isDraft,isCrossRepository,mergeable"
        if checks:
            fields += ",statusCheckRollup"
        data = json.loads(pr("view", "--json", fields, timeout=timeout))
        if data["state"] != "OPEN" or data["baseRefName"] != "main":
            raise Skip("not_open_on_main")
        if data["isCrossRepository"] is not False:
            raise Skip("cross_repository")
        if not re.fullmatch("[0-9a-f]{40}", data["headRefOid"]):
            raise Skip("invalid_sha")
        return data

    base = record["main_sha"] = main_sha(repo)
    initial = view()
    head = record["initial_head"] = initial["headRefOid"]
    if not head.startswith(record["approved_sha"].lower()):
        raise Skip("head_mismatch")
    if initial["mergeable"] == "CONFLICTING":
        raise Skip("conflict")
    before = pr("diff", "--color=never")
    record["diff_sha256"] = hashlib.sha256(before).hexdigest()

    # BEHIND in mergeStateStatus depends on branch protection. Compare commits directly.
    comparison = json.loads(gh("api", f"{api}/compare/{base}...{head}?per_page=1"))
    behind = comparison["behind_by"]
    if type(behind) is not int or behind < 0:
        raise Skip("invalid_response")
    if behind:
        actions.append("update-branch")
    if behind and args.apply:
        record.update(branch_updated=None, merged=False, head=None)
        # PUT update-branch merges the base branch. Acceptance (202) is asynchronous.
        gh("api", f"{api}/pulls/{number}/update-branch", "--method", "PUT",
           "-f", "expected_head_sha=" + head)
        for updated in poll(args, view):
            if updated["headRefOid"] != head:
                head = record["head"] = updated["headRefOid"]
                break
            if updated["mergeable"] == "CONFLICTING":
                raise Skip("conflict")
        parents = json.loads(gh("api", f"{api}/commits/{head}"))["parents"]
        if [p["sha"] for p in parents] != [record["initial_head"], base]:
            raise Skip("unexpected_update")
        record["branch_updated"] = True
        if updated["mergeable"] == "CONFLICTING":
            raise Skip("conflict")

    record["head"] = head
    actions.append("compare_diff")
    after = pr("diff", "--color=never")
    if before != after:
        record["new_diff_sha256"] = hashlib.sha256(after).hexdigest()
        raise Skip("diff_changed")
    required = required_checks(repo, base)
    record["required_checks"] = sorted(required)
    paths = {}

    def inspect(timeout):
        # The rollup and PR head must come from the same view.
        current = view(checks=True, timeout=timeout)
        if current["headRefOid"] != head:
            raise Skip("head_mismatch")
        if current["mergeable"] == "CONFLICTING":
            raise Skip("conflict")
        green = checks_passed(current["statusCheckRollup"] or [], required, record, paths)
        if main_sha(repo) != base:
            raise Skip("main_changed")
        return current, green

    def wait_for_checks():
        for current, green in poll(args, inspect):
            if not args.apply or (green and current["mergeable"] == "MERGEABLE"):
                return current

    actions.append("wait_for_checks")
    current = wait_for_checks()
    if current["isDraft"] and not initial["isDraft"]:
        raise Skip("draft_changed")
    if current["isDraft"]:
        actions.append("ready")
    if not args.apply:
        actions.append("merge_if_green")
        record["status"] = "dry_run"
        return

    made_ready = False
    try:
        if current["isDraft"]:
            pr("ready")
            made_ready = True
            # Ready can trigger checks. Revalidate immediately, including main.
            current = wait_for_checks()
        if current["isDraft"] is not False:
            raise Skip("draft_changed")

        actions.append("merge")
        record["merged"] = None
        pr("merge", "--squash", "--match-head-commit", head)
        result = json.loads(pr("view", "--json", "state,headRefOid"))
        if result["state"] == "OPEN":
            record["merged"] = False
        if result["state"] != "MERGED" or result["headRefOid"] != head:
            raise Skip("merge_unconfirmed")
        record.update(status="merged", merged=True)
    finally:
        if made_ready and record.get("status") != "merged":
            actions.append("ready --undo")
            try:
                pr("ready", "--undo")
            except (OSError, subprocess.SubprocessError):
                record["undo_error"] = "gh_error"
            else:
                record.update(draft_restored=True, merged=False)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--approved", required=True, type=approvals, action="append")
    parser.add_argument("--repo", required=True, choices=[REPO])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--dry-run", action="store_true")
    parser.add_argument("--out", type=Path, default=Path("merge_approved_result.json"))
    parser.add_argument("--interval", type=float, default=30, help="poll interval in seconds")
    parser.add_argument("--timeout", type=float, default=900, help="wait limit in seconds")
    args = parser.parse_args(argv)
    if len(args.approved) != 1:
        parser.error("supply one comma-separated --approved list")
    if not (0 < args.interval < math.inf and 0 <= args.timeout < math.inf):
        parser.error("expected a positive interval and a non-negative timeout")

    report = dict(repo=args.repo, dry_run=not args.apply, results=[])

    def save():
        args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Check the destination before any remote write and checkpoint after each PR.
    save()
    merged, skipped, planned = [], [], []
    for record in args.approved[0]:
        try:
            process(args, record)
        except Skip as exc:
            record.update(status="skipped", reason=str(exc))
        except (OSError, subprocess.SubprocessError):
            reason = "merge_unconfirmed" if "merge" in record["actions"] else "gh_error"
            record.update(status="skipped", reason=reason)
        except (ValueError, TypeError, KeyError, AttributeError):
            record.update(status="skipped", reason="invalid_response")
        if record["status"] == "merged":
            merged.append(str(record["number"]))
        elif record["status"] == "dry_run":
            planned.append(str(record["number"]))
        else:
            skipped.append(f"{record['number']}:{record['reason']}")
        report["results"].append(record)
        save()

    preview = f" dry_run={','.join(planned)}" if not args.apply else ""
    print(f"MERGE_APPROVED_DONE merged={','.join(merged)} skipped={','.join(skipped)}{preview}")
    return int(bool(skipped))


if __name__ == "__main__":
    raise SystemExit(main())
