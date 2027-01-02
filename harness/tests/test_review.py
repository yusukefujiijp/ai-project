import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch
from pathlib import Path

from ark_harness import review
from ark_harness.__main__ import main as cli_main
from ark_harness.contracts import Evidence, Finding, LineRange, Output, ReadMark, Request, Result, Run, SourceInput
from ark_harness.review import add_tree, bundle, finish, ingest, load_run, mark_read, pause, resume, start, verified_sources
from ark_harness.sources import json_bytes, read_coverage, read_model, sha256
from test_sources import FIXTURE, snapshot, source


class ReviewFixture:
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.run_root = self.root / "run"
        self.profile = self.root / "profile.toml"
        self.profile.write_text('''schema_version = 1
profile_id = "repository-review"
repository = "example/repository"
default_ref = "main"
review_entry = "repository-reviews/README.md"
review_method = "repository-reviews/review-prompt.md"
adapter = "chatgpt-work"
repository_writes = false
execute_target_code = false
''')
        self.request = Request(schema_version=1, repository=FIXTURE["repository"], purpose="synthetic lifecycle",
                               scope="focused", paths=["README.md"], output_intent="HTML and minimal evidence")
        self.run = start(self.run_root, self.profile, self.request, snapshot(), "f" * 40)

    def cli(self, *args, input_bytes=None):
        # State transitions need the real parser, lock and filesystem, but no new interpreter.
        stdout, stderr = io.StringIO(), io.StringIO()
        stdin = io.StringIO((input_bytes or b"").decode("utf-8"))
        with patch("sys.stdin", stdin), redirect_stdout(stdout), redirect_stderr(stderr):
            code = cli_main(args)
        return subprocess.CompletedProcess(args, code, stdout.getvalue(), stderr.getvalue())

    def cli_process(self, *args, input_bytes=None):
        env = os.environ.copy()
        env["PYTHONPATH"] = str(Path(__file__).resolve().parents[1] / "src")
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        return subprocess.run([sys.executable, "-B", "-m", "ark_harness", *args],
                              input=input_bytes, env=env, capture_output=True, timeout=15)

    def business_files(self):
        # Lock acquisition can create .writer-lock; it is not a source or lifecycle record.
        return {str(p.relative_to(self.run_root)): p.read_bytes()
                for p in self.run_root.rglob("*") if p.is_file() and p.name != ".writer-lock"}

    def populate(self, read=True):
        for path in FIXTURE["files"]:
            sid = ingest(self.run_root, source(path))
            if read:
                mark_read(self.run_root, ReadMark(source_id=sid,
                    ranges=[LineRange(start=1, end=len(FIXTURE["files"][path].splitlines()))],
                    reviewer="unit-test actor", note="synthetic fixture reading declaration"))

    def result(self, outcome="complete"):
        path = self.run_root / "deliverables/review.html"
        path.write_text("<!doctype html><html lang='ja'><title>Fixture</title><p>架空の検査結果</p></html>")
        return Result(schema_version=1, run_id=self.run.run_id, snapshot_commit=self.run.snapshot_commit,
            end_ref_commit=self.run.snapshot_commit, ref_change_assessment="synthetic ref unchanged",
            outcome=outcome, summary="fixture result; not an actual review", findings=[Finding(id="F1",
            statement="fixture first line", certainty="confirmed", temporal="snapshot",
            evidence=[Evidence(source_id=f"{self.run.snapshot_commit}:README.md", lines=LineRange(start=1,end=1), supports="fixture")])],
            limitations=["no real AI semantic evaluation"], remaining=[] if outcome == "complete" else ["read remaining required sources"],
            outputs=[Output(path="deliverables/review.html", media_type="text/html", sha256=sha256(path.read_bytes()), role="primary")],
            semantic_review="synthetic fixture only")


