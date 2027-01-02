#!/usr/bin/env python3
"""Merge explicitly approved PRs in order. Supply verified approvals, not PR text.

Dry-run by default. Use --apply to update and merge.
See tools/merge_approved_README.md.
"""
from __future__ import annotations

import argparse
import base64
from contextlib import ExitStack
from datetime import datetime, timedelta, timezone
import fcntl
import hashlib
from itertools import zip_longest
import json
import math
import os
from pathlib import Path
import re
import subprocess
import tempfile
import time

REPO = "yusukefujiijp/ai-project"


class Skip(Exception):
    """Stop processing this PR only."""


JST = timezone(timedelta(hours=9))
LEGACY_END = datetime(2027, 1, 17, tzinfo=JST)  # exclusive
OID = r"[0-9a-f]{40}"
DIGEST = r"[0-9a-f]{64}"


def legacy_expired():
    return datetime.now(JST) >= LEGACY_END


def unique_fields(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON key")
    return result


def decode(data):
    return json.loads(data, object_pairs_hook=unique_fields)


def approvals(value):
    if isinstance(value, str) and value.lstrip().startswith("["):
        value = decode(value)
    if isinstance(value, list) and all(isinstance(v, str) for v in value):
        value = ",".join(value)
    if not isinstance(value, str):
        raise argparse.ArgumentTypeError("invalid approval list")
    records = []
    seen = set()
    for item in value.split(","):
        fields = item.split(":", 3)
        if len(fields) != 4:
            raise argparse.ArgumentTypeError("expected PR:KEY:CARD:YYYY-MM-DDTHH:MM:SS+09:00")
        number, key, card, approved_time = fields
        if not (re.fullmatch(r"[1-9][0-9]*", number)
                and re.fullmatch(r"(?:t[0-9]+s[0-9]+|[A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)+)", card, re.ASCII)
                and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\+09:00",
                                 approved_time)):
            raise argparse.ArgumentTypeError("invalid PR number, card ID or time")
        try:
            datetime.fromisoformat(approved_time)
        except ValueError:
            raise argparse.ArgumentTypeError("invalid approval date or time") from None
        if number in seen:
            raise argparse.ArgumentTypeError("duplicate PR number")
        seen.add(number)
        record = dict(number=int(number), card_id=card, approved_time=approved_time, actions=[])
        match = re.fullmatch(rf"p1\.({OID})\.({DIGEST})", key)
        if match:
            record.update(method="p1", approved_patch_id=match[1], approved_raw_sha256=match[2])
        elif re.fullmatch(r"[a-fA-F0-9]{7,40}", key):
            if legacy_expired():
                raise argparse.ArgumentTypeError("legacy approval expired: request a new card")
            record.update(method="legacy", approved_sha=key)
        else:
            raise argparse.ArgumentTypeError("unknown or incomplete approval key")
        records.append(record)
    return records


def git(directory, *args, data=b""):
    # No checkout, inherited Git configuration, replacement refs or external diff drivers.
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_TERMINAL_PROMPT="0", GIT_NO_REPLACE_OBJECTS="1", LC_ALL="C")
    try:
        return subprocess.check_output(["git", *args], cwd=directory, env=env,
                                       input=data, stderr=subprocess.PIPE, timeout=180)
    except (OSError, subprocess.SubprocessError) as exc:
        if args[0] == "merge-tree" and getattr(exc, "returncode", None) == 1:
            raise Skip("conflict") from None
        raise Skip("git_verification_failed") from None


def fetch(directory, *commits):
    if not all(re.fullmatch(OID, sha) for sha in commits):
        raise Skip("invalid_sha")
    git(directory, "fetch", "--no-tags", "--no-write-fetch-head",
        f"https://github.com/{REPO}.git", *commits)


def merge_base(directory, main, head):
    bases = git(directory, "merge-base", "--all", main, head).decode().splitlines()
    if len(bases) != 1 or not re.fullmatch(OID, bases[0]):
        raise Skip("ambiguous_merge_base")
    return bases[0]


