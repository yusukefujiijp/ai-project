import sys
import unittest
from functools import cache
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_recall_sources as recall


class RecallSourceCache(unittest.TestCase):
    def test_cache_keeps_only_reference_fields_and_reports_duplicate_ids_once(self):
        ref = {"path": "r.json", "record_id": "r", "reviewed_revision": 1,
               "node_ids": ["n"], "source_ids": ["s"]}
        portal = {"scenes": [{"id": "scene"}], "items": [
            {"id": "item", "scene_ids": ["scene"], "source_refs": [ref, ref]},
        ]}
        record = {"record_id": "r", "revision": 2, "text": "body",
                  "nodes": [{"id": "n", "text": "node"}, {"id": "n"}],
                  "sources": [{"id": "s", "text": "source"}, {"id": "s"}]}

        # Inspect what the per-check cache retains without relying on GC timing.
        def capture(load):
            self.lookup = cache(load)
            return self.lookup

        with (
            patch.object(recall, "cache", capture),
            patch.object(recall, "read_object", side_effect=[portal, record]) as read,
        ):
            errors, reviews = recall.check(Path.cwd())
            self.assertEqual(self.lookup("r.json"), ("r", 2, {"n"}, {"s"}))
        self.assertEqual(read.call_count, 2)
        self.assertEqual(errors, [
            "r.json: nodes[1]: duplicate id 'n'",
            "r.json: sources[1]: duplicate id 's'",
        ])
        self.assertEqual(reviews, [
            f"{recall.ITEMS}: item.source_refs[{i}] -> r.json: reviewed_revision 1 -> revision 2"
            for i in range(2)
        ])
