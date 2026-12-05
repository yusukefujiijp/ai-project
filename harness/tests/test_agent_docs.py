"""Regression checks for agent-doc inventory and enforceable skill/kernel lint."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from ark_harness.agent_docs import failures, inventory, lint_agent_docs, parse_frontmatter, summarize


class AgentDocTests(unittest.TestCase):
    def test_parse_frontmatter_reads_discovery_fields(self):
        meta, body = parse_frontmatter("---\nname: demo-skill\ndescription: Do the demo.\n---\n# Body\n")
        self.assertEqual(meta["name"], "demo-skill")
        self.assertEqual(meta["description"], "Do the demo.")
        self.assertTrue(body.startswith("# Body"))

    def test_inventory_counts_skills_and_kernel(self):
        # harness/tests/file -> parents[2] == repository root
        root = Path(__file__).resolve().parents[2]
        self.assertTrue((root / "AGENTS.md").is_file())
        items = inventory(root)
        summary = summarize(items)
        self.assertGreater(summary["total_bytes"], 0)
        self.assertIn("root-kernel", summary["by_kind"])
        if (root / "skills").is_dir():
            self.assertIn("skill-body", summary["by_kind"])

    def test_lint_detects_missing_description_and_readme(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "AGENTS.md").write_text(
                "# AGENTS.md\n\n## 1. Role Map / x\n\n- [README.md](README.md): nav\n",
                encoding="utf-8",
            )
            (root / "README.md").write_text("# root\n", encoding="utf-8")
            skill = root / "skills" / "broken-skill"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text("---\nname: broken-skill\n---\n# x\n", encoding="utf-8")
            findings = lint_agent_docs(root)
            codes = {f.code for f in failures(findings)}
            self.assertIn("skill-description-missing", codes)
            self.assertIn("skill-readme-missing", codes)

    def test_lint_accepts_minimal_valid_skill(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "AGENTS.md").write_text(
                "# AGENTS.md\n\n## 1. Role Map / x\n\n- [README.md](README.md): nav\n",
                encoding="utf-8",
            )
            (root / "README.md").write_text("# root\n", encoding="utf-8")
            skill = root / "skills" / "ok-skill"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                "---\nname: ok-skill\ndescription: Valid brief trigger.\n---\n# Ok\n",
                encoding="utf-8",
            )
            (skill / "README.md").write_text("# Ok skill\n", encoding="utf-8")
            self.assertEqual(failures(lint_agent_docs(root)), [])


if __name__ == "__main__":
    unittest.main()