def fingerprints(directory, raw):
    if not raw:
        raise Skip("empty_diff")
    output = git(directory, "patch-id", "--stable", data=raw)
    match = re.fullmatch(rb"([0-9a-f]{40}) [0-9a-f]{40}\n", output)
    if not match:
        raise Skip("invalid_patch_id")
    return dict(patch_id=match[1].decode(), raw_sha256=hashlib.sha256(raw).hexdigest())


def files_changed(directory, base, head):
    entries = git(directory, "diff", "--raw", "--no-abbrev", "-z", "--no-renames", base, head, "--")
    parts = entries.split(b"\0")
    if parts.pop() or not parts or len(parts) % 2:
        raise Skip("invalid_file_list")
    files = []
    for header, name in zip(parts[::2], parts[1::2]):
        old, new, src, dst, kind = header.decode().removeprefix(":").split()
        if not (new in ("100644", "100755") and re.fullmatch(OID, src) and re.fullmatch(OID, dst)
                and ((kind == "A" and old == "000000" and src == "0" * 40)
                     or (kind == "M" and old == new))):
            raise Skip("unsupported_change")
        before = git(directory, "cat-file", "blob", src) if kind == "M" else b""
        after = git(directory, "cat-file", "blob", dst)
        try:
            if b"\0" in before or b"\0" in after:
                raise Skip("binary")
            if "".join(before.decode().split()) == "".join(after.decode().split()):
                raise Skip("whitespace_only")
            files.append(dict(path=name.decode(), kind=kind, old_mode=old, new_mode=new))
        except UnicodeDecodeError:
            raise Skip("binary") from None
    return files


def verify_body(directory, base, head, raw, count):
    # GitHub may abbreviate object IDs. Check both prefixes against full IDs,
    # without normalizing a single byte of the input used for either fingerprint.
    full = git(directory, "diff", "--full-index", "--no-renames", "--no-color",
               "--no-ext-diff", "--no-textconv", base, head, "--")
    saw_hunk = False
    for expected, actual in zip_longest(full.split(b"\n"), raw.split(b"\n")):
        if expected is None or actual is None:
            raise Skip("incomplete_diff")
        if expected.startswith(b"index "):
            match = re.fullmatch(rb"index ([0-9a-f]{7,40})\.\.([0-9a-f]{7,40})(.*)", actual)
            ids, _, suffix = expected[6:].partition(b" ")
            left, right = ids.split(b"..")
            if not (match and left.startswith(match[1]) and right.startswith(match[2])
                    and match[3] == (b" " + suffix if suffix else b"")):
                raise Skip("incomplete_diff")
        elif expected != actual:
            raise Skip("incomplete_diff")
        elif expected.startswith(b"diff --git "):
            saw_hunk = False
        elif expected.startswith(b"@@ ") and not saw_hunk:
            count -= 1
            saw_hunk = True
    if count:
        raise Skip("incomplete_diff")


def fixed_diff(directory, main, head, raw):
    base = merge_base(directory, main, head)
    files = files_changed(directory, base, head)
    verify_body(directory, base, head, raw, len(files))
    return dict(main=main, head=head, merge_base=base, files=files)


def versions(directory):
    return dict(git=git(directory, "--version").decode().strip(),
                gh=gh("--version").decode().splitlines()[0])


