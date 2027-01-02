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

REPO = "yusukefujiijp/ai-project"
CI = ".github/workflows/ci.yaml"
BASE, OLD, NEW = ("a" * 40, "b" * 40, "c" * 40)
RUNS = f"repos/{REPO}/actions/runs"
LIST = f"{RUNS}?head_sha={OLD}&per_page=2"
SQUASH = "d" * 40
APPROVAL = "168:bbbbbbb:t501s2599:2026-12-30T08:23:00+09:00"


def workflow(name, source):
    return dict(name=name, object=dict(text=source, isTruncated=False))


def check(name, run=1, status="COMPLETED", conclusion="SUCCESS"):
    return dict(__typename="CheckRun", workflowName="CI", name=name,
                detailsUrl=f"https://github.com/{REPO}/actions/runs/{run}/job/42",
                status=status, conclusion=conclusion)


class MergeApprovedTests(unittest.TestCase):
    def setUp(self):
        self.entries = [workflow("ci.yaml", "name: CI\njobs:\n  build:\n    name: 'Build app'\n"
                                            "  test:\n    steps:\n      - name: Run tests\n")]
        self.green = [check("Build app"), check("test")]
        self.rollups = [self.green]
        self.state = dict(state="OPEN", baseRefName="main", baseRefOid=BASE, headRefOid=OLD,
                          isCrossRepository=False, isDraft=False, mergeable="MERGEABLE")
        self.refs = [BASE]
        self.base = BASE
        self.events = []
        self.run_paths = {1: CI, 2: ".github/workflows/other.yml"}
        self.run_head = None
        self.run_reads = []
        self.list_response = None
        self.fail_merge = False
        self.fail_undo = False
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
        self.merge_parents = None
        self.merge_commit = dict(oid=SQUASH)
        self.faults = {}

    def sleep(self, seconds):
        self.sleeps.append(seconds)
        self.now += seconds

    def fake_gh(self, *args, **kwargs):
        if args[:2] == ("api", "graphql"):
            self.assertIn("owner=yusukefujiijp", args)
            self.assertIn("repo=ai-project", args)
            self.assertIn(f"path={self.base}:.github/workflows", args)
            return json.dumps({"data": {"repository": {"object": {"entries": self.entries}}}})
        if args[0] == "api":
            path = args[1]
            if path.startswith(RUNS):
                self.assertEqual(len(args), 2)
                self.run_reads.append(path)
            if path in self.faults:
                raise self.faults[path]
            if path == f"repos/{REPO}/git/ref/heads/main":
                self.events.append("main")
                sha = self.refs.pop(0) if len(self.refs) > 1 else self.refs[0]
                self.last_main = sha
                return json.dumps(dict(object=dict(sha=sha)))
            if path == f"{RUNS}?head_sha={self.state['headRefOid']}&per_page=2":
                if self.list_response is not None:
                    return self.list_response
                return json.dumps(dict(workflow_runs=[
                    dict(id=i, head_sha=self.run_head or self.state["headRefOid"], path=path)
                    for i, path in self.run_paths.items()]))
            if path.startswith(f"{RUNS}/"):
                run = int(path.split("/")[-1])
                return json.dumps(dict(id=run, head_sha=self.run_head or self.state["headRefOid"],
                                       path=self.run_paths[run]))
            if path == f"repos/{REPO}/compare/{self.base}...{OLD}?per_page=1":
                return json.dumps(dict(behind_by=int(self.behind)))
            if path == f"repos/{REPO}/commits/{SQUASH}":
                parents = [self.last_main] if self.merge_parents is None else self.merge_parents
                return json.dumps(dict(parents=[dict(sha=parent) for parent in parents]))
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
            if args[-1] == "state,headRefOid,mergeCommit":
                return json.dumps(dict(state=self.merge_state, headRefOid=self.state["headRefOid"],
                                       mergeCommit=self.merge_commit))
            self.assertIn("isCrossRepository", args[-1])
            if self.updating:
                if self.delay:
                    self.delay -= 1
                else:
                    self.state.update(headRefOid=NEW)
                    self.updating = False
            if "statusCheckRollup" in args[-1]:
                self.events.append("checks")
                self.now += self.check_latency
                self.state.update(self.changes)
                self.state["statusCheckRollup"] = self.rollups[0]
                if len(self.rollups) > 1:
                    self.rollups.pop(0)
            return json.dumps(self.state)
        if command == "diff":
            return self.diffs.pop(0) if len(self.diffs) > 1 else self.diffs[0]
        self.events.append(command)
        if command == "ready":
            self.assertIn(args[5:], ((), ("--undo",)))
            undo = "--undo" in args
            self.writes.append("ready --undo" if undo else "ready")
            if undo and self.fail_undo:
                raise subprocess.CalledProcessError(1, args)
            self.state["isDraft"] = undo
        elif command == "merge":
            self.assertEqual(args[5:], ("--squash", "--match-head-commit", self.state["headRefOid"]))
            self.writes.append(command)
            if self.fail_merge:
                raise subprocess.CalledProcessError(1, args)
            if self.merge_state == "MERGED":
                self.base = self.refs[0]
        else:
            self.fail(f"unexpected gh command: {args}")
        return b""

    def run_batch(self, approved=APPROVAL, *flags, apply=True):
        stdout = io.StringIO()
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(stdout), \
                patch.object(ma, "gh", self.fake_gh), patch.object(ma.time, "sleep", self.sleep), \
                patch.object(ma.time, "monotonic", lambda: self.now):
            out = Path(tmp) / "report.json"
            argv = ["--repo", REPO, "--approved", approved, "--out", str(out), *flags]
            if apply:
                argv.append("--apply")
            self.exit_code = ma.main(argv)
            self.output = stdout.getvalue()
            report = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(report["dry_run"], not apply)
            skipped = any(r["status"] == "skipped" or r.get("parent_matches_main") is False
                          for r in report["results"])
            self.assertEqual(self.exit_code, int(skipped))
            return report["results"]

    def test_current_workflow_jobs(self):
        self.entries = [workflow(p.name, p.read_text(encoding="utf-8"))
                        for p in (ROOT / ".github/workflows").iterdir() if p.is_file()]
        with patch.object(ma, "gh", self.fake_gh):
            pairs = ma.required_checks(REPO, BASE)
        self.assertCountEqual([name for _, name in pairs], [
            "count-claims", "doc-versions", "json", "markdown-links", "overlap", "payload-counts",
            "skill-structure", "test", "version-citations"])

    def test_draft_update_wait_and_squash_new_head(self):
        self.state["isDraft"] = self.behind = True
        self.state["baseRefOid"] = "f" * 40  # Stale PR metadata must be ignored.
        self.delay = 1
        self.rollups = [[], [check("Build app"), check("test", status="IN_PROGRESS",
                                                        conclusion=None)], self.green]
        record, = self.run_batch()
        self.assertEqual(self.exit_code, 0)
        self.assertEqual(self.writes, ["update-branch", "ready", "merge"])
        self.assertEqual(self.events[-6:], ["checks", "main", "ready", "checks", "main", "merge"])
        self.assertEqual(record["main_sha"], BASE)
        self.assertTrue(record["branch_updated"])
        self.assertTrue(record["merged"])
        self.assertEqual(self.sleeps, [30, 30, 30])
        self.assertEqual(record["head"], NEW)
        self.assertEqual(record["card_id"], "t501s2599")
        self.assertTrue(record["approved_time"].endswith("T08:23:00+09:00"))
        self.assertEqual(self.output, "MERGE_APPROVED_DONE merged=168 skipped=\n")

    def test_head_mismatch_and_gh_failure_continue_only_in_approved_order(self):
        records = self.run_batch("172:ddddddd:t1s1:2026-12-30T00:01:00+09:00,171:bbbbbbb:t2s2:2026-12-30T15:20:00+09:00," + APPROVAL)
        self.assertNotEqual(self.exit_code, 0)
        self.assertEqual(self.numbers[:2], ["172", "171"])
        # 171 fails with gh_error before any write, so it is retried once.
        self.assertEqual(self.numbers[2], "171")
        self.assertEqual(set(self.numbers[3:]), {"168"})
        self.assertEqual(self.writes, ["merge"])
        self.assertEqual([r["card_id"] for r in records], ["t1s1", "t2s2", "t501s2599"])
        self.assertEqual(self.output, "MERGE_APPROVED_DONE merged=168 skipped=172:head_mismatch,171:gh_error\n")

    def test_diff_must_be_byte_identical(self):
        self.behind = True
        self.diffs.append(b"+line\n")
        record, = self.run_batch()
        self.assertEqual(record["reason"], "diff_changed")
        self.assertIs(record["branch_updated"], True)
        self.assertIs(record["merged"], False)
        self.assertEqual(record["head"], NEW)
        self.assertEqual(self.writes, ["update-branch"])

    def test_update_must_merge_only_main_into_approved_head(self):
        self.behind = True
        self.parents[0] = "e" * 40
        self.assertEqual(self.run_batch()[0]["reason"], "unexpected_update")
        self.assertEqual(self.writes, ["update-branch"])

    def test_failed_required_or_extra_check_blocks_merge(self):
        for name in ("test", "extra"):
            with self.subTest(name=name):
                self.state["isDraft"] = True
                self.rollups = [[check("Build app"), check(name, conclusion="FAILURE")]]
                self.assertEqual(self.run_batch()[0]["reason"], "check_failed")
                self.assertEqual(self.writes, [])
                self.assertEqual(self.sleeps, [])

    def test_missing_job_even_with_same_name_in_another_workflow_times_out(self):
        self.rollups = [[check("test", run=2), check("Build app")]]
        record, = self.run_batch(APPROVAL, "--interval", "2", "--timeout", "5")
        self.assertEqual(record["reason"], "timeout")
        self.assertEqual(record["waiting_for"], [[CI, "test"]])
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
        self.assertNotEqual(self.exit_code, 0)
        self.assertEqual(self.output, "MERGE_APPROVED_DONE merged= skipped=168:merge_unconfirmed\n")

    def test_invalid_or_empty_workflows_do_not_pass(self):
        for entries in ([], [workflow("ci.yml", "name: CI\njobs: {}")],
                        [workflow("ci.yml", "name: CI\njobs:\n  build:\n    name: ${{ matrix.x }}")]):
            with self.subTest(entries=entries):
                self.entries = entries
                self.assertEqual(self.run_batch()[0]["reason"], "invalid_workflows")
                self.assertEqual(self.writes, [])

    def test_conflict_or_moved_head_or_cross_repository_prevents_merge(self):
        for key, value, reason in (("mergeable", "CONFLICTING", "conflict"),
                                   ("headRefOid", NEW, "head_mismatch"),
                                   ("isCrossRepository", True, "cross_repository")):
            with self.subTest(key=key):
                self.changes = {key: value}
                self.assertEqual(self.run_batch()[0]["reason"], reason)
                self.assertEqual(self.writes, [])
                self.state.update(mergeable="MERGEABLE", headRefOid=OLD, baseRefOid=BASE)

    def test_main_moves_immediately_before_merge(self):
        self.refs = [BASE, NEW]
        record, = self.run_batch()
        self.assertEqual(record["reason"], "main_changed")
        self.assertNotEqual(self.exit_code, 0)
        self.assertEqual(self.writes, [])

    def test_each_pr_uses_fresh_main_after_previous_merge(self):
        self.refs = [BASE, BASE, NEW, NEW]
        records = self.run_batch(APPROVAL + ",169:bbbbbbb:t2s3:2026-12-30T09:00:00+09:00")
        self.assertEqual([r["main_sha"] for r in records], [BASE, NEW])
        self.assertEqual(self.writes, ["merge", "merge"])
        self.assertEqual(self.events, ["main", "checks", "main", "merge"] * 2)

    def test_main_moves_after_ready_restores_draft(self):
        self.state["isDraft"] = True
        self.refs = [BASE, BASE, NEW]
        record, = self.run_batch()
        self.assertEqual(record["reason"], "main_changed")
        self.assertEqual(self.writes, ["ready", "ready --undo"])
        self.assertTrue(self.state["isDraft"])
        self.assertTrue(record["draft_restored"])

    def test_merge_error_restores_draft(self):
        self.behind = self.state["isDraft"] = self.fail_merge = True
        record, = self.run_batch()
        self.assertEqual(record["reason"], "merge_unconfirmed")
        self.assertEqual(self.writes, ["update-branch", "ready", "merge", "ready --undo"])
        self.assertIs(record["branch_updated"], True)
        self.assertIs(record["merged"], False)
        self.assertEqual(record["head"], NEW)
        self.assertTrue(self.state["isDraft"])

    def test_undo_failure_preserves_original_reason(self):
        self.state["isDraft"] = self.fail_undo = True
        self.rollups = [self.green, [check("test", conclusion="FAILURE")]]
        record, = self.run_batch()
        self.assertEqual(record["reason"], "check_failed")
        self.assertEqual(record["undo_error"], "gh_error")
        self.assertEqual(self.writes, ["ready", "ready --undo"])

    def test_pending_context_and_optional_job_both_block_merge(self):
        pending = dict(__typename="StatusContext", context="external", state="PENDING")
        extra = check("extra", status="IN_PROGRESS", conclusion=None)
        self.rollups = [self.green + [pending], self.green + [extra],
                        self.green + [dict(pending, state="SUCCESS"), check("extra")]]
        record, = self.run_batch()
        self.assertEqual(self.sleeps, [30, 30])
        self.assertEqual(record["status"], "merged")
        self.assertEqual(self.events[-2:], ["main", "merge"])

    def test_pending_context_after_ready_times_out_and_restores_draft(self):
        self.state["isDraft"] = True
        pending = dict(__typename="StatusContext", context="external", state="PENDING")
        self.rollups = [self.green, self.green + [pending]]
        record, = self.run_batch(APPROVAL, "--timeout", "1")
        self.assertEqual(record["reason"], "timeout")
        self.assertEqual(record["waiting_for"], [["StatusContext", "external"]])
        self.assertEqual(self.writes, ["ready", "ready --undo"])

    def test_duplicate_job_in_main_workflow_is_ambiguous(self):
        self.entries = [workflow("ci.yaml", "jobs:\n  first:\n    name: test\n  test:\n")]
        record, = self.run_batch()
        self.assertEqual(record["reason"], "ambiguous_checks")
        self.assertEqual(self.writes, [])

    def test_duplicate_path_and_job_in_rollup_is_ambiguous(self):
        self.run_paths[2] = CI
        self.rollups = [self.green + [check("test", run=2)]]
        record, = self.run_batch()
        self.assertEqual(record["reason"], "ambiguous_checks")
        self.assertEqual(self.writes, [])

    def test_identical_names_distinguished_by_file_path(self):
        self.entries.append(workflow("other.yml", "name: CI\njobs:\n  test:\n"))
        self.rollups = [self.green + [check("test", run=2)]]
        record, = self.run_batch()
        self.assertEqual(record["status"], "merged")
        self.assertIn([self.run_paths[2], "test"], record["required_checks"])

    def test_one_run_lookup_per_uncached_id_or_batch(self):
        self.state["isDraft"] = True
        self.rollups = [[check("Build app"), check("extra", 2)], self.green + [check("extra", 2)]]
        record, = self.run_batch()
        self.assertEqual(self.run_reads, [LIST])
        self.assertEqual(self.sleeps, [30])
        self.assertEqual(self.writes, ["ready", "merge"])
        self.assertEqual(record["status"], "merged")

    def test_list_page_size_is_capped_at_github_limit(self):
        with patch.object(ma, "gh", return_value=b'{"workflow_runs": []}') as gh:
            self.assertEqual(ma.listed_runs(OLD, {str(i) for i in range(1, 106)}), {})
        gh.assert_called_once_with("api", f"{RUNS}?head_sha={OLD}&per_page=100")

    def test_single_uncached_run_and_external_urls_do_not_trigger_list(self):
        external = dict(check("test"), detailsUrl="https://github.com/other/repo/actions/runs/2")
        self.rollups = [[check("Build app"), external], self.green + [check("extra", 2)]]
        self.assertEqual(self.run_batch()[0]["status"], "merged")
        self.assertEqual(self.sleeps, [30])
        self.assertEqual(self.run_reads, [f"{RUNS}/1", f"{RUNS}/2"])

    def test_incomplete_page_only_looks_up_missing_id_and_ignores_unrequested_runs(self):
        self.list_response = json.dumps(dict(workflow_runs=[
            dict(id=3, head_sha=OLD, path=CI), dict(id=2, head_sha=OLD, path=self.run_paths[2])]))
        self.run_paths[3] = CI
        self.rollups = [[check("Build app"), check("extra", 2)], self.green + [check("extra", 3)]]
        self.assertEqual(self.run_batch()[0]["status"], "merged")
        self.assertEqual(self.run_reads, [LIST, f"{RUNS}/1", f"{RUNS}/3"])

    def test_list_failure_requires_verified_individual_reads(self):
        for failure, reason in ((None, None), (OSError(), "gh_error"),
                                (subprocess.TimeoutExpired("gh", 60), "timeout")):
            with self.subTest(reason=reason):
                self.setUp()
                self.rollups = [self.green + [check("extra", 2)]]
                self.faults[LIST] = subprocess.CalledProcessError(1, "gh")
                if failure:
                    self.faults[f"{RUNS}/2"] = failure
                record, = self.run_batch()
                reads = [LIST, f"{RUNS}/1", f"{RUNS}/2"]
                # gh_error before any write is retried once, so the same reads happen twice.
                self.assertEqual(self.run_reads, reads * 2 if reason == "gh_error" else reads)
                self.assertEqual(record.get("reason"), reason)
                self.assertEqual(self.writes, [] if failure else ["merge"])

    def test_malformed_or_ambiguous_runs_never_make_draft_ready(self):
        run = dict(id=1, head_sha=OLD, path=CI)
        self.state["isDraft"] = True
        self.rollups = [self.green + [check("extra", 2)]]
        for runs, reason in (([run, run], "ambiguous_checks"),
                             ([dict(run, head_sha=NEW)], "head_mismatch"),
                             ([dict(run, id=True)], "invalid_response"),
                             ([dict(run, id="1")], "invalid_response"),
                             ([dict(run, path=" ")], "invalid_response"),
                             ([dict(run, path=None)], "invalid_response"),
                             ({}, "invalid_response")):
            with self.subTest(runs=runs):
                self.list_response = json.dumps(dict(workflow_runs=runs))
                self.assertEqual(self.run_batch()[0]["reason"], reason)
                self.assertEqual(self.writes, [])

    def test_list_timeout_and_mismatched_fallback_id_stop_before_writes(self):
        self.rollups = [self.green + [check("extra", 2)]]
        self.faults[LIST] = subprocess.TimeoutExpired("gh", 60)
        self.assertEqual(self.run_batch()[0]["reason"], "timeout")
        self.assertEqual(self.run_reads, [LIST])
        self.faults.clear()
        self.list_response = json.dumps(dict(workflow_runs=[]))
        fake = self.fake_gh

        def wrong_id(*args, **kwargs):
            if args == ("api", f"{RUNS}/1"):
                return json.dumps(dict(id=2, head_sha=OLD, path=CI))
            return fake(*args, **kwargs)

        with patch.object(self, "fake_gh", wrong_id):
            self.assertEqual(self.run_batch()[0]["reason"], "invalid_response")
        self.assertEqual(self.writes, [])

    def test_listed_success_cannot_override_failed_or_pending_rollup(self):
        self.list_response = json.dumps(dict(workflow_runs=[
            dict(id=i, path=path, head_sha=OLD, conclusion="success")
            for i, path in self.run_paths.items()]))
        for status, reason in (("COMPLETED", "check_failed"), ("IN_PROGRESS", "timeout")):
            with self.subTest(status=status):
                self.rollups = [self.green + [check("extra", 2, status, "FAILURE")]]
                record, = self.run_batch(APPROVAL, "--timeout", "1")
                self.assertEqual(record["reason"], reason)
                self.assertEqual(self.writes, [])

    def test_run_for_another_head_cannot_satisfy_checks(self):
        self.run_head = NEW
        self.assertEqual(self.run_batch()[0]["reason"], "head_mismatch")
        self.assertEqual(self.writes, [])

    def test_dry_run_plans_without_writing(self):
        self.state["isDraft"] = True
        for behind, flags in ((True, []), (False, ["--dry-run"])):
            self.behind = behind
            record, = self.run_batch(APPROVAL, *flags, apply=False)
            self.assertEqual(self.writes, [])
            self.assertEqual(record["status"], "dry_run")
            self.assertEqual(self.output, "MERGE_APPROVED_DONE merged= skipped= dry_run=168\n")
            self.assertEqual(record["actions"][-2:], ["ready", "merge_if_green"])
            self.assertEqual("update-branch" in record["actions"], behind)
            self.assertEqual(record["waiting_for"], [])
            self.assertIn([CI, "test"], record["required_checks"])

    def test_behind_default_dry_run_reports_failed_check(self):
        self.behind = True
        self.rollups = [[check("test", conclusion="FAILURE")]]
        record, = self.run_batch(apply=False)
        self.assertEqual(record["reason"], "check_failed")
        self.assertNotEqual(self.exit_code, 0)
        self.assertEqual(self.writes, [])

    def test_cross_repository_rejected_before_update(self):
        self.behind = self.state["isCrossRepository"] = True
        self.assertEqual(self.run_batch()[0]["reason"], "cross_repository")
        self.assertEqual(self.writes, [])

    def test_gh_error_alone_returns_nonzero(self):
        record, = self.run_batch("171:bbbbbbb:t2s2:2026-12-30T15:20:00+09:00")
        self.assertEqual(record["reason"], "gh_error")
        self.assertNotEqual(self.exit_code, 0)

    def test_approval_date_preserves_explicit_jst_timestamp(self):
        for approved_time in ("2026-12-29T23:59:59+09:00", "2026-12-30T10:49:00+09:00",
                              "2028-02-29T00:00:00+09:00"):
            with self.subTest(approved_time=approved_time):
                record, = self.run_batch(f"168:bbbbbbb:t501s2599:{approved_time}", apply=False)
                self.assertEqual(record["approved_time"], approved_time)

    def test_invalid_approval_dates_rejected_before_any_gh_call(self):
        for bad in ("08:23", "2026-12-30", "2026-12-30T10:49+09:00",
                    "2026-12-30T10:49:00", "2026-12-30T01:49:00Z",
                    "2026-12-30T10:49:00+00:00", "2026-12-30 10:49:00+09:00",
                    "2026-02-29T10:49:00+09:00", "2026-13-01T10:49:00+09:00",
                    "2026-12-30T24:00:00+09:00", "2026-12-30T10:60:00+09:00",
                    "2026-12-30T10:49:60+09:00", "2026-12-30T10:49:00+09:00\n",
                    "２０２６-12-30T10:49:00+09:00"):
            with self.subTest(bad=bad), redirect_stderr(io.StringIO()), \
                    patch.object(ma, "gh") as gh, self.assertRaises(SystemExit):
                ma.main(["--repo", REPO, "--apply", "--approved", f"168:bbbbbbb:t501s2599:{bad}"])
            gh.assert_not_called()

    def test_valid_card_ids(self):
        for card in ("t565s2969", "Chief-20261230-codex", "Decision-codex-20261229-1"):
            with self.subTest(card=card):
                record, = ma.approvals(f"168:bbbbbbb:{card}:2026-12-30T10:49:00+09:00")
                self.assertEqual(record["card_id"], card)

    def test_invalid_card_ids(self):
        for card in ("Chief", "-a-b", "a--b", "a b", "x;rm", "../x", "a:b",
                     "ｔ１ｓ１", "t565s2969\n", "Chief-20261230-codex\n"):
            with self.subTest(card=card), self.assertRaises(ma.argparse.ArgumentTypeError):
                ma.approvals(f"168:bbbbbbb:{card}:2026-12-30T10:49:00+09:00")

    def test_merge_records_matching_squash_parent(self):
        record, = self.run_batch()
        self.assertEqual(self.exit_code, 0)
        self.assertTrue(record["merged"])
        self.assertIs(record["parent_matches_main"], True)
        self.assertEqual(record["merge_commit_sha"], SQUASH)
        self.assertEqual(record["merge_parents"], [BASE])
        self.assertNotIn("message", record)

    def test_each_pr_compares_squash_parent_with_its_last_main(self):
        self.refs = [BASE, BASE, NEW, NEW]
        records = self.run_batch(APPROVAL + ",169:bbbbbbb:t2s3:2026-12-30T09:00:00+09:00")
        self.assertEqual([r["merge_parents"] for r in records], [[BASE], [NEW]])
        self.assertEqual([r["parent_matches_main"] for r in records], [True, True])

    def test_merge_records_mismatched_squash_parent_without_undo(self):
        self.state["isDraft"] = True
        self.merge_parents = ["e" * 40]
        record, = self.run_batch()
        self.assertTrue(record["merged"])
        self.assertEqual(record["status"], "merged")
        self.assertIs(record["parent_matches_main"], False)
        self.assertNotEqual(self.exit_code, 0)
        self.assertEqual(self.writes, ["ready", "merge"])
        self.assertIn("parent_mismatch=168", self.output)

    def test_unreadable_squash_commit_records_failed_verification(self):
        for merge_commit, faults in (
                (None, {}),
                (dict(oid=SQUASH), {f"repos/{REPO}/commits/{SQUASH}":
                                    subprocess.TimeoutExpired("gh", 60)})):
            with self.subTest(merge_commit=merge_commit):
                self.merge_commit = merge_commit
                self.faults = faults
                record, = self.run_batch()
                self.assertTrue(record["merged"])
                self.assertIs(record["parent_matches_main"], False)
                self.assertIn("parent_verification_error", record)
                self.assertNotEqual(self.exit_code, 0)

    def test_timeout_after_branch_update_request_is_unknown(self):
        timeout = subprocess.TimeoutExpired("gh", 60)
        cases = (
            ("request", {f"repos/{REPO}/pulls/168/update-branch": timeout}, ()),
            ("polling", {}, ("--timeout", "0")),
            ("view", {}, ()),
            ("parents", {f"repos/{REPO}/commits/{NEW}": timeout}, ()),
        )
        for name, faults, flags in cases:
            with self.subTest(name=name):
                self.setUp()
                self.behind = True
                self.faults = faults
                fake = self.fake_gh

                def delayed(*args, **kwargs):
                    if name == "view" and self.updating and args[:2] == ("pr", "view"):
                        raise timeout
                    return fake(*args, **kwargs)

                with patch.object(self, "fake_gh", delayed):
                    record, = self.run_batch(APPROVAL, *flags)
                self.assertEqual(record["status"], "skipped")
                self.assertEqual(record["branch_updated"], "unknown")
                self.assertNotIn("merge", self.writes)
                self.assertIn("新しい head で承認し直す", record["message"])
                if name == "parents":
                    self.assertIn(NEW, record["message"])

    def test_timeout_before_branch_update_does_not_claim_update(self):
        self.behind = True
        self.faults = {f"repos/{REPO}/compare/{BASE}...{OLD}?per_page=1":
                       subprocess.TimeoutExpired("gh", 60)}
        record, = self.run_batch()
        self.assertNotIn("branch_updated", record)
        self.assertNotIn("message", record)
        self.assertEqual(self.writes, [])

    def test_stop_after_branch_update_requests_reapproval_of_new_head(self):
        latest = "e" * 40
        cases = (
            ("diff_changed", {"diffs": [b"+before", b"+after"]}, NEW),
            ("head_mismatch", {"changes": {"headRefOid": latest}}, latest),
            ("timeout", {"rollups": [[]]}, NEW),
        )
        for reason, settings, expected in cases:
            with self.subTest(reason=reason):
                self.setUp()
                self.behind = True
                for key, value in settings.items():
                    setattr(self, key, value)
                record, = self.run_batch(APPROVAL, "--timeout", "1")
                self.assertEqual(record["reason"], reason)
                self.assertIs(record["branch_updated"], True)
                self.assertEqual(record["message"], f"新しい head で承認し直す: {expected}")
                self.assertEqual(self.writes, ["update-branch"])

    def test_stop_without_branch_update_has_no_reapproval_message(self):
        self.changes = {"headRefOid": NEW}
        record, = self.run_batch()
        self.assertEqual(record["reason"], "head_mismatch")
        self.assertNotIn("message", record)

    def test_wrong_repo_or_conflicting_modes_rejected(self):
        for flags in (["--repo", "owner/project"], ["--repo", REPO, "--apply", "--dry-run"],
                      ["--repo", REPO, "--app"], ["--repo", REPO, "--approved", APPROVAL]):
            with self.subTest(flags=flags), redirect_stderr(io.StringIO()), \
                    patch.object(ma, "gh") as gh, self.assertRaises(SystemExit):
                ma.main(["--approved", APPROVAL, *flags])
            gh.assert_not_called()

    def test_invalid_later_entry_or_duplicate_stops_before_any_gh_call(self):
        for bad in ("", "169:aaaaaaa:t2s2", "169::t2s2:2026-12-30T08:23:00+09:00", "169:aaaaaaa::2026-12-30T08:23:00+09:00",
                    "169:aaaaaaa:t2s2:2026-12-30T24:00:00+09:00", "169:aaaaaaa:t2s2:08:23:00",
                    "--help:aaaaaaa:t2s2:2026-12-30T08:23:00+09:00", "169:aaaaaaa:t2:2026-12-30T08:23:00+09:00",
                    "169:aaaaaaa:t2s1x:2026-12-30T08:23:00+09:00", "169:aaaaaaa:xt2s1:2026-12-30T08:23:00+09:00",
                    "168:aaaaaaa:t2s1:2026-12-30T08:23:00+09:00"):
            with self.subTest(bad=bad), redirect_stderr(io.StringIO()), \
                    patch.object(ma, "gh") as gh, self.assertRaises(SystemExit):
                ma.main(["--repo", REPO, "--apply", "--approved", APPROVAL + "," + bad])
            gh.assert_not_called()

    def fail_first_main(self):
        """Raise gh_error on the first main read, then behave normally."""
        calls = {"n": 0}
        original = self.fake_gh

        def wrapped(*args, **kwargs):
            if args[:2] == ("api", f"repos/{REPO}/git/ref/heads/main"):
                calls["n"] += 1
                if calls["n"] == 1:
                    raise subprocess.CalledProcessError(1, args)
            return original(*args, **kwargs)

        return wrapped, calls

    def test_gh_error_before_any_change_retries_once_and_merges(self):
        wrapped, calls = self.fail_first_main()
        with patch.object(self, "fake_gh", wrapped):
            record, = self.run_batch()
        self.assertEqual(record["status"], "merged")
        self.assertTrue(record["gh_error_retried"])
        self.assertEqual(self.writes, ["merge"])
        self.assertGreaterEqual(calls["n"], 2)
        self.assertEqual(self.exit_code, 0)

    def test_second_gh_error_before_any_change_stops(self):
        record, = self.run_batch("171:bbbbbbb:t2s2:2026-12-30T15:20:00+09:00")
        self.assertEqual(record["reason"], "gh_error")
        self.assertTrue(record["gh_error_retried"])
        self.assertEqual(self.writes, [])
        self.assertEqual(self.numbers, ["171", "171"])
        self.assertNotEqual(self.exit_code, 0)

    def test_gh_error_after_branch_update_is_not_retried(self):
        self.behind = True
        original = self.fake_gh

        def wrapped(*args, **kwargs):
            if args[:2] == ("api", f"repos/{REPO}/pulls/168/update-branch"):
                self.writes.append("update-branch")
                raise subprocess.CalledProcessError(1, args)
            return original(*args, **kwargs)

        with patch.object(self, "fake_gh", wrapped):
            record, = self.run_batch()
        self.assertEqual(record["reason"], "gh_error")
        self.assertNotIn("gh_error_retried", record)
        self.assertEqual(self.writes, ["update-branch"])

    def test_retry_stops_when_head_moved(self):
        # The moved head still matches the approved prefix, so only the retry snapshot stops it.
        moved_head = "b" * 39 + "e"
        diffs = {"n": 0}
        base = self.fake_gh

        def fail_diff(*args, **kwargs):
            if args[:2] == ("pr", "diff"):
                diffs["n"] += 1
                if diffs["n"] == 1:
                    self.state["headRefOid"] = moved_head
                    raise subprocess.CalledProcessError(1, args)
            return base(*args, **kwargs)

        with patch.object(self, "fake_gh", fail_diff):
            record, = self.run_batch()
        self.assertEqual(record["reason"], "head_mismatch")
        self.assertTrue(record["gh_error_retried"])
        self.assertEqual(record["initial_head"], moved_head)
        self.assertEqual(self.writes, [])

    def test_retry_stops_when_diff_changed(self):
        # Record the diff, then fail a later read before any write.
        checks = {"n": 0}
        base = self.fake_gh

        def fail_checks_once(*args, **kwargs):
            if args[:2] == ("api", "graphql"):
                checks["n"] += 1
                if checks["n"] == 1:
                    raise subprocess.CalledProcessError(1, args)
            if args[:2] == ("pr", "diff") and checks["n"] >= 1:
                return b"+changed\r\n"
            return base(*args, **kwargs)

        with patch.object(self, "fake_gh", fail_checks_once):
            record, = self.run_batch()
        self.assertEqual(record["reason"], "diff_changed")
        self.assertTrue(record["gh_error_retried"])
        self.assertEqual(self.writes, [])
