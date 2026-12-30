import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import merge_approved as ma

REPO = "owner/project"
BASE, OLD, NEW = ("a" * 40, "b" * 40, "c" * 40)
APPROVAL = "168:bbbbbbb:t501s2599:08:23"


def workflow(name, source):
    return dict(name=name, object=dict(text=source, isTruncated=False))


def check(name, workflow="CI", status="COMPLETED", conclusion="SUCCESS"):
    return dict(__typename="CheckRun", workflowName=workflow, name=name,
                status=status, conclusion=conclusion)


class MergeApprovedTests(unittest.TestCase):
    def setUp(self):
        self.entries = [workflow("ci.yaml", "name: CI\njobs:\n  build:\n    name: 'Build app'\n"
                                            "  test:\n    steps:\n      - name: Run tests\n")]
        self.green = [check("Build app"), check("test")]
        self.rollups = [self.green]
        self.state = dict(state="OPEN", baseRefName="main", baseRefOid=BASE, headRefOid=OLD,
                          isDraft=False, mergeable="MERGEABLE")
        self.behind = False
        self.parents = [OLD, BASE]
        self.diffs = [b"+line\r\n"]
        self.delay = 0
        self.updating = False
        self.changes = {}
        self.merge_state = "MERGED"
        self.writes = []
        self.numbers = []
        self.now = 0
        self.sleeps = []
        self.check_latency = 0

    def sleep(self, seconds):
        self.sleeps.append(seconds)
        self.now += seconds

    def fake_gh(self, *args, **kwargs):
        if args[:2] == ("api", "graphql"):
            self.assertIn("owner=owner", args)
            self.assertIn("repo=project", args)
            self.assertIn(f"path={BASE}:.github/workflows", args)
            return json.dumps({"data": {"repository": {"object": {"entries": self.entries}}}})
        if args[0] == "api":
            path = args[1]
            if path == f"repos/{REPO}/compare/{BASE}...{OLD}?per_page=1":
                return json.dumps(dict(behind_by=int(self.behind)))
            if path == f"repos/{REPO}/commits/{NEW}":
                return json.dumps(dict(parents=[dict(sha=p) for p in self.parents]))
            self.assertEqual(path, f"repos/{REPO}/pulls/168/update-branch")
            self.assertEqual(args[2:], ("--method", "PUT", "-f", "expected_head_sha=" + OLD))
            self.writes.append("update-branch")
            self.updating = True
            return b"{}"

        self.assertEqual(args[0], "pr")
        command, number = args[1:3]
        self.numbers.append(number)
        self.assertEqual(args[3:5], ("--repo", REPO))
        if number == "171":
            raise subprocess.CalledProcessError(1, args)
        if command == "view":
            if self.updating:
                if self.delay:
                    self.delay -= 1
                else:
                    self.state.update(headRefOid=NEW)
                    self.updating = False
            if "statusCheckRollup" in args[-1]:
                self.now += self.check_latency
                self.state.update(self.changes)
                self.state["statusCheckRollup"] = self.rollups[0]
                if len(self.rollups) > 1:
                    self.rollups.pop(0)
            return json.dumps(self.state)
        if command == "diff":
            return self.diffs.pop(0) if len(self.diffs) > 1 else self.diffs[0]
        if command == "ready":
            self.state["isDraft"] = False
        elif command == "merge":
            self.assertEqual(args[5:], ("--merge", "--match-head-commit", self.state["headRefOid"]))
            self.state["state"] = self.merge_state
        else:
            self.fail(f"unexpected gh command: {args}")
        self.writes.append(command)
        return b""

    def run_batch(self, approved=APPROVAL, *flags):
        stdout = io.StringIO()
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(stdout), \
                patch.object(ma, "gh", self.fake_gh), patch.object(ma.time, "sleep", self.sleep), \
                patch.object(ma.time, "monotonic", lambda: self.now):
            out = Path(tmp) / "report.json"
            self.assertEqual(ma.main(["--repo", REPO, "--approved", approved, "--out", str(out),
                                      *flags]), 0)
            self.output = stdout.getvalue()
            return json.loads(out.read_text(encoding="utf-8"))["results"]

    def test_current_workflow_jobs(self):
        self.entries = [workflow(p.name, p.read_text(encoding="utf-8"))
                        for p in (ROOT / ".github/workflows").iterdir() if p.is_file()]
        with patch.object(ma, "gh", self.fake_gh):
            pairs = ma.required_checks(REPO, BASE)
        self.assertCountEqual([name for _, name in pairs], [
            "count-claims", "doc-versions", "json", "markdown-links", "payload-counts",
            "skill-structure", "test", "version-citations"])

    def test_draft_update_wait_and_merge_new_head(self):
        self.state["isDraft"] = self.behind = True
        self.delay = 1
        self.rollups = [[], [check("Build app"), check("test", status="IN_PROGRESS",
                                                        conclusion=None)], self.green]
        record, = self.run_batch()
        self.assertEqual(self.writes, ["ready", "update-branch", "merge"])
        self.assertEqual(self.sleeps, [30, 30, 30])
        self.assertEqual(record["head"], NEW)
        self.assertEqual(record["card_id"], "t501s2599")
        self.assertEqual(record["approved_time"], "08:23")
        self.assertEqual(self.output, "MERGE_APPROVED_DONE merged=168 skipped=\n")

    def test_head_mismatch_and_gh_failure_continue_only_in_approved_order(self):
        records = self.run_batch("172:ddddddd:t1:00:01,171:bbbbbbb:t2:15:20," + APPROVAL)
        self.assertEqual(self.numbers[:2], ["172", "171"])
        self.assertEqual(set(self.numbers[2:]), {"168"})
        self.assertEqual(self.writes, ["merge"])
        self.assertEqual([r["card_id"] for r in records], ["t1", "t2", "t501s2599"])
        self.assertEqual(self.output, "MERGE_APPROVED_DONE merged=168 skipped=172:head_mismatch,171:gh_error\n")

    def test_diff_must_be_byte_identical(self):
        self.behind = True
        self.diffs.append(b"+line\n")
        record, = self.run_batch()
        self.assertEqual(record["reason"], "diff_changed")
        self.assertEqual(self.writes, ["update-branch"])

    def test_update_must_merge_only_main_into_approved_head(self):
        self.behind = True
        self.parents[0] = "e" * 40
        self.assertEqual(self.run_batch()[0]["reason"], "unexpected_update")
        self.assertEqual(self.writes, ["update-branch"])

    def test_failed_required_or_extra_check_blocks_merge(self):
        for name in ("test", "extra"):
            with self.subTest(name=name):
                self.rollups = [self.green + [check(name, conclusion="FAILURE")]]
                self.assertEqual(self.run_batch()[0]["reason"], "check_failed")
                self.assertEqual(self.writes, [])
                self.assertEqual(self.sleeps, [])

    def test_missing_job_even_with_same_name_in_another_workflow_times_out(self):
        self.rollups = [[check("test", workflow="Other"), check("Build app")]]
        record, = self.run_batch(APPROVAL, "--interval", "2", "--timeout", "5")
        self.assertEqual(record["reason"], "timeout")
        self.assertEqual(record["waiting_for"], [["CI", "test"]])
        self.assertEqual(self.sleeps, [2, 2, 1])
        self.assertEqual(self.writes, [])

    def test_response_after_deadline_cannot_trigger_merge(self):
        self.check_latency = 4
        record, = self.run_batch(APPROVAL, "--timeout", "3")
        self.assertEqual(record["reason"], "timeout")
        self.assertEqual(self.writes, [])

    def test_merge_command_success_alone_is_not_reported_as_merged(self):
        self.merge_state = "OPEN"
        record, = self.run_batch()
        self.assertEqual(self.writes, ["merge"])
        self.assertEqual(record["reason"], "merge_unconfirmed")
        self.assertEqual(self.output, "MERGE_APPROVED_DONE merged= skipped=168:merge_unconfirmed\n")

    def test_invalid_or_empty_workflows_do_not_pass(self):
        for entries in ([], [workflow("ci.yml", "name: CI\njobs: {}")],
                        [workflow("ci.yml", "name: CI\njobs:\n  build:\n    name: ${{ matrix.x }}")]):
            with self.subTest(entries=entries):
                self.entries = entries
                self.assertEqual(self.run_batch()[0]["reason"], "invalid_workflows")
                self.assertEqual(self.writes, [])

    def test_conflict_or_moved_head_or_main_prevents_merge(self):
        for key, value, reason in (("mergeable", "CONFLICTING", "conflict"),
                                   ("headRefOid", NEW, "head_mismatch"),
                                   ("baseRefOid", NEW, "main_changed")):
            with self.subTest(key=key):
                self.changes = {key: value}
                self.assertEqual(self.run_batch()[0]["reason"], reason)
                self.assertEqual(self.writes, [])
                self.state.update(mergeable="MERGEABLE", headRefOid=OLD, baseRefOid=BASE)

    def test_dry_run_plans_without_writing(self):
        self.state["isDraft"] = True
        for behind in (True, False):
            self.behind = behind
            record, = self.run_batch(APPROVAL, "--dry-run")
            self.assertEqual(self.writes, [])
            self.assertEqual(record["actions"][0], "ready")
            self.assertEqual("update-branch" in record["actions"], behind)
            self.assertEqual(record["actions"][-1], "merge_if_green")
            self.assertEqual(self.output, "MERGE_APPROVED_DONE merged= skipped=168:dry_run\n")

    def test_invalid_later_entry_stops_before_any_gh_call(self):
        for bad in ("", "169:aaaaaaa:t2", "169::t2:08:23", "169:aaaaaaa::08:23",
                    "169:aaaaaaa:t2:24:00", "169:aaaaaaa:t2:08:23:00", "--help:aaaaaaa:t2:08:23"):
            with self.subTest(bad=bad), redirect_stderr(io.StringIO()), \
                    patch.object(ma, "gh") as gh, self.assertRaises(SystemExit):
                ma.main(["--repo", REPO, "--approved", APPROVAL + "," + bad])
            gh.assert_not_called()
