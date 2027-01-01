import sys
import unittest
from importlib import import_module
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
with patch.object(sys, "path", [str(ROOT), *sys.path]), patch.object(sys, "dont_write_bytecode", True):
    run = import_module("sandbox.sqlite-correction.run")


class SQLiteJsonEqual(unittest.TestCase):
    def test_builtin_strings_and_booleans_skip_serialization(self):
        with patch.object(run, "canonical_json", wraps=run.canonical_json) as encode:
            self.assertTrue(run.json_equal("訂正\n", "訂正\n"))
            self.assertFalse(run.json_equal("訂正\n", r"訂正\n"))
            self.assertTrue(run.json_equal(True, True))
            self.assertFalse(run.json_equal(True, False))
            encode.assert_not_called()

    def test_other_values_keep_json_semantics(self):
        self.assertFalse(run.json_equal(True, 1))
        self.assertFalse(run.json_equal(0, False))
        self.assertFalse(run.json_equal(1, 1.0))
        self.assertFalse(run.json_equal({"v": [False]}, {"v": [0]}))
        self.assertFalse(run.json_equal(-0.0, 0.0))
        self.assertTrue(run.json_equal(float("nan"), float("nan")))

    def test_string_subclass_cannot_override_json_equality(self):
        class AlwaysEqual(str):
            def __eq__(self, other):
                return True

        self.assertFalse(run.json_equal("a", AlwaysEqual("b")))
        self.assertFalse(run.json_equal(AlwaysEqual("a"), AlwaysEqual("b")))