def load_snapshot(args, record, digest):
    """The operator supplies a trusted archive independent of the queue and PR."""
    number = record["number"]
    folder = args.evidence_dir / record["card_id"]
    data = (folder / f"{number}.json").read_bytes()
    if not re.fullmatch(DIGEST, digest) or hashlib.sha256(data).hexdigest() != digest:
        raise Skip("snapshot_mismatch")
    answer = decode((folder / f"{number}.yes.json").read_bytes())
    if (type(answer["number"]) is not int or type(answer["head_only"]) is not bool or
            answer != dict(repo=REPO, number=number, card=record["card_id"], answer="Yes",
                           chat="Chief Bot", approved_time=record["approved_time"],
                           snapshot=digest, head_only=answer["head_only"])):
        raise Skip("answer_mismatch")
    snap = decode(data)
    raw = base64.b64decode(snap["diff_base64"], validate=True)
    expected = dict(patch_id=record["approved_patch_id"], raw_sha256=record["approved_raw_sha256"])
    if (snap["repo"] != REPO or type(snap["number"]) is not int
            or snap["number"] != number or snap["method"] != "p1"
            or snap["base"] != "main" or snap["versions"] != args.versions
            or type(snap["events"]) is not int or snap["events"] < 0
            or fingerprints(args.directory, raw) != expected
            or any(snap[k] != v for k, v in expected.items())):
        raise Skip("snapshot_mismatch")
    fetch(args.directory, snap["main"], snap["head"])
    fixed = fixed_diff(args.directory, snap["main"], snap["head"], raw)
    if fixed["merge_base"] != snap["main"] or any(snap[k] != v for k, v in fixed.items()):
        raise Skip("snapshot_mismatch")
    record.update(snapshot=digest, approved_head=snap["head"], approved_main=snap["main"],
                  head_only=answer["head_only"])
    return snap, raw


def change_events(number):
    # Include force pushes that move a ref away and back to the same SHA.
    query = """query($owner:String!, $name:String!, $number:Int!) {
      repository(owner:$owner, name:$name) { pullRequest(number:$number) {
        timelineItems(last:1, itemTypes:[HEAD_REF_FORCE_PUSHED_EVENT, BASE_REF_FORCE_PUSHED_EVENT,
          HEAD_REF_DELETED_EVENT, BASE_REF_CHANGED_EVENT]) { totalCount }
      } }
    }"""
    owner, name = REPO.split("/")
    result = decode(gh("api", "graphql", "-f", "query=" + query, "-f", "owner=" + owner,
                       "-f", "name=" + name, "-F", f"number={number}"))
    if result.get("errors"):
        raise Skip("unknown_history")
    count = result["data"]["repository"]["pullRequest"]["timelineItems"]["totalCount"]
    if type(count) is not int or count < 0:
        raise Skip("unknown_history")
    return count


def verify_update(directory, old, main, new):
    if merge_base(directory, main, old) == main or merge_base(directory, main, new) != main:
        raise Skip("unexpected_update")
    parents = git(directory, "show", "-s", "--format=%P", new).decode().split()
    if parents != [old, main]:
        raise Skip("unexpected_update")
    # merge-tree exits nonzero on conflicts, even when it prints a tree ID.
    tree = git(directory, "merge-tree", "--write-tree", old, main)
    if not re.fullmatch(rb"[0-9a-f]{40}\n", tree) or tree != git(directory, "show", "-s", "--format=%T", new):
        raise Skip("merge_tree_mismatch")


def journal_write(args, record, event, **values):
    entry = dict(event=event, snapshot=record["snapshot"], **values)
    try:
        args.journal.write(json.dumps(entry) + "\n")
        args.journal.flush()
        os.fsync(args.journal.fileno())
    except OSError:
        raise Skip("journal_error") from None


def verify_history(args, record, snap, raw, base, head):
    directory = args.directory
    main, previous = snap["main"], snap["head"]
    record["updates"] = []
    if record["head_only"] and (head != previous or merge_base(directory, base, head) != base):
        raise Skip("head_only")
    if args.journal:
        args.journal.seek(0)
        for line in args.journal:
            entry = decode(line)
            if entry["snapshot"] != record["snapshot"]:
                raise Skip("unknown_history")
            if entry["event"] == "merge":
                raise Skip("merge_unconfirmed")
            if entry != dict(event="request", snapshot=record["snapshot"], old=previous, main=entry["main"]):
                raise Skip("unknown_history")
            result = decode(next(args.journal, "null"))
            if not result or result != dict(entry, event="updated", head=result["head"]):
                raise Skip("unknown_history")
            new = result["head"]
            target = entry["main"]
            record["updates"].append(result)
            fetch(directory, target, new)
            if merge_base(directory, main, target) != main:
                raise Skip("unknown_history")
            verify_update(directory, previous, target, new)
            if fixed_diff(directory, target, new, raw)["files"] != snap["files"]:
                raise Skip("file_list_changed")
            main, previous = target, new
    if previous != head or merge_base(directory, main, base) != main:
        raise Skip("unknown_history")


