import unittest
from unittest.mock import patch

from ark_harness.contracts import LineRange, TreeEntry, _value


class ContractTypeTests(unittest.TestCase):
    def test_exact_types_skip_typing_lookups(self):
        with (
            patch("ark_harness.contracts.get_origin") as origin,
            patch("ark_harness.contracts.get_args") as args,
        ):
            for value in ("text", 0, False, None):
                self.assertIs(_value(type(value), value), value)
            origin.assert_not_called()
            args.assert_not_called()

    def test_integer_field_rejects_subclasses_and_coercion(self):
        class Number(int):
            pass

        error = r"^LineRange\.start: expected int; coercion is disabled$"
        for value in (True, Number(1), 1.0, "1"):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, error):
                LineRange(start=value, end=2)

    def test_exact_types_still_require_annotated_rules_and_literal_matches(self):
        entry = dict(path="a", mode="100644", type="blob", sha="a" * 40, size=0)
        for size in (0, None):
            self.assertIs(TreeEntry.from_dict(entry | {"size": size}).size, size)
        for name, invalid in (("size", -1), ("size", False), ("sha", "bad"), ("mode", "100600")):
            error = rf"^TreeEntry\.{name}:"
            with self.subTest(name=name, invalid=invalid), self.assertRaisesRegex(ValueError, error):
                TreeEntry.from_dict(entry | {name: invalid})
