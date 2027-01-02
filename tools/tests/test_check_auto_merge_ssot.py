"""Unit tests for tools/check_auto_merge_ssot.py."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import check_auto_merge_ssot as checker


class CheckAutoMergeSsotTests(unittest.TestCase):
    def test_catches_past_for_outside_ais_duplication(self):
        # Exact excerpt from ai/agents/ai-to-ai-communication/conventions/for-outside-ais.md
        # before PR #134 (9a1d6359~1).
        past_doc = "\n".join([
            "## 自動マージの条件",
            "3. 変更が `.md` ファイルだけ",
            "4. ファイルの削除がなく、ワークフロー・設定・Skill 構造の変更もない",
            "5. 権限文書ではない",
        ])
        hits = checker.scan_text(past_doc)
        self.assertEqual(set(hits), {"md-only", "no-delete", "no-structure-change"})

    def test_catches_past_muse_auto_merge_duplication(self):
        # Exact excerpt from ai/agents/muse/auto-merge.md before cafe966c.
        past_doc = "\n".join([
            "## 2. 自動マージの条件（5つ全部）",
            "3. 変更が .md ファイルのみであること",
            "4. ファイルの削除がないこと",
            "5. workflow・config・skill の構造変更がないこと",
        ])
        hits = checker.scan_text(past_doc)
        self.assertEqual(
            set(hits),
            {"condition-heading", "md-only", "no-delete", "no-structure-change"},
        )

    def test_allows_canonical_links_fences_and_frozen_paths(self):
        self.assertFalse(checker.is_in_scope(checker.CANONICAL))
        self.assertFalse(checker.is_in_scope("__archives/old.md"))
        self.assertFalse(checker.is_in_scope("ark-project/ark27/handoff.md"))
        self.assertFalse(checker.is_in_scope("ai/agents/archive/note.md"))
        self.assertTrue(checker.is_in_scope("ai/agents/muse/auto-merge.md"))

        doc = "\n".join([
            "自動マージの条件は [auto-merge.md §3](../conventions/auto-merge.md) に従う。",
            "```md",
            "3. 変更が .md ファイルだけ",
            "4. ファイルの削除がなく、ワークフロー・設定・Skill 構造の変更もない",
            "```",
        ])
        self.assertEqual(checker.scan_text(doc), {})

    def test_baseline_is_one_way_ratchet(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            doc = root / "docs" / "guide.md"
            doc.parent.mkdir(parents=True)
            doc.write_text("変更が .md だけなら自動マージ\n", encoding="utf-8")
            baseline = root / "tools" / "auto-merge-ssot-baseline.txt"
            baseline.parent.mkdir(parents=True)
            baseline.write_text("# header\n", encoding="utf-8")

            # New violation fails.
            new_v, stale = checker.check_repo(root, baseline, files=["docs/guide.md"])
            self.assertEqual(len(new_v), 1)
            self.assertIn("docs/guide.md -> md-only", new_v[0])
            self.assertIn(checker.CANONICAL, new_v[0])
            self.assertEqual(stale, [])

            # Listed baseline entry passes.
            baseline.write_text("docs/guide.md -> md-only\n", encoding="utf-8")
            new_v, stale = checker.check_repo(root, baseline, files=["docs/guide.md"])
            self.assertEqual(new_v, [])
            self.assertEqual(stale, [])

            # Fixed baseline entry fails until removed (one-way ratchet).
            doc.write_text("auto-merge.md §3 を参照する。\n", encoding="utf-8")
            new_v, stale = checker.check_repo(root, baseline, files=["docs/guide.md"])
            self.assertEqual(new_v, [])
            self.assertEqual(stale, ["docs/guide.md -> md-only"])

    def test_live_repo_clean(self):
        new_v, stale = checker.check_repo(ROOT, ROOT / checker.DEFAULT_BASELINE)
        self.assertEqual(new_v, [], f"New auto-merge §3 duplications: {new_v}")
        self.assertEqual(stale, [], f"Stale baseline entries to remove: {stale}")


if __name__ == "__main__":
    unittest.main()
