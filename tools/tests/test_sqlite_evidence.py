import json
import sys
import unittest
from importlib import import_module, util
from io import StringIO
from pathlib import Path
from shutil import copy
from tempfile import TemporaryDirectory
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
with patch.object(sys, "path", [str(ROOT), *sys.path]), patch.object(sys, "dont_write_bytecode", True):
    paths = import_module("sandbox.sqlite-correction.check_dependency_paths")
    recovery = import_module("sandbox.sqlite-correction.check_evidence_recovery")
    evidence = import_module("sandbox.sqlite-correction.check_evidence_snapshot")
    observer = import_module("sandbox.sqlite-correction.check_relation_swap")
    snapshot = import_module("sandbox.sqlite-correction.check_snapshot_version")
    run = import_module("sandbox.sqlite-correction.run")

FIXTURE = Path(run.__file__).with_name("fixture.jsonl")
TYPE_SWAPS = (("records", "C1", "synthetic", True, 1), ("relations", "E1", "schema_version", 1, True))


def row_by_id(bundle, group, identifier):
    return next(row for row in bundle[group] if row["id"] == identifier)


class SQLiteObserver(unittest.TestCase):
    def test_only_baseline_reads_the_swapped_fixture(self):
        original = FIXTURE.read_bytes()
        swapped, _ = observer.derive_swap(original)
        runner = Path(run.__file__)
        main = run.main

        def check_reads():
            self.assertEqual(FIXTURE.read_bytes(), original)
            self.assertEqual(run.Path(runner).read_bytes(), runner.read_bytes())
            return main()

        with patch.object(run, "main", check_reads):
            report = observer.observe(run, FIXTURE, swapped, "swapped")
        self.assertIs(run.Path, Path)
        self.assertEqual(report["sqlite_candidates"], observer.PREDICTED_SWAP)
        edge = row_by_id(report["evidence_bundle"], "relations", "E3")
        self.assertEqual(edge["source_ref"]["input_sha256"], observer.digest(swapped))

    def test_observer_restores_path_and_stdout_on_input_error(self):
        stdout = sys.stdout
        with self.assertRaisesRegex(run.InputError, "EMPTY_JSONL_LINE"):
            observer.observe(run, FIXTURE, b"\n", "invalid")
        self.assertIs(run.Path, Path)
        self.assertIs(sys.stdout, stdout)