def diff_locations(expected, actual):
    # Report only whitespace shapes and file headers, never lines of PR content.
    def shape(line):
        if line is None:
            return "∅"
        return re.sub(r"[^ \t\r\n]+", "…", line.decode(errors="replace")).translate(
            str.maketrans({" ": "·", "\t": "→", "\r": "␍", "\n": "␊"}))

    changes = []
    paths = [None, None]
    for index, pair in enumerate(zip_longest(expected.splitlines(True), actual.splitlines(True)), 1):
        for i, line in enumerate(pair):
            if line and line.startswith(b"diff --git "):
                paths[i] = line.decode(errors="replace").rstrip()
        if pair[0] != pair[1] and len(changes) < 20:
            changes.append(dict(line=index, files=paths.copy(), whitespace=list(map(shape, pair))))
    return changes


def gh(*args, timeout=60):
    # Keep the diff in bytes, including line endings. Never print gh output.
    env = dict(os.environ, GH_HOST="github.com", GH_PAGER="cat", NO_COLOR="1")
    env.pop("GH_FORCE_TTY", None)
    return subprocess.check_output(["gh", *args], stdin=subprocess.DEVNULL,
                                   stderr=subprocess.PIPE, timeout=timeout, env=env)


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


def workflow_run_id(check):
    if check["__typename"] == "StatusContext":
        return None
    # gh pr view exposes the Actions run URL, not the workflow file path.
    match = re.fullmatch(rf"https://github\.com/{re.escape(REPO)}/actions/runs/(\d+)(?:/job/\d+)?",
                         check.get("detailsUrl") or "")
    return match[1] if match else None


def listed_runs(head, missing):
    if len(missing) < 2:
        return {}
    # Bound the response even when many other runs share this head.
    per_page = min(100, len(missing))
    try:
        response = gh("api", f"repos/{REPO}/actions/runs?head_sha={head}&per_page={per_page}")
    except (OSError, subprocess.CalledProcessError):
        return {}  # Still require an exact lookup for every missing run.
    runs = json.loads(response)["workflow_runs"]
    if not isinstance(runs, list):
        raise Skip("invalid_response")
    listed = {}
    for run in runs:
        if type(run["id"]) is not int:
            raise Skip("invalid_response")
        run_id = str(run["id"])
        if run_id in missing:
            if run_id in listed:
                raise Skip("ambiguous_checks")
            listed[run_id] = run
    return listed


def workflow_path(run_id, head, paths, listed):
    if not run_id:
        return ""  # External checks cannot satisfy an Actions requirement.
    if run_id not in paths:
        run = listed.get(run_id)
        if run is None:  # A recent run may be missing or on another page.
            run = json.loads(gh("api", f"repos/{REPO}/actions/runs/{run_id}"))
            if type(run["id"]) is not int or str(run["id"]) != run_id:
                raise Skip("invalid_response")
        if run["head_sha"] != head:
            raise Skip("head_mismatch")
        if not isinstance(run["path"], str) or not run["path"].strip():
            raise Skip("invalid_response")
        paths[run_id] = run["path"]
    return paths[run_id]


