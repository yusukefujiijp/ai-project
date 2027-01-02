import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_json
import check_recall_sources as recall


class PortalReferences(unittest.TestCase):
    def test_repository_references_resolve(self):
        errors, _ = recall.check(Path(__file__).resolve().parents[2])
        self.assertEqual(errors, [])


class RecallSources(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "repo"
        self.items = self.root / recall.ITEMS
        self.items.parent.mkdir(parents=True)
        self.source = self.root / "record.json"
        self.record = {
            "record_id": "record", "revision": 2,
            "source_context": {"canonical_path": "record.json"},
            "nodes": [{"id": "n1"}, {"id": "n2"}], "sources": [{"id": "s1"}],
        }
        self.ref = {
            "path": "record.json", "record_id": "record", "reviewed_revision": 2,
            "node_ids": ["n1", "n2"], "source_ids": ["s1"],
        }
        self.item = {"id": "example", "scene_ids": ["scene"], "source_refs": [self.ref]}
        self.portal = {"scenes": [{"id": "scene"}], "items": [self.item]}
        self.save()

    def save(self):
        self.items.write_text(json.dumps(self.portal), encoding="utf-8")
        self.source.write_text(json.dumps(self.record), encoding="utf-8")

    def cli(self):
        output = io.StringIO()
        with redirect_stdout(output):
            code = recall.main(["--root", str(self.root)])
        return code, output.getvalue()

    def test_matching_revision_is_quiet(self):
        self.assertEqual(self.cli(), (0, ""))

    def test_new_revision_is_only_a_notice_and_does_not_edit_either_file(self):
        self.record["revision"] = 3
        self.save()
        before = self.items.read_bytes(), self.source.read_bytes()
        code, output = self.cli()
        self.assertEqual(code, 0)
        for part in ("要確認", "example", "record.json", "reviewed_revision 2", "revision 3"):
            self.assertIn(part, output)
        self.assertEqual(before, (self.items.read_bytes(), self.source.read_bytes()))

    def test_valid_json_with_missing_ids_fails_and_names_all_fields(self):
        self.ref["node_ids"][1] = "missing-node"
        self.ref["source_ids"] = ["missing-source"]
        self.item["scene_ids"].append("missing-scene")
        self.save()
        self.assertEqual(check_json.problems_in(recall.ITEMS, self.items.read_bytes()), [])
        code, output = self.cli()
        self.assertEqual(code, 1)
        for part in ("example", "node_ids", "missing-node", "source_ids", "missing-source",
                     "scene_ids", "missing-scene"):
            self.assertIn(part, output)

    def test_node_in_another_record_does_not_resolve(self):
        other = {
            "record_id": "other", "revision": 2,
            "source_context": {"canonical_path": "other.json"},
            "nodes": [{"id": "n3"}], "sources": [{"id": "s1"}],
        }
        (self.root / "other.json").write_text(json.dumps(other), encoding="utf-8")
        self.item["source_refs"].append(self.ref | {
            "path": "other.json", "record_id": "other", "node_ids": ["n3"],
        })
        self.ref["node_ids"] = ["n3"]
        self.save()
        (error,), reviews = recall.check(self.root)
        self.assertIn("record.json", error)
        self.assertIn("n3", error)
        self.assertEqual(reviews, [])

    def test_record_identity_and_invalid_revisions(self):
        for field, value in (("record_id", "other"), ("reviewed_revision", 3),
                             ("reviewed_revision", True), ("reviewed_revision", None),
                             ("source_ids", []), ("node_ids", "n1")):
            with self.subTest(field=field, value=value):
                self.item["source_refs"] = [self.ref | {field: value}]
                self.save()
                errors, reviews = recall.check(self.root)
                self.assertIn(field, errors[0])
                self.assertEqual(reviews, [])

    def test_missing_absolute_and_escaping_paths(self):
        outside = self.root.parent / "outside.json"
        outside.write_text("{}", encoding="utf-8")
        (self.root / "link.json").symlink_to(outside)
        for path in ("missing.json", str(self.source), "../outside.json", "link.json"):
            with self.subTest(path=path):
                self.ref["path"] = path
                self.save()
                errors, _ = recall.check(self.root)
                self.assertIn(path, errors[0])
                self.assertIn("path", errors[0])

    def test_invalid_source_and_ambiguous_target(self):
        self.source.write_text("{", encoding="utf-8")
        self.assertIn("record.json", recall.check(self.root)[0][0])
        self.record["nodes"].append({"id": "n1"})
        self.save()
        self.assertIn("duplicate id", recall.check(self.root)[0][0])

    def test_bad_record_is_read_once_per_check_and_reported_at_each_reference(self):
        self.item["episode_overrides"] = [{"source_refs": [self.ref]}]
        self.item["corrections"] = [{"source_refs": [self.ref]}]
        self.save()
        truncated = json.dumps(self.record)[:-1]
        with self.assertRaises(json.JSONDecodeError) as invalid:
            json.loads(truncated)
        cases = (
            (truncated, str(invalid.exception)),
            ('{"id": 1, "id": 2}', "duplicate key 'id'"),
            ('{"source_context": {"canonical_path": "other.json"}}',
             "path differs from source_context.canonical_path"),
        )
        for content, message in cases:
            with self.subTest(message=message):
                self.source.write_text(content, encoding="utf-8")
                with patch.object(recall, "read_object", wraps=recall.read_object) as read:
                    errors, reviews = recall.check(self.root)
                self.assertEqual([call.args[1] for call in read.call_args_list], [recall.ITEMS, "record.json"])
                self.assertEqual(errors, [
                    f"{recall.ITEMS}: example{owner}.source_refs[0] -> record.json: {message}"
                    for owner in ("", ".episode_overrides[0]", ".corrections[0]")
                ])
                self.assertEqual(reviews, [])
                self.save()
                self.assertEqual(recall.check(self.root), ([], []))

    def test_later_reference_retries_after_io_error(self):
        self.item["source_refs"].append(self.ref | {"reviewed_revision": 1})
        with patch.object(recall, "read_object", side_effect=[self.portal, OSError("busy"), self.record]):
            errors, reviews = recall.check(self.root)
        prefix = f"{recall.ITEMS}: example.source_refs"
        self.assertEqual(errors, [f"{prefix}[0] -> record.json: busy"])
        self.assertEqual(reviews, [f"{prefix}[1] -> record.json: reviewed_revision 1 -> revision 2"])

    def test_nested_references_and_later_refs_are_checked_independently(self):
        self.item["episode_overrides"] = [{"source_refs": [self.ref | {"node_ids": ["bad"]}]}]
        self.item["corrections"] = [{"source_refs": [self.ref | {"source_ids": ["bad"]}]}]
        self.item["source_refs"].append(self.ref | {"reviewed_revision": 1})
        self.save()
        errors, reviews = recall.check(self.root)
        self.assertEqual(len(errors), 2)
        self.assertIn("episode_overrides[0]", errors[0])
        self.assertIn("corrections[0]", errors[1])
        self.assertEqual(len(reviews), 1)
        self.assertIn("source_refs[1]", reviews[0])
