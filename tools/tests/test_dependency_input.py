import hashlib
import json
import sys
import unittest
from importlib import import_module
from pathlib import Path
from unittest.mock import call, patch

ROOT = Path(__file__).resolve().parents[2]
with patch.object(sys, "path", [str(ROOT), *sys.path]), patch.object(sys, "dont_write_bytecode", True):
    paths = import_module("sandbox.sqlite-correction.check_dependency_paths")


class DependencyInput(unittest.TestCase):
    def test_source_refs_use_one_digest_and_physical_line_numbers(self):
        fixture = (ROOT / paths.SOURCE).read_bytes()
        code_hash = hashlib.sha256((ROOT / paths.SCRIPT_SOURCE).read_bytes()).hexdigest()
        with patch.object(paths, "digest", wraps=paths.digest) as digest:
            derived, nodes, edges, provenance, reference, metadata = paths.prepare_input(
                fixture, paths.snapshot, paths.baseline, None, code_hash)
        self.assertEqual(digest.call_args_list.count(call(derived)), 1)
        expected = hashlib.sha256(derived).hexdigest()
        self.assertEqual(provenance["input"]["sha256"], expected)
        rows = [json.loads(line) for line in derived.splitlines()]
        self.assertEqual(reference, paths.encode({row["id"]: row for row in rows}))
        records = nodes | edges
        refs = json.loads(metadata)
        for number, row in enumerate(rows, 1):
            ref = records[row["id"]]["source_ref"]
            self.assertEqual(ref, refs[row["id"]])
            self.assertEqual((ref["input_line"], ref["input_sha256"]), (number, expected))