def checks_passed(checks, required, record, paths):
    successful = set()
    pending = set()
    seen = set()
    rollup = [(check, workflow_run_id(check)) for check in checks]
    missing = {run_id for _, run_id in rollup if run_id and run_id not in paths}
    listed = listed_runs(record["head"], missing)
    for check, run_id in rollup:
        if check["__typename"] == "StatusContext":
            if check["state"] in ("ERROR", "FAILURE"):
                raise Skip("check_failed")
            if check["state"] != "SUCCESS":
                pending.add(("StatusContext", check.get("context", "")))
            continue
        path = workflow_path(run_id, record["head"], paths, listed)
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
        if "branch_updated" in record:
            record["latest_head"] = data["headRefOid"]
        return data

    preparing = args.snapshot is not None
    modern = record["method"] == "p1"
    directory = args.directory
    base = record["main_sha"] = main_sha(repo)
    last_main = base
    initial = view()
    head = record["initial_head"] = initial["headRefOid"]
    if not modern and not head.startswith(record["approved_sha"].lower()):
        raise Skip("head_mismatch")
    if record.get("retry_head", head) != head:
        raise Skip("head_mismatch")
    if record.get("retry_main", base) != base:
        raise Skip("main_changed")
    if initial["mergeable"] == "CONFLICTING":
        raise Skip("conflict")
    if modern:
        if preparing:
            events = change_events(number)
        else:
            snap, approved = args.snapshots[record["number"]]
            events = snap["events"]
        fetch(directory, base, head)
        if not preparing:
            verify_history(args, record, snap, approved, base, head)

    def guard():
        if change_events(number) != events:
            raise Skip("ref_history_changed")
        current = view()
        if current["headRefOid"] != head:
            raise Skip("head_mismatch")
        if current["mergeable"] == "CONFLICTING":
            raise Skip("conflict")
        if main_sha(repo) != base:
            raise Skip("main_changed")

    def read_diff():
        if not modern:
            return pr("diff", "--color=never")
        guard()
        raw = pr("diff", "--color=never")
        guard()
        ids = fingerprints(directory, raw)
        observed = dict(main=base, head=head, **ids)
        record.setdefault("comparisons", []).append(observed)
        if not preparing:
            mismatch = [k for k in ("patch_id", "raw_sha256") if observed[k] != snap[k]]
            if raw != approved or mismatch:
                record.update(mismatch=mismatch, differences=diff_locations(approved, raw))
                raise Skip("diff_changed")
        fixed = fixed_diff(directory, base, head, raw)
        observed["merge_base"] = fixed["merge_base"]
        if not preparing and fixed["files"] != snap["files"]:
            record["changed_files"] = fixed["files"]
            raise Skip("file_list_changed")
        if preparing:
            record["snapshot_data"] = dict(repo=repo, number=int(number), method="p1", base="main",
                                           versions=args.versions, events=events,
                                           diff_base64=base64.b64encode(raw).decode(),
                                           **fixed, **ids)
        return raw

    before = read_diff()
    record["diff_sha256"] = hashlib.sha256(before).hexdigest()
    if "retry_diff" in record and record["diff_sha256"] != record["retry_diff"]:
        raise Skip("diff_changed")

    if modern:
        behind = record["comparisons"][-1]["merge_base"] != base
        if preparing and behind:
            raise Skip("behind_main")
    else:
        comparison = json.loads(gh("api", f"{api}/compare/{base}...{head}?per_page=1"))
        behind = comparison["behind_by"]
        if type(behind) is not int or behind < 0:
            raise Skip("invalid_response")
    if behind:
        if args.apply and modern:
            guard()
        actions.append("update-branch")
        if not args.apply:
            record["post_update_verification"] = "未確認"
    if behind and args.apply:
        record.update(branch_updated=None, merged=False, head=None)
        try:
            request = dict(old=head, main=base)
            if modern:
                journal_write(args, record, "request", **request)
            elif legacy_expired():
                raise Skip("legacy_expired")
            gh("api", f"{api}/pulls/{number}/update-branch", "--method", "PUT",
               "-f", "expected_head_sha=" + head)
            for updated in poll(args, view):
                if updated["headRefOid"] != head:
                    head = record["head"] = updated["headRefOid"]
                    break
                if updated["mergeable"] == "CONFLICTING":
                    raise Skip("conflict")
            parents = json.loads(gh("api", f"{api}/commits/{head}"))["parents"]
            record["update_parents"] = [p["sha"] for p in parents]
            if record["update_parents"] != [record["initial_head"], base]:
                raise Skip("unexpected_update")
            if modern:
                fetch(directory, head)
                verify_update(directory, request["old"], base, head)
            record["branch_updated"] = True
        except subprocess.TimeoutExpired:
            record["branch_updated"] = "unknown"
            raise
        except Skip as exc:
            if str(exc) == "timeout":
                record["branch_updated"] = "unknown"
            raise
        if updated["mergeable"] == "CONFLICTING":
            raise Skip("conflict")

    record["head"] = head
    actions.append("compare_diff")
    after = read_diff()
    if before != after:
        record["new_diff_sha256"] = hashlib.sha256(after).hexdigest()
        raise Skip("diff_changed")
    if modern and behind and args.apply:
        journal_write(args, record, "updated", head=head, **request)
        record["updates"].append(dict(head=head, **request))
    required = required_checks(repo, base)
    record["required_checks"] = sorted(required)
    paths = {}

    def inspect(timeout):
        nonlocal last_main
        # The rollup and PR head must come from the same view.
        current = view(checks=True, timeout=timeout)
        if current["headRefOid"] != head:
            raise Skip("head_mismatch")
        if current["mergeable"] == "CONFLICTING":
            raise Skip("conflict")
        green = checks_passed(current["statusCheckRollup"] or [], required, record, paths)
        if modern and change_events(number) != events:
            raise Skip("ref_history_changed")
        last_main = main_sha(repo)
        if last_main != base:
            raise Skip("main_changed")
        return current, green

    def wait_for_checks():
        for current, green in poll(args, inspect):
            if preparing and (not green or current["mergeable"] != "MERGEABLE"):
                raise Skip("not_ready")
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

    if not modern and legacy_expired():
        raise Skip("legacy_expired")
    made_ready = False
    try:
        if current["isDraft"]:
            pr("ready")
            made_ready = True
            # Ready can trigger checks. Revalidate immediately, including main.
            current = wait_for_checks()
        if current["isDraft"] is not False:
            raise Skip("draft_changed")

        if modern:
            journal_write(args, record, "merge", head=head, main=base)
        elif legacy_expired():
            raise Skip("legacy_expired")
        actions.append("merge")
        record["merged"] = None
        try:
            pr("merge", "--squash", "--match-head-commit", head)
        except (OSError, subprocess.SubprocessError):
            if not modern:
                raise
            # The server may have completed the squash despite a lost response.
            record["merge_response"] = "unknown"
        result = json.loads(pr("view", "--json", "state,headRefOid,mergeCommit"))
        if "branch_updated" in record and isinstance(result.get("headRefOid"), str) \
                and re.fullmatch("[0-9a-f]{40}", result["headRefOid"]):
            record["latest_head"] = result["headRefOid"]
        if result["state"] == "OPEN":
            record["merged"] = False
        if result["state"] != "MERGED" or result["headRefOid"] != head:
            raise Skip("merge_unconfirmed")
        record.update(status="merged", merged=True, parent_matches_main=False)
        try:
            merge_sha = result["mergeCommit"]["oid"]
            if not isinstance(merge_sha, str) or not re.fullmatch("[0-9a-f]{40}", merge_sha):
                raise ValueError("invalid merge commit")
            record["merge_commit_sha"] = merge_sha
            commit = json.loads(gh("api", f"{api}/commits/{merge_sha}"))
            merge_parents = [parent["sha"] for parent in commit["parents"]]
            record["merge_parents"] = merge_parents
            record["parent_matches_main"] = merge_parents == [last_main]
        except (OSError, subprocess.SubprocessError, ValueError, TypeError, KeyError, AttributeError):
            record["parent_verification_error"] = "unable to read squash commit parents"
        if not record["parent_matches_main"]:
            record["message"] = (
                f"マージ済みですが、squash コミットの親がマージ前の main ({last_main}) と"
                "一致することを確認できませんでした。main の履歴を確認してください。"
            )
    finally:
        if made_ready and record.get("status") != "merged":
            actions.append("ready --undo")
            try:
                pr("ready", "--undo")
            except (OSError, subprocess.SubprocessError):
                record["undo_error"] = "gh_error"
            else:
                record["draft_restored"] = True
                if not modern or "merge" not in actions:
                    record["merged"] = False