class ReviewTests(ReviewFixture, unittest.TestCase):
    def test_cli_large_source_file_and_stdin_preserve_exact_bytes(self):
        line = '日本語 "quote" \\backslash $(literal-only) \x60literal-only\x60\r\n'
        body = line * (1024 * 1024 // len(line.encode("utf-8")) + 1) + "末尾改行なし"
        snap = snapshot(files=FIXTURE["files"] | {"transport.md": body})
        entry = next(e for e in snap.entries if e.path == "transport.md")
        incoming = SourceInput(schema_version=1, repository=snap.repository, commit=snap.commit,
            path=entry.path, blob_sha=entry.sha, content=body, role="subject", purpose="synthetic transport")
        payload = json_bytes(incoming)
        self.assertGreater(len(payload), 1024 * 1024)
        input_path = self.root / "source-input.json"
        input_path.write_bytes(payload)
        for mode in ("file", "stdin"):
            with self.subTest(mode=mode):
                root = self.root / ("transport-" + mode)
                start(root, self.profile, self.request, snap, "f" * 40)
                result = self.cli_process("ingest", "--run", str(root), "--input",
                                          str(input_path) if mode == "file" else "-",
                                          input_bytes=payload if mode == "stdin" else None)
                self.assertEqual(result.returncode, 0, result.stderr)
                records = verified_sources(root, load_run(root)).sources
                self.assertEqual(len(records), 1)
                record = records[0]
                self.assertEqual(json.loads(result.stdout)["source_id"], record.source_id)
                self.assertEqual((root / "objects" / record.blob_sha).read_bytes(), body.encode("utf-8"))
                self.assertEqual(record.byte_count, len(body.encode("utf-8")))
                self.assertEqual(record.sha256, sha256(body.encode("utf-8")))
                self.assertEqual(read_coverage(record), "not-declared")

    def test_cli_start_uses_separate_files_and_rejects_double_stdin(self):
        request_path, tree_path = self.root / "request-input.json", self.root / "tree-input.json"
        request_path.write_bytes(json_bytes(self.request))
        tree_path.write_bytes(json_bytes(snapshot()))
        root = self.root / "cli-start"
        result = self.cli_process("start", "--run", str(root), "--profile", str(self.profile),
            "--request", str(request_path), "--tree", str(tree_path), "--tool-commit", "f" * 40)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(load_run(root).snapshot_commit, FIXTURE["commit"])
        invalid_root = self.root / "double-stdin"
        rejected = self.cli_process("start", "--run", str(invalid_root), "--profile", str(self.profile),
            "--request", "-", "--tree", "-", "--tool-commit", "f" * 40,
            input_bytes=json_bytes(self.request))
        self.assertEqual(rejected.returncode, 2, rejected.stderr)
        self.assertIn("JSONDecodeError", json.loads(rejected.stderr)["error"])
        self.assertFalse(invalid_root.exists())

    def test_cli_malformed_source_json_does_not_ingest(self):
        self.populate()
        before = self.business_files()
        result = self.cli("ingest", "--run", str(self.run_root), "--input", "-",
                          input_bytes=b'{"schema_version":')
        self.assertEqual(result.returncode, 2)
        self.assertEqual(self.business_files(), before)

    def test_ingest_batch_loads_snapshots_once_and_matches_individual_ingests(self):
        other = self.root / "individual"
        start(other, self.profile, self.request, snapshot(), "f" * 40)
        inputs = [source(path) for path in FIXTURE["files"]]
        expected = [ingest(other, item) for item in inputs]
        with patch.object(review, "snapshots", wraps=review.snapshots) as load:
            self.assertEqual(review.ingest_many(self.run_root, inputs), expected)
            load.assert_called_once()
        self.assertEqual((self.run_root / "sources.json").read_bytes(), (other / "sources.json").read_bytes())
        verified_sources(self.run_root, load_run(self.run_root))

    def test_batch_scans_only_the_needed_tree_prefix_once_per_command(self):
        visited = []

        class TracedEntries(list):
            def __iter__(self):
                for entry in super().__iter__():
                    visited.append(entry.path)
                    yield entry

        paths = list(FIXTURE["files"])
        ingest(self.run_root, source(paths[1]))
        trees = review.snapshots(self.run_root, self.run)
        tree = trees[self.run.snapshot_commit]
        tree.entries = TracedEntries(tree.entries)
        with patch.object(review, "snapshots", return_value=trees):
            review.ingest_many(self.run_root, [source(paths[i]) for i in (0, 2, 1)])
            self.assertEqual(visited, paths[:3])
            visited.clear()
            verified_sources(self.run_root, self.run)
            self.assertEqual(visited, paths[:3])

    def test_batch_keeps_same_path_separate_across_commits(self):
        historical = "a" * 40
        old = source(commit=historical, content="older version\n")
        tree = snapshot(commit=historical, files={old.path: old.content})
        old.blob_sha = tree.entries[0].sha
        add_tree(self.run_root, tree)
        review.ingest_many(self.run_root, [source(), old])
        records = verified_sources(self.run_root, load_run(self.run_root)).sources
        self.assertEqual([r.blob_sha for r in records], [source().blob_sha, old.blob_sha])
        before = self.business_files()
        for bad, error in ((source(commit=historical), "Git blob mismatch"),
                           (source("AGENTS.md", commit=historical), "path is absent")):
            with self.subTest(error=error), self.assertRaisesRegex(ValueError, error):
                review.ingest_many(self.run_root, [source("AGENTS.md"), bad])
            self.assertEqual(self.business_files(), before)

    def test_ingest_batch_preserves_order_marks_and_idempotence(self):
        existing = ingest(self.run_root, source())
        mark_read(self.run_root, ReadMark(source_id=existing, ranges=[LineRange(start=1, end=1)],
                                         reviewer="test", note="first line"))
        new = self.root / "new.json"
        new.write_bytes(json_bytes(source("AGENTS.md")))
        args = ("ingest", "--run", str(self.run_root), "--input", str(new),
                "--input", "-", "--input", str(new))
        result = self.cli(*args, input_bytes=json_bytes(source()))
        self.assertEqual(result.returncode, 0, result.stderr)
        added = f"{self.run.snapshot_commit}:AGENTS.md"
        self.assertEqual(json.loads(result.stdout), {"source_ids": [added, existing, added]})
        records = verified_sources(self.run_root, load_run(self.run_root)).sources
        self.assertEqual([s.source_id for s in records], [existing, added])
        self.assertEqual([read_coverage(s) for s in records], ["partial-declared", "not-declared"])
        events = [json.loads(line) for line in (self.run_root / "events.jsonl").read_text().splitlines()]
        self.assertEqual([e["detail"] for e in events if e["kind"] == "ingest"], [existing, added])
        before = self.business_files()
        self.assertEqual(self.cli(*args, input_bytes=json_bytes(source())).returncode, 0)
        self.assertEqual(self.business_files(), before)

    def test_ingest_batch_validates_every_input_before_writing(self):
        first = self.root / "first.json"
        first.write_bytes(json_bytes(source()))
        before = self.business_files()
        for payload in (b"{", json_bytes(source(content="corrupt duplicate")),
                        json_bytes(source("AGENTS.md", commit="3" * 40))):
            with self.subTest(payload=payload):
                result = self.cli("ingest", "--run", str(self.run_root), "--input", str(first),
                                  "--input", "-", input_bytes=payload)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertEqual(self.business_files(), before)
        result = self.cli("ingest", "--run", str(self.run_root), "--input", "-", "--input", "-",
                          input_bytes=json_bytes(source()))
        self.assertEqual(result.returncode, 2)
        self.assertIn("stdin", json.loads(result.stderr)["detail"])
        self.assertEqual(self.business_files(), before)

    def assert_closed_run(self, outcome):
        self.populate()
        result = self.result(outcome=outcome)
        self.assertTrue(finish(self.run_root, result).passed)
        before = self.business_files()
        commands = [
            (("resume", "--authority", "synthetic authorization"), None),
            (("pause", "--reason", "cannot pause a closed run"), None),
            (("ingest", "--input", "-"), json_bytes(source())),
            (("finish", "--input", "-"), json_bytes(result)),
        ]
        for (command, *args), payload in commands:
            with self.subTest(outcome=outcome, command=command):
                rejected = self.cli(command, "--run", str(self.run_root), *args, input_bytes=payload)
                self.assertEqual(rejected.returncode, 2, rejected.stderr)
                detail = json.loads(rejected.stderr)["detail"]
                self.assertIn("only a paused run" if command == "resume" else "mutation requires", detail)
                self.assertEqual(self.business_files(), before)
                self.assertEqual(load_run(self.run_root).state, outcome)

    def test_cli_complete_run_cannot_reopen(self):
        self.assert_closed_run("complete")

    def test_cli_partial_run_cannot_reopen_but_can_bundle(self):
        self.assert_closed_run("partial")
        destination = self.root / "partial.zip"
        result = self.cli("bundle", "--run", str(self.run_root), "--out", str(destination))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(json.loads(result.stdout)["readback_verified"])
        with zipfile.ZipFile(destination) as archive:
            self.assertEqual(json.loads(archive.read("run.json"))["state"], "partial")
            self.assertFalse(any(name.startswith("objects/") for name in archive.namelist()))

    def test_cli_nonterminal_run_cannot_bundle_or_resume_active(self):
        self.populate()
        before = self.business_files()
        rejected = self.cli("resume", "--run", str(self.run_root), "--authority", "synthetic authorization")
        self.assertEqual(rejected.returncode, 2)
        self.assertIn("only a paused run", json.loads(rejected.stderr)["detail"])
        self.assertEqual(self.business_files(), before)
        for state in ("active", "paused"):
            with self.subTest(state=state):
                if state == "paused":
                    pause(self.run_root, "synthetic checkpoint")
                before = self.business_files()
                destination = self.root / (state + ".zip")
                rejected = self.cli("bundle", "--run", str(self.run_root), "--out", str(destination))
                self.assertEqual(rejected.returncode, 2)
                self.assertIn("complete/partial", json.loads(rejected.stderr)["detail"])
                self.assertFalse(destination.exists())
                self.assertEqual(self.business_files(), before)

    def test_cli_missing_cache_blocks_status_and_resume_without_changing_paused_state(self):
        self.populate()
        pause(self.run_root, "synthetic checkpoint")
        record = verified_sources(self.run_root, load_run(self.run_root)).sources[0]
        missing = self.run_root / "objects" / record.blob_sha
        missing.unlink()
        before = self.business_files()
        for args in (("status",), ("resume", "--authority", "synthetic authorization")):
            with self.subTest(command=args[0]):
                rejected = self.cli(args[0], "--run", str(self.run_root), *args[1:])
                self.assertEqual(rejected.returncode, 2)
                self.assertEqual(json.loads(rejected.stderr)["error"], "FileNotFoundError")
                self.assertEqual(self.business_files(), before)
                self.assertEqual(load_run(self.run_root).state, "paused")
                self.assertFalse(missing.exists())

    def test_cli_missing_cache_is_not_repaired_by_ingest_or_bypassed_by_partial(self):
        self.populate()
        partial = self.result(outcome="partial")
        record = verified_sources(self.run_root, load_run(self.run_root)).sources[0]
        missing = self.run_root / "objects" / record.blob_sha
        missing.unlink()
        before = self.business_files()
        commands = [
            (("status",), None),
            (("show", "--source-id", record.source_id), None),
            (("check-link", "--source-id", record.source_id, "--href", "README.md"), None),
            (("check-links", "--source-id", record.source_id, "--href", "README.md", "--href", "AGENTS.md"), None),
            (("ingest", "--input", "-"), json_bytes(source(record.path))),
            (("finish", "--input", "-"), json_bytes(partial)),
        ]
        for (command, *args), payload in commands:
            with self.subTest(command=command):
                rejected = self.cli(command, "--run", str(self.run_root), *args, input_bytes=payload)
                self.assertEqual(rejected.returncode, 2)
                self.assertEqual(json.loads(rejected.stderr)["error"], "FileNotFoundError")
                self.assertEqual(self.business_files(), before)
                self.assertEqual(load_run(self.run_root).state, "active")
                self.assertFalse(missing.exists())

    def test_cli_finish_codes_and_written_results_stay_distinct(self):
        self.populate(read=False)
        proposed = self.result()
        rejected = self.cli_process("finish", "--run", str(self.run_root), "--input", "-",
                                    input_bytes=json_bytes(proposed))
        self.assertEqual(rejected.returncode, 1, rejected.stderr)
        self.assertEqual(load_run(self.run_root).state, "active")
        self.assertEqual(json.loads((self.run_root / "result.json").read_bytes()), proposed.to_dict())
        validation = json.loads((self.run_root / "validation.json").read_bytes())
        self.assertEqual(json.loads(rejected.stdout), validation)
        self.assertTrue(any(check["code"] == "required-read" and check["status"] == "fail"
                            for check in validation["checks"]))
        before = self.business_files()
        malformed = self.cli("finish", "--run", str(self.run_root), "--input", "-", input_bytes=b"{")
        self.assertEqual(malformed.returncode, 2)
        self.assertEqual(self.business_files(), before)
        self.populate()
        partial = self.result(outcome="partial")
        accepted = self.cli("finish", "--run", str(self.run_root), "--input", "-",
                            input_bytes=json_bytes(partial))
        self.assertEqual(accepted.returncode, 0, accepted.stderr)
        self.assertEqual(load_run(self.run_root).state, "partial")
        self.assertEqual(json.loads((self.run_root / "result.json").read_bytes()), partial.to_dict())
        self.assertEqual(json.loads(accepted.stdout), json.loads((self.run_root / "validation.json").read_bytes()))
        self.assertFalse(any(check["status"] == "fail" for check in json.loads(accepted.stdout)["checks"]))

    def test_ingest_is_idempotent_preserves_read_marks(self):
        self.populate()
        ingest(self.run_root, source())
        records = verified_sources(self.run_root, load_run(self.run_root)).sources
        self.assertEqual(len(records), len(FIXTURE["files"]))
        self.assertTrue(all(read_coverage(s) == "full-declared" for s in records))

    def test_lost_finish_response_does_not_mean_the_operation_was_undone(self):
        self.populate()
        proposed = self.result(outcome="partial")
        input_path = self.root / "result-input.json"
        input_path.write_bytes(json_bytes(proposed))
        errors = io.StringIO()
        # Inject failure at the response boundary, after the real finish has written its records.
        with patch("ark_harness.__main__.emit", side_effect=BrokenPipeError("synthetic response loss")), \
             patch("sys.stderr", errors):
            code = cli_main(["finish", "--run", str(self.run_root), "--input", str(input_path)])
        self.assertEqual(code, 2)
        self.assertEqual(json.loads(errors.getvalue())["error"], "BrokenPipeError")
        status = self.cli_process("status", "--run", str(self.run_root))
        self.assertEqual(status.returncode, 0, status.stderr)
        self.assertEqual(json.loads(status.stdout)["run"]["state"], "partial")
        self.assertEqual(json.loads((self.run_root / "result.json").read_bytes()), proposed.to_dict())
        validation = json.loads((self.run_root / "validation.json").read_bytes())
        self.assertFalse(any(check["status"] == "fail" for check in validation["checks"]))
        # Inspect and bundle the accepted result; do not repeat finish on a closed run.
        receipt = bundle(self.run_root, self.root / "after-response-loss.zip")
        self.assertTrue(receipt["readback_verified"])

    def test_pause_blocks_mutation_and_resume_checks_authority(self):
        self.populate()
        pause(self.run_root, "process checkpoint")
        with self.assertRaises(ValueError):
            ingest(self.run_root, source())
        with self.assertRaises(ValueError):
            resume(self.run_root, "")
        resume(self.run_root, "original request remains authorized")
        self.assertEqual(load_run(self.run_root).state, "active")

    def test_resume_detects_corrupt_object(self):
        self.populate()
        pause(self.run_root, "checkpoint")
        record = verified_sources(self.run_root, load_run(self.run_root)).sources[0]
        (self.run_root / "objects" / record.blob_sha).write_bytes(b"changed")
        with self.assertRaises(ValueError):
            resume(self.run_root, "still authorized")
        self.assertEqual(load_run(self.run_root).state, "paused")

    def test_immutable_request_detected(self):
        (self.run_root / "request.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "immutable"):
            load_run(self.run_root)

    def test_run_requires_each_initial_immutable_file(self):
        for name in ("request.json", "profile.json", "tree.json"):
            with self.subTest(missing=name):
                data = self.run.to_dict()
                del data["immutable_files"][name]
                with self.assertRaisesRegex(ValueError, "immutable_files"):
                    Run.from_dict(data)

    def test_load_run_rejects_empty_or_tree_only_immutable_files(self):
        for files in ({}, {"tree.json": self.run.immutable_files["tree.json"]}):
            with self.subTest(files=files):
                data = self.run.to_dict()
                data["immutable_files"] = files
                (self.run_root / "run.json").write_bytes(json_bytes(data))
                with self.assertRaisesRegex(ValueError, "immutable_files"):
                    load_run(self.run_root)

    def test_run_rejects_unexpected_immutable_files(self):
        for path in ("sources.json", "trees/short.json", f"trees/{'A' * 40}.json",
                     f"trees/{'a' * 40}.json.bak", f"trees/nested/{'a' * 40}.json"):
            with self.subTest(path=path):
                data = self.run.to_dict()
                data["immutable_files"][path] = "0" * 64
                with self.assertRaisesRegex(ValueError, "immutable_files"):
                    Run.from_dict(data)

    def test_add_tree_preserves_initial_immutable_files(self):
        history = snapshot(commit="a" * 40)
        add_tree(self.run_root, history)
        expected = self.run.immutable_files | {f"trees/{history.commit}.json": sha256(json_bytes(history))}
        self.assertEqual(load_run(self.run_root).immutable_files, expected)

    def test_bundle_streams_large_output_and_returns_zip_digest(self):
        self.populate()
        result = self.result()
        path = self.run_root / result.outputs[0].path
        data = bytes(range(256)) * 4096 + b"tail"
        path.write_bytes(data)
        result.outputs[0].sha256 = sha256(data)
        destination = self.root / "large.zip"
        read_bytes = Path.read_bytes

        def guard(file):
            if file in (path, destination):
                self.fail(f"whole file read: {file}")
            return read_bytes(file)

        with patch.object(Path, "read_bytes", guard), patch.object(zipfile.ZipFile, "read",
                                                                  side_effect=AssertionError("whole member read")):
            self.assertTrue(finish(self.run_root, result).passed)
            receipt = bundle(self.run_root, destination)
        self.assertEqual(receipt["sha256"], sha256(destination.read_bytes()))
        with zipfile.ZipFile(destination) as archive:
            self.assertEqual(archive.read(result.outputs[0].path), data)

    def test_bundle_readback_detects_different_lengths_and_corrupt_crc(self):
        from ark_harness.review import BUNDLE_CHUNK, _verify_bundle

        destination = self.root / "check.zip"
        name = "deliverables/result"
        data = b"x" * BUNDLE_CHUNK
        with zipfile.ZipFile(destination, "w") as archive:
            archive.writestr(name, data)
        path = self.run_root / name
        altered = b"y" + data[1:]
        for changed in (data[:-1], data + b"x", altered):
            path.write_bytes(changed)
            with self.assertRaisesRegex(ValueError, "member differs"):
                _verify_bundle(destination, self.run_root, [name])
        # The extracted bytes would now match the original, but the ZIP checksum is stale.
        destination.write_bytes(destination.read_bytes().replace(data, altered, 1))
        with self.assertRaisesRegex(ValueError, "readback failed"):
            _verify_bundle(destination, self.run_root, [name])

    def finish_partial_with_warnings(self):
        result = self.result(outcome="partial")
        result.findings = []  # No citations or required sources available.
        validation = finish(self.run_root, result)
        self.assertTrue(validation.passed)
        self.assertEqual(sum(c.code == "required-read" and c.status == "warning"
                             for c in validation.checks), 2)
        return validation.to_dict()

    def test_bundle_preserves_partial_warnings_across_check_times(self):
        saved = self.finish_partial_with_warnings()
        with patch("ark_harness.checks.now", return_value="2099-01-01T00:00:00Z"):
            receipt = bundle(self.run_root, self.root / "partial.zip")
        self.assertTrue(receipt["readback_verified"])
        with zipfile.ZipFile(receipt["path"]) as archive:
            self.assertEqual(json.loads(archive.read("validation.json")), saved)

    def test_bundle_rejects_changed_checks_before_creating_zip(self):
        saved = self.finish_partial_with_warnings()
        checks = saved["checks"]
        warning = next(c for c in checks if c["status"] == "warning")
        cases = {
            "empty": [],
            "missing warning": [c for c in checks if c != warning],
            "duplicate": checks + [warning],
        }
        for field, value in (("code", "other"), ("status", "pass"), ("detail", "edited")):
            cases[field] = [c | {field: value} if c == warning else c for c in checks]
        for change, altered in cases.items():
            with self.subTest(change=change):
                (self.run_root / "validation.json").write_bytes(json_bytes(saved | {"checks": altered}))
                destination = self.root / f"{change}.zip"
                with self.assertRaisesRegex(ValueError, "checks"):
                    bundle(self.run_root, destination)
                self.assertFalse(destination.exists())

    def test_complete_html_and_readback_bundle(self):
        self.populate()
        self.assertTrue(finish(self.run_root, self.result()).passed)
        receipt = bundle(self.run_root, self.root / "review.zip")
        self.assertTrue(receipt["readback_verified"])
        with zipfile.ZipFile(receipt["path"]) as archive:
            self.assertIn("deliverables/review.html", archive.namelist())
            self.assertFalse(any(p.startswith("objects/") for p in archive.namelist()))
        with self.assertRaises(FileExistsError):
            bundle(self.run_root, self.root / "review.zip")

    def test_changed_output_refuses_archive(self):
        self.populate()
        finish(self.run_root, self.result())
        (self.run_root / "deliverables/review.html").write_text("changed after validation")
        with self.assertRaisesRegex(ValueError, "changed"):
            bundle(self.run_root, self.root / "changed.zip")

    def test_ingest_and_check_link_parse_each_tree_once_per_command(self):
        historical = "a" * 40
        add_tree(self.run_root, snapshot(commit=historical))

        def assert_trees_read_once(read):
            files = [call.args[1] for call in read.call_args_list]
            self.assertEqual(files.count("tree.json"), 1)
            self.assertEqual(files.count(f"trees/{historical}.json"), 1)

        with patch("ark_harness.review.read_model", wraps=read_model) as read:
            sid = ingest(self.run_root, source(commit=historical))
            assert_trees_read_once(read)
            read.reset_mock()
            with patch("ark_harness.__main__.emit") as emit:
                code = cli_main(["check-link", "--run", str(self.run_root),
                                 "--source-id", sid, "--href", "README.md"])
            self.assertEqual(code, 0)
            self.assertEqual(emit.call_args.args[0][0]["detail"], historical + ":README.md")
            assert_trees_read_once(read)

    def test_check_links_matches_individual_checks_and_verifies_once(self):
        historical = "a" * 40
        add_tree(self.run_root, snapshot(commit=historical))
        sid = ingest(self.run_root, source())
        ingest(self.run_root, source("AGENTS.md"))
        args = ("--run", str(self.run_root), "--source-id", sid)
        hrefs = ["README.md#section", "missing.md", "https://example.org/",
                 f"https://github.com/{FIXTURE['repository']}/blob/{historical}/AGENTS.md",
                 "README.md#section"]
        before = self.business_files()
        expected = []
        for href in hrefs:
            single = self.cli("check-link", *args, "--href", href)
            self.assertEqual(single.returncode, int(href == "missing.md"), single.stderr)
            expected.append({"href": href, "checks": json.loads(single.stdout)})
        with patch.object(review, "snapshots", wraps=review.snapshots) as trees, \
                patch.object(review, "verify_source", wraps=review.verify_source) as verify:
            batch = self.cli("check-links", *args, *(arg for href in hrefs for arg in ("--href", href)))
        self.assertEqual(batch.returncode, 1, batch.stderr)
        self.assertEqual(json.loads(batch.stdout), expected)
        trees.assert_called_once()
        self.assertEqual(verify.call_count, 2)
        self.assertEqual(self.business_files(), before)

        unchecked = self.cli("check-links", *args, "--href", hrefs[2])
        self.assertEqual(unchecked.returncode, 0, unchecked.stderr)
        self.assertEqual(json.loads(unchecked.stdout), [expected[2]])
        self.assertEqual(expected[2]["checks"][0]["status"], "not-checked")

        malformed = self.cli("check-links", *args, "--href", "README.md", "--href", "https://[")
        self.assertEqual(malformed.returncode, 2)
        self.assertEqual(malformed.stdout, "")

    def test_check_links_rejects_unknown_origin_and_rechecks_all_objects(self):
        sid = ingest(self.run_root, source())
        other = source("AGENTS.md")
        ingest(self.run_root, other)
        args = ("check-links", "--run", str(self.run_root), "--href", "README.md",
                "--href", "AGENTS.md", "--source-id")
        unknown = self.cli(*args, f"{FIXTURE['commit']}:missing.md")
        self.assertEqual(unknown.returncode, 2)
        self.assertIn("verified source", unknown.stderr)
        self.assertEqual(unknown.stdout, "")
        self.assertEqual(self.cli(*args, sid).returncode, 0)
        (self.run_root / "objects" / other.blob_sha).write_bytes(b"changed")
        corrupt = self.cli(*args, sid)
        self.assertEqual(corrupt.returncode, 2)
        self.assertIn("Git blob mismatch", corrupt.stderr)
        self.assertEqual(corrupt.stdout, "")

    def test_historical_snapshot_keeps_own_version(self):
        historical = "a" * 40
        add_tree(self.run_root, snapshot(commit=historical))
        sid = ingest(self.run_root, source(commit=historical))
        self.assertTrue(sid.startswith(historical))
        self.assertEqual(load_run(self.run_root).snapshot_commit, FIXTURE["commit"])

    def test_cli_resume_in_fresh_process(self):
        self.populate()
        pause(self.run_root, "process-boundary test")
        result = self.cli_process("resume", "--run", str(self.run_root), "--authority", "existing test authority")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(load_run(self.run_root).state, "active")

    def test_changed_tool_code_requires_recorded_version(self):
        with patch("ark_harness.review.code_digest", return_value="0" * 64):
            with self.assertRaisesRegex(ValueError, "code differs"):
                load_run(self.run_root)

    def test_concurrent_cli_writer_is_rejected(self):
        import fcntl
        self.populate()
        before = self.business_files()
        source_id = f"{self.run.snapshot_commit}:README.md"
        with (self.run_root / ".writer-lock").open("a+b") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            for args in (("note", "--kind", "fetch-failed", "--detail", "unavailable source"),
                         ("status",), ("show", "--source-id", source_id),
                         ("check-links", "--source-id", source_id, "--href", "README.md")):
                with self.subTest(command=args[0]):
                    result = self.cli_process(args[0], "--run", str(self.run_root), *args[1:])
                    self.assertEqual(result.returncode, 2)
                    self.assertIn("another command", json.loads(result.stderr)["detail"])
                    self.assertEqual(self.business_files(), before)

    def test_new_run_cannot_overwrite_existing_checkpoint(self):
        with self.assertRaises(FileExistsError):
            start(self.run_root, self.profile, self.request, snapshot(), "f" * 40)

    def test_source_repository_cannot_be_run_storage(self):
        forbidden = Path(__file__).resolve().parents[2] / "harness-forbidden-run"
        with self.assertRaisesRegex(ValueError, "outside"):
            start(forbidden, self.profile, self.request, snapshot(), "f" * 40)
        self.assertFalse(forbidden.exists())


if __name__ == "__main__":
    unittest.main()
