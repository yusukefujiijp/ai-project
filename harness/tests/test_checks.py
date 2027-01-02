import shutil
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from ark_harness.checks import reference_checks, validate_result
from ark_harness.contracts import Evidence, LineRange, Profile, ReadMark, Request, RequiredSource, Result, TreeEntry
from ark_harness.review import finish, ingest, load_run, mark_read, verified_sources
from ark_harness.sources import merged_ranges, read_model
from test_review import ReviewFixture
from test_sources import FIXTURE, snapshot, source


class CheckTests(ReviewFixture, unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Build the populated run once, keeping its cleanup with the class.
        template = ReviewFixture()
        template.addCleanup = cls.addClassCleanup
        template.setUp()
        template.populate()
        cls.template = template.run_root
        cls.addClassCleanup(delattr, cls, "template")

    def setUp(self):
        if not hasattr(self, "template"):  # TestCase.run() without a suite
            super().setUp()
            self.populate()
            return
        # finish() writes to the run, and validation tests can edit the models.
        self.root = Path(self.enterContext(TemporaryDirectory()))
        self.run_root = self.root / "run"
        shutil.copytree(self.template, self.run_root)
        self.run = load_run(self.run_root)
        self.request = read_model(self.run_root, "request.json", Request)

    def test_validation_reuses_each_reviewers_ranges_only_within_one_call(self):
        sources = verified_sources(self.run_root, self.run)
        profile = read_model(self.run_root, "profile.json", Profile)
        self.request.required_sources = [RequiredSource(path="README.md")]
        record = next(s for s in sources.sources if s.path == "README.md")
        first = LineRange(start=1, end=2)
        last = LineRange(start=2, end=3)
        whole = LineRange(start=1, end=3)
        record.read_marks = [
            ReadMark(source_id=record.source_id, reviewer="A", ranges=[first], note="first two"),
            ReadMark(source_id=record.source_id, reviewer="B", ranges=[last], note="last two"),
        ]
        result = self.result()
        evidence = [Evidence(source_id=record.source_id, lines=lines, supports="fixture")
                    for lines in (first, whole, last)]
        evidence.append(Evidence(source_id=f"{self.run.snapshot_commit}:missing.md", lines=first,
                                 supports="missing source"))
        result.findings[0].evidence = evidence

        with patch("ark_harness.sources.merged_ranges", wraps=merged_ranges) as merge:
            validation = validate_result(self.run_root, self.request, profile, self.run, sources, result)
            self.assertEqual(merge.call_count, 4)  # A, B, and one reviewer for each profile source
        self.assertFalse(validation.passed)
        self.assertEqual([c.status for c in validation.checks if c.code == "required-read"],
                         ["fail", "pass", "pass"])
        self.assertEqual([c.status for c in validation.checks if c.code == "citation"],
                         ["pass", "fail", "pass", "fail"])

        evidence.pop()
        record.read_marks.append(ReadMark(source_id=record.source_id, reviewer="A", ranges=[last],
                                          note="finished reading"))
        self.assertTrue(validate_result(self.run_root, self.request, profile, self.run, sources, result).passed)

    def test_citation_outside_declared_reading_fails(self):
        result = self.result()
        result.findings[0].evidence[0].lines = LineRange(start=2, end=4)
        self.assertFalse(finish(self.run_root, result).passed)

    def test_wrong_run_identity_blocks_completion(self):
        result = self.result()
        result.run_id = "some-other-run"
        self.assertFalse(finish(self.run_root, result).passed)

    def test_main_drift_is_explicit_not_silent_repin(self):
        result = self.result()
        result.end_ref_commit = "b" * 40
        result.ref_change_assessment = "report remains about the starting snapshot; newer changes not reviewed"
        validation = finish(self.run_root, result)
        self.assertTrue(validation.passed)
        self.assertTrue(any(c.code == "main-drift" and c.status == "warning" for c in validation.checks))


class InitialRunCheckTests(ReviewFixture, unittest.TestCase):
    def test_partial_result_can_preserve_missing_required_source(self):
        sid = ingest(self.run_root, source())
        mark_read(self.run_root, ReadMark(source_id=sid, ranges=[LineRange(start=1, end=1)],
                                        reviewer="test", note="one line available for this result"))
        validation = finish(self.run_root, self.result(outcome="partial"))
        self.assertTrue(validation.passed)
        self.assertEqual(load_run(self.run_root).state, "partial")
        self.assertTrue(any(c.code == "required-read" and c.status == "warning" for c in validation.checks))

    def test_unknown_result_fields_do_not_silently_disappear(self):
        with self.assertRaises(ValueError):
            Result.from_dict(self.result().to_dict() | {"new_schema_meaning": True})


class ReferenceCheckTests(unittest.TestCase):
    def test_fixed_history_not_resolved_against_main(self):
        checks = reference_checks("https://github.com/example/repository/blob/" + "a" * 40 + "/README.md",
                                  FIXTURE["commit"] + ":README.md", {FIXTURE["commit"]: snapshot()})
        self.assertEqual(checks[0].status, "not-checked")

    def test_relative_trailing_slash_requires_tree(self):
        snap = snapshot()
        snap.entries.append(TreeEntry(path="repository-reviews", type="tree", mode="040000", sha="a" * 40))
        origin = snap.commit + ":README.md"
        for href, expected in [
            ("README.md", "pass"),
            ("README.md/", "fail"),
            ("README.md%2F?raw=1", "fail"),
            ("repository-reviews", "pass"),
            ("repository-reviews/", "pass"),
            ("repository-reviews/README.md/", "fail"),
        ]:
            with self.subTest(href=href):
                checks = reference_checks(href, origin, {snap.commit: snap})
                self.assertEqual(checks[0].status, expected)

    def test_pinned_blob_url_requires_blob_in_historical_snapshot(self):
        current = snapshot()
        history = snapshot(commit="a" * 40, files={"old.md": "old file"})
        history.entries.append(TreeEntry(path="README.md", type="tree", mode="040000", sha="b" * 40))
        snapshots = {current.commit: current, history.commit: history}
        origin = current.commit + ":README.md"
        base = f"https://github.com/{history.repository}"
        blob = f"{base}/blob/{history.commit}"
        for href, expected in [
            (f"{blob}/old.md", "pass"),
            (f"{blob}/old.md/", "fail"),
            (f"{blob}/README.md", "fail"),
            (f"{blob}/README.md/", "fail"),
            (f"{base}/tree/{history.commit}/README.md", "not-checked"),
            (f"{base}/blob/main/README.md", "not-checked"),
        ]:
            with self.subTest(href=href):
                checks = reference_checks(href, origin, snapshots)
                self.assertEqual(checks[0].status, expected)

    def test_relative_paths_fragments_and_missing_targets(self):
        snapshots = {FIXTURE["commit"]: snapshot()}
        origin = FIXTURE["commit"] + ":repository-reviews/README.md"
        checks = reference_checks("../README.md#meaning", origin, snapshots)
        self.assertEqual([c.status for c in checks], ["pass", "not-checked"])
        self.assertEqual(reference_checks("missing.md", origin, snapshots)[0].status, "fail")
        self.assertEqual(reference_checks("../../escape", origin, snapshots)[0].status, "fail")


if __name__ == "__main__":
    unittest.main()