def unchanged_before_writes(args, record):
    """True only while this PR has not started a branch update, ready, or merge.

    Origin: #294 on 2026-12-31. The first run hit gh_error and skipped without
    changing anything, and it was rerun by hand. Card t662s3509.
    """
    if "branch_updated" in record or "merge" in record["actions"]:
        return False
    if args.apply and ("update-branch" in record["actions"] or "ready" in record["actions"]):
        return False
    return True


def reset_for_retry(record):
    """Keep the same approval and the snapshot taken before the gh_error."""
    snapshot = {}
    if "initial_head" in record:
        snapshot["retry_head"] = record["initial_head"]
    if "diff_sha256" in record:
        snapshot["retry_diff"] = record["diff_sha256"]
    if "main_sha" in record:
        snapshot["retry_main"] = record["main_sha"]
    keys = ("number", "method", "approved_sha", "card_id", "approved_time", "snapshot",
            "approved_patch_id", "approved_raw_sha256", "approved_head", "approved_main", "head_only")
    kept = {key: record[key] for key in keys if key in record}
    record.clear()
    record.update(kept, actions=[], gh_error_retried=True, **snapshot)


def prepare_inputs(args, stack):
    if args.snapshot is not None:
        if args.apply or args.snapshot <= 0 or args.evidence_dir or args.digests:
            raise ValueError("snapshot is read-only and requires a positive PR number")
        records = [dict(number=args.snapshot, actions=[], method="p1")]
    elif args.queue:
        queue = decode(args.queue.read_bytes())
        if args.digests or queue["chat"] != "Chief Bot" or queue["answer"] != "Yes":
            raise ValueError("invalid queue")
        records = approvals(queue["approved"])
        if any(r["card_id"] != queue["card"] for r in records):
            raise ValueError("card mismatch")
        args.digests = queue.get("snapshots", {})
    else:
        if len(args.approved) != 1:
            raise ValueError("supply one comma-separated --approved list")
        records = approvals(args.approved[0])
        args.digests = decode(args.digests) if args.digests is not None else {}

    args.directory = None
    args.snapshots = {}
    args.journals = {}
    modern = [r for r in records if r["method"] == "p1"]
    if args.snapshot is None and (not isinstance(args.digests, dict)
                                  or set(args.digests) != {str(r["number"]) for r in modern}):
        raise ValueError("snapshot digests must match p1 PR numbers")
    if not modern:
        return records
    if args.snapshot is None and (not args.evidence_dir or
                                  args.out.resolve().is_relative_to(args.evidence_dir.resolve())):
        raise ValueError("supply independent --evidence-dir outside the report destination")
    args.directory = stack.enter_context(tempfile.TemporaryDirectory())
    git(args.directory, "init", "--bare", "--quiet", "--template=", "--object-format=sha1")
    args.versions = versions(args.directory)
    if args.snapshot is not None:
        return records
    for record in modern:
        number = record["number"]
        args.snapshots[number] = load_snapshot(args, record, args.digests[str(number)])
    for record in modern:
        number = record["number"]
        path = args.evidence_dir / record["card_id"] / f"{number}.updates.jsonl"
        if args.apply or path.exists():
            handle = stack.enter_context(path.open("a+" if args.apply else "r", encoding="utf-8"))
            fcntl.flock(handle, (fcntl.LOCK_EX if args.apply else fcntl.LOCK_SH) | fcntl.LOCK_NB)
            args.journals[number] = handle
    return records


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--approved", action="append")
    inputs.add_argument("--queue", type=Path)
    inputs.add_argument("--snapshot", type=int, metavar="PR")
    parser.add_argument("--evidence-dir", type=Path)
    parser.add_argument("--digests", help="JSON mapping PR numbers to snapshot SHA-256 for --approved")
    parser.add_argument("--repo", required=True, choices=[REPO])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--dry-run", action="store_true")
    parser.add_argument("--out", type=Path, default=Path("merge_approved_result.json"))
    parser.add_argument("--interval", type=float, default=30, help="poll interval in seconds")
    parser.add_argument("--timeout", type=float, default=900, help="wait limit in seconds")
    args = parser.parse_args(argv)
    if not (0 < args.interval < math.inf and 0 <= args.timeout < math.inf):
        parser.error("expected a positive interval and a non-negative timeout")
    with ExitStack() as stack:
        try:
            records = prepare_inputs(args, stack)
            if args.snapshot is not None:
                record, = records
                process(args, record)
                data = json.dumps(record["snapshot_data"], ensure_ascii=False).encode() + b"\n"
                with args.out.open("xb") as out:
                    out.write(data)
                print(f"snapshot={hashlib.sha256(data).hexdigest()}")
                return 0
        except (Skip, argparse.ArgumentTypeError) as exc:
            parser.error(str(exc))
        except (OSError, subprocess.SubprocessError, ValueError, TypeError, KeyError, AttributeError, IndexError):
            parser.error("invalid or unavailable queue, snapshot, approval or journal")
        return run_batch(args, records)


