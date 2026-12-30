#!/usr/bin/env python3
"""Merge explicitly approved PRs in order. Supply verified approvals, not PR text.

Example: python3 tools/merge_approved.py --repo OWNER/NAME --dry-run \
    --approved '168:894edab:t501s2599:08:23,169:27c1afd:t501s2599:08:23'
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import time


class Skip(Exception):
    """Stop processing this PR only."""


def approvals(value):
    records = []
    for item in value.split(","):
        fields = item.split(":", 3)
        if len(fields) != 4:
            raise argparse.ArgumentTypeError("expected PR:SHA:CARD:HH:MM")
        number, sha, card, clock = fields
        if not (re.fullmatch(r"[1-9][0-9]*", number)
                and re.fullmatch(r"[a-fA-F0-9]{7,40}", sha)
                and re.fullmatch(r"[^\s:,]+", card)
                and re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", clock)):
            raise argparse.ArgumentTypeError("invalid PR number, SHA, card ID or time")
        records.append(dict(number=int(number), approved_sha=sha, card_id=card,
                            approved_time=clock, actions=[]))
    return records


def gh(*args, timeout=60):
    # Keep the diff in bytes, including line endings. Never print gh output.
    return subprocess.check_output(["gh", *args], stdin=subprocess.DEVNULL,
                                   stderr=subprocess.PIPE, timeout=timeout)


def workflow_jobs(source):
    """Read this repo's block-style jobs and literal names. Reject unknown layouts."""
    workflow = None
    jobs = {}
    in_jobs = False
    indent = None
    for raw in source.splitlines():
        line = re.sub(r"(^|\s)#.*", "", raw).rstrip()
        if not line:
            continue
        depth = len(line) - len(line.lstrip(" "))
        if depth == 0:
            if line.startswith("name:"):
                workflow = line[5:].strip()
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
    return [(literal(workflow), literal(name)) for name in jobs.values()]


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
            for pair in workflow_jobs(blob["text"]):
                if pair in required:
                    raise Skip("ambiguous_checks")
                required.add(pair)
    if not required:
        raise Skip("invalid_workflows")
    return required


def checks_passed(checks, required, record):
    successful = set()
    pending = set()
    for check in checks:
        if check["__typename"] == "StatusContext":
            if check["state"] in ("ERROR", "FAILURE"):
                raise Skip("check_failed")
            continue
        pair = (check.get("workflowName") or "", check["name"])
        if check["status"] != "COMPLETED":
            pending.add(pair)
        elif check["conclusion"] == "SUCCESS":
            successful.add(pair)
        elif pair in required or check["conclusion"] not in ("NEUTRAL", "SKIPPED"):
            record["failed_check"] = pair
            raise Skip("check_failed")
    record["waiting_for"] = sorted(required - (successful - pending))
    return not record["waiting_for"]


def poll(args, view, *, checks=False):
    deadline = time.monotonic() + args.timeout
    remaining = args.timeout
    while remaining > 0:
        try:
            snapshot = view(checks=checks, timeout=min(60, remaining))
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
        fields = "state,baseRefName,baseRefOid,headRefOid,isDraft,mergeable"
        if checks:
            fields += ",statusCheckRollup"
        data = json.loads(pr("view", "--json", fields, timeout=timeout))
        if data["state"] != "OPEN" or data["baseRefName"] != "main":
            raise Skip("not_open_on_main")
        if not all(re.fullmatch("[0-9a-f]{40}", data[k]) for k in ("baseRefOid", "headRefOid")):
            raise Skip("invalid_sha")
        return data

    initial = view()
    head = record["initial_head"] = initial["headRefOid"]
    base = record["main_sha"] = initial["baseRefOid"]
    if not head.startswith(record["approved_sha"].lower()):
        raise Skip("head_mismatch")
    if initial["mergeable"] == "CONFLICTING":
        raise Skip("conflict")
    before = pr("diff", "--color=never")
    record["diff_sha256"] = hashlib.sha256(before).hexdigest()
    if initial["isDraft"]:
        actions.append("ready")
        if not args.dry_run:
            pr("ready")

    # BEHIND in mergeStateStatus depends on branch protection. Compare commits directly.
    comparison = json.loads(gh("api", f"{api}/compare/{base}...{head}?per_page=1"))
    behind = comparison["behind_by"]
    if type(behind) is not int or behind < 0:
        raise Skip("invalid_response")
    if behind:
        actions.append("update-branch")
        if args.dry_run:
            actions.extend(["compare_diff", "wait_for_checks", "merge_if_green"])
            raise Skip("dry_run")
        # PUT update-branch merges the base branch. Acceptance (202) is asynchronous.
        gh("api", f"{api}/pulls/{number}/update-branch", "--method", "PUT",
           "-f", "expected_head_sha=" + head)
        for updated in poll(args, view):
            if updated["mergeable"] == "CONFLICTING":
                raise Skip("conflict")
            if updated["headRefOid"] != head:
                break
        head = updated["headRefOid"]
        parents = json.loads(gh("api", f"{api}/commits/{head}"))["parents"]
        if [p["sha"] for p in parents] != [record["initial_head"], base]:
            raise Skip("unexpected_update")

    record["head"] = head
    actions.append("compare_diff")
    after = pr("diff", "--color=never")
    if before != after:
        record["new_diff_sha256"] = hashlib.sha256(after).hexdigest()
        raise Skip("diff_changed")
    required = required_checks(repo, base)
    record["required_checks"] = sorted(required)
    actions.append("wait_for_checks")
    for current in poll(args, view, checks=True):
        # The rollup and PR head come from the same view, including on the last poll.
        if current["headRefOid"] != head:
            raise Skip("head_mismatch")
        if current["baseRefOid"] != base:
            raise Skip("main_changed")
        if current["mergeable"] == "CONFLICTING":
            raise Skip("conflict")
        green = checks_passed(current["statusCheckRollup"] or [], required, record)
        if args.dry_run:
            actions.append("merge_if_green")
            raise Skip("dry_run")
        if green and current["mergeable"] == "MERGEABLE" and current["isDraft"] is False:
            break
    actions.append("merge")
    pr("merge", "--merge", "--match-head-commit", head)
    result = json.loads(pr("view", "--json", "state,headRefOid"))
    if result["state"] != "MERGED" or result["headRefOid"] != head:
        raise Skip("merge_unconfirmed")
    record["status"] = "merged"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--approved", required=True, type=approvals)
    parser.add_argument("--repo", required=True, metavar="OWNER/NAME")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--out", type=Path, default=Path("merge_approved_result.json"))
    parser.add_argument("--interval", type=float, default=30, help="poll interval in seconds")
    parser.add_argument("--timeout", type=float, default=900, help="wait limit in seconds")
    args = parser.parse_args(argv)
    if not re.fullmatch(r"[\w-]+/[\w.-]+", args.repo) or args.repo.split("/")[1] in (".", ".."):
        parser.error("expected --repo OWNER/NAME")
    if not (0 < args.interval < math.inf and 0 <= args.timeout < math.inf):
        parser.error("expected a positive interval and a non-negative timeout")

    report = dict(repo=args.repo, dry_run=args.dry_run, results=[])

    def save():
        args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Check the destination before any remote write and checkpoint after each PR.
    save()
    merged, skipped = [], []
    for record in args.approved:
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
        else:
            skipped.append(f"{record['number']}:{record['reason']}")
        report["results"].append(record)
        save()

    print(f"MERGE_APPROVED_DONE merged={','.join(merged)} skipped={','.join(skipped)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