class SQLiteRecovery(unittest.TestCase):
    def run_recovery(self):
        with patch.object(sys, "argv", [recovery.__file__]), patch.object(sys, "dont_write_bytecode", True), \
                patch.object(sys, "stdout", StringIO()) as output:
            self.assertEqual(recovery.main(), 0)
        self.assertEqual(json.loads(output.getvalue())["downstream"]["state"], "READY")

    def test_loads_each_local_helper_once_per_invocation(self):
        expected = [Path(module.__file__) for module in (evidence, snapshot, run, observer)]
        for _ in range(2):
            with patch.object(util, "spec_from_file_location", wraps=util.spec_from_file_location) as load:
                self.run_recovery()
            self.assertCountEqual([call.args[1] for call in load.call_args_list], expected)

    def test_symlinked_evidence_keeps_recovery_on_its_own_fixture(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for source in (FIXTURE, recovery.__file__, snapshot.__file__, run.__file__, observer.__file__):
                copy(source, root)
            (root / Path(evidence.__file__).name).symlink_to(evidence.__file__)
            with patch.object(recovery, "__file__", str(root / Path(recovery.__file__).name)):
                self.run_recovery()


class SQLiteEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        v1 = FIXTURE.read_bytes()
        v2, change = snapshot.derive_v2(v1)
        cls.reference = json.dumps({row["id"]: row for row in map(json.loads, v2.splitlines())})
        cls.observation = observer.observe(run, FIXTURE, v2, "V2")
        snapshot.attach_provenance(cls.observation, None, change)
        cls.normal = json.dumps(cls.observation["evidence_bundle"])
        cls.metadata = evidence.source_metadata(cls.observation["evidence_bundle"])
        _, nodes, edges, _, cls.path_reference, cls.path_metadata = paths.prepare_input(
            v1, snapshot, run, None, paths.digest(Path(paths.__file__).read_bytes()))
        cls.branch = json.dumps(paths.sqlite_query(nodes, edges))

    def inspect(self, bundle):
        return recovery.inspect_candidate(evidence, self.observation, bundle, self.reference, self.metadata)

    def assert_withheld(self, candidate, bundle, reason):
        self.assertFalse(candidate["eligible"])
        self.assertEqual(candidate["reason_codes"], [reason])
        result = recovery.delivery(candidate, bundle)
        self.assertEqual(result["state"], "WITHHELD")
        self.assertIsNone(result["verified_evidence"])

    def test_unchanged_output_is_eligible(self):
        bundle = json.loads(self.normal)
        candidate = self.inspect(bundle)
        self.assertEqual(candidate["record_check"]["matched"], 9)
        self.assertEqual(recovery.delivery(candidate, bundle)["state"], "READY")
        report = paths.assess(json.loads(self.branch), self.path_reference, self.path_metadata)
        self.assertTrue(report["matches_fixed_expectation"])

    def test_type_swaps_withhold_the_entire_bundle(self):
        for group, identifier, field, original, replacement in TYPE_SWAPS:
            with self.subTest(field=field):
                bundle = json.loads(self.normal)
                row_by_id(bundle, group, identifier)[field] = replacement
                candidate = self.inspect(bundle)
                self.assert_withheld(candidate, bundle, "records_match_fixed_V2")
                check = candidate["record_check"]
                self.assertEqual((check["checked"], check["matched"]), (9, 8))
                issue, = check["issues"]
                self.assertEqual((issue["id"], issue["fields"]), (identifier, [field]))
                for key, value in (("expected_values", original), ("actual_values", replacement)):
                    self.assertIs(type(issue[key][field]), type(value))
                    self.assertEqual(issue[key][field], value)

    def test_type_swaps_fail_all_paths_assessment(self):
        for group, identifier, field, _, replacement in TYPE_SWAPS:
            with self.subTest(field=field):
                bundle = json.loads(self.branch)
                row_by_id(bundle, group, identifier)[field] = replacement
                report = paths.assess(bundle, self.path_reference, self.path_metadata)
                self.assertFalse(report["matches_fixed_expectation"])
                self.assertEqual(report["record_issues"], [{"id": identifier, "fields": [field]}])

    def test_type_swap_in_file_result_alone_breaks_route_agreement(self):
        v1 = FIXTURE.read_bytes()
        file_result = run.file_query(*run.load_fixture(v1))
        row_by_id(file_result, "records", "C1")["synthetic"] = 1
        with patch.object(run, "file_query", return_value=file_result):
            report = observer.observe(run, FIXTURE, v1, "V1")
        self.assertFalse(report["complete_evidence_bundle_equal"])
        self.assertEqual(report["original_run_py_exit_code"], 1)

    def test_metadata_type_swaps_are_checked_separately(self):
        bundle = json.loads(self.normal)
        row_by_id(bundle, "records", "S1")["source_ref"]["line"] = True
        candidate = self.inspect(bundle)
        self.assertEqual(candidate["record_check"]["matched"], 9)
        self.assert_withheld(candidate, bundle, "source_metadata_preserved")

        branch = json.loads(self.branch)
        row_by_id(branch, "records", "S1")["source_ref"]["input_line"] = True
        report = paths.assess(branch, self.path_reference, self.path_metadata)
        self.assertTrue(report["checks"]["all_original_fields_match"])
        self.assertFalse(report["checks"]["source_metadata_matches"])
        self.assertFalse(report["matches_fixed_expectation"])