def run_batch(args, records):
    report = dict(repo=args.repo, dry_run=not args.apply, results=[])

    def save():
        args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Check the destination before any remote write and checkpoint after each PR.
    save()
    merged, skipped, planned, verification_failed = [], [], [], []
    for record in records:
        args.journal = args.journals.get(record["number"])
        retried = False
        while True:
            try:
                process(args, record)
                break
            except Skip as exc:
                record.update(status="skipped", reason=str(exc))
                break
            except (OSError, subprocess.SubprocessError):
                reason = "merge_unconfirmed" if "merge" in record["actions"] else "gh_error"
                # Retry once, with the same approval, only if nothing was changed yet.
                if (reason == "gh_error" and not retried
                        and unchanged_before_writes(args, record)):
                    retried = True
                    reset_for_retry(record)
                    continue
                record.update(status="skipped", reason=reason)
                break
            except (ValueError, TypeError, KeyError, AttributeError):
                record.update(status="skipped", reason="invalid_response")
                break
        if record["status"] == "skipped" and record["method"] == "p1":
            reason = record["reason"]
            if reason == "merge_unconfirmed" or "merge" in record["actions"]:
                message = "マージを再送せず、PR と main の実状態を確認してください。"
            elif reason in ("diff_changed", "file_list_changed", "head_only"):
                message = "差分または承認条件が変わりました。カードを出し直してください。"
            elif reason in ("timeout", "check_failed") and "wait_for_checks" in record["actions"]:
                message = "最終 head の CI とマージ可否を確認し、成功後に同じ記録で再照合してください。"
            else:
                message = "更新経路と差分を個別確認し、証明できなければ再提示してください。"
            record["message"] = message
        elif record["status"] == "skipped" and (
                record.get("branch_updated") == "unknown"
                or record.get("branch_updated") is True
                or ("branch_updated" in record and record.get("head"))):
            new_head = record.get("latest_head") or record.get("head")
            if new_head and new_head != record.get("initial_head"):
                message = f"新しい head で承認し直す: {new_head}"
            else:
                message = "ブランチ更新の結果が不明です。現在の head を確認し、新しい head で承認し直す。"
            if "merge" in record["actions"] and record.get("merged") is None:
                message = "マージ結果が不明です。PR が未マージであることを確認してから、" + message
            record["message"] = message
        if record.get("parent_matches_main") is False:
            merged.append(str(record["number"]))
            verification_failed.append(str(record["number"]))
        elif record["status"] == "merged":
            merged.append(str(record["number"]))
        elif record["status"] == "dry_run":
            planned.append(str(record["number"]))
        else:
            skipped.append(f"{record['number']}:{record['reason']}")
        report["results"].append(record)
        save()

    preview = f" dry_run={','.join(planned)}" if not args.apply else ""
    warning = f" parent_mismatch={','.join(verification_failed)}" if verification_failed else ""
    print(f"MERGE_APPROVED_DONE merged={','.join(merged)} skipped={','.join(skipped)}{preview}{warning}")
    return int(bool(skipped or verification_failed))


if __name__ == "__main__":
    raise SystemExit(main())
