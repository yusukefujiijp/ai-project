import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_version_citations as cvc  # noqa: E402

SCRIPT = Path(__file__).resolve().parents[1] / "check_version_citations.py"
CITE = "共通の書式は [decision-answers.md](decision-answers.md) v003 が所有する。\n"


def repo(files: dict[str, str], *, use_git: bool = True) -> tempfile.TemporaryDirectory:
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
    if use_git:
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    return tmp


class VersionCitations(unittest.TestCase):
    def run_check(self, files, baseline_text=""):
        with repo(files, use_git=False) as tmp, patch.object(cvc, "tracked_files", return_value=sorted(files)):
            baseline = Path(tmp) / "baseline.txt"
            baseline.write_text(baseline_text, encoding="utf-8")
            return cvc.check(Path(tmp), baseline)

    def cli(self, files, baseline_text="", *args):
        with repo(files) as tmp:
            baseline = Path(tmp) / "baseline.txt"
            baseline.write_text(baseline_text, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(SCRIPT), "--root", tmp, "--baseline", str(baseline), *args],
                capture_output=True, text=True,
            )

    def test_link_followed_by_version_is_a_citation(self):
        (problem,) = self.run_check({"a.md": CITE})
        self.assertIn("new-citation: a.md -> v003", problem)
        self.assertIn("(line 1)", problem)

    def test_document_names_without_md_suffix_count(self):
        for name in ("DESIGN-LAW", "CURRENT", "README", "charter", "CONTROL", "SKILL", "AGENTS"):
            with self.subTest(name=name):
                text = f"{name} v004 を参照。"
                self.assertEqual(cvc.citations_in(text), [(1, ["v004"], text)])

    def test_suffix_versions_count(self):
        text = "'handoff.md'、'v002-candidate'、blob abc。"
        self.assertEqual(cvc.citations_in(text), [(1, ["v002-candidate"], text)])

    def test_non_citations_are_ignored(self):
        cases = {
            "empty": "",
            "plain link": "書式は [decision-answers.md](decision-answers.md) が所有する。",
            "no document": "この手順は v004 で採用した。",
            "file names": "'ai-plan-mode-v005.md' と single-prompt-v005.md と 2026-12-08-v001-restatement.md を移した。",
            "schema": "- 構造：[v001.schema.json](../../formats/task-records/v001.schema.json)",
            "front matter": '---\nversion: "v002"\norigin: "decision-answers.md v003"\n---\n\nbody\n',
            "EOF": 'EOF::OTHER_README::v004\n  eof_sentinel: "EOF::SEED::v002-candidate"\n',
            "quoted EOF": "先頭から 'EOF::AI_NEXT_THREAD_HANDOFF::v002-candidate' まで [handoff.md](handoff.md) を読む。",
        }
        for kind, text in cases.items():
            with self.subTest(kind=kind):
                self.assertEqual(cvc.citations_in(text), [])

    def test_only_version_starts_inside_markers_are_excluded(self):
        mixed = """README v001 'EOF::A::v002,v003' v004-candidate|"END::B::v005"|v001 A1_EOF_::v006 v007"""
        cases = {
            mixed: ["v001", "v004-candidate", "v001", "v007"],
            # The suffix overlaps a marker, but the version starts before it.
            "AGENTS v008-tag_EOF_::v009 | v010_EOF_::v011 | v012": ["v008-tag", "v012"],
            "SKILL EOF::v001 END:v002 _EOF_::v003 eof::DOC::v004 v005.md": ["v001", "v002", "v003", "v004"],
        }
        for line, versions in cases.items():
            with self.subTest(line=line):
                self.assertEqual(cvc.citations_in(line), [(1, versions, line)])

    def test_many_versions_share_one_marker_scan(self):
        versions = [f"v{i:03d}" for i in range(32)]
        for separator in (" ", " EOF::A::v100 END::B::v200 "):
            line = "README " + separator.join(versions)
            with self.subTest(separator=separator):
                with patch.object(cvc, "MARKER_TAIL", wraps=cvc.MARKER_TAIL) as markers:
                    self.assertEqual(cvc.citations_in(line), [(1, versions, line)])
                    self.assertLessEqual(markers.finditer.call_count, 1)

    def test_history_sections_and_own_history_lines_are_skipped(self):
        text = (
            "本文\n\n## 改訂履歴\n\n- v003（2026-12-12）: [decision-answers.md](decision-answers.md) を更新\n"
            "### 小見出し\nDESIGN-LAW v003 の記録\n\n## 次の節\n\n改訂 v002（2026-12-05）: 'x.md' を v002 にした。\n"
            "README版: v002 / 2026-10-27（Asia/Tokyo）\n"
        )
        self.assertEqual(cvc.citations_in(text), [])
        body = "## 履歴\nREADME v023\n## 本文\nREADME v024 を見る。"
        self.assertEqual(cvc.citations_in(body), [(4, ["v024"], "README v024 を見る。")])

    def test_same_number_as_own_version_still_counts(self):
        text = '---\nversion: "v003"\n---\n' + CITE
        self.assertEqual(cvc.citations_in(text), [(4, ["v003"], CITE.strip())])

    def test_citation_inside_a_fenced_paste_query_counts(self):
        line = "定義の正本は SKILL.md と方法 v001 です。"
        self.assertEqual(cvc.citations_in(f"~~~\n{line}\n~~~\n"), [(2, ["v001"], line)])

    def test_fenced_heading_cannot_start_history_or_hide_citations(self):
        text = (
            "---\nversion: v001\n---\n"
            "````markdown\n```\n# SKILL v002\n# History\nREADME v003\n````\n"
            "CURRENT v004\n"
        )
        self.assertEqual(cvc.citations_in(text), [
            (6, ["v002"], "# SKILL v002"),
            (8, ["v003"], "README v003"),
            (10, ["v004"], "CURRENT v004"),
        ])

    def test_fenced_heading_cannot_end_real_history(self):
        text = (
            "## 履歴\n~~~text\n# Example\nREADME v001\n~~~~\n"
            "README v002\n## 本文\nREADME v003\n"
        )
        self.assertEqual(cvc.citations_in(text), [(8, ["v003"], "README v003")])

    def test_muse_and_historical_areas_are_not_scanned(self):
        files = {
            "ai/agents/muse/README.md": CITE,
            "ai/agents/muse/tower/lane/herd-lane/README.md": CITE,
            "__archives/a.md": CITE,
            "skills/__archives/a.md": CITE,
            "ark-project/ark27/README.md": CITE,
            "control-center/changes/STR-001.md": CITE,
            "notes/records/a.md": CITE,
            "x/artifacts/a.md": CITE,
            "x/handoff.md": CITE,
            "x/dialogue-log.md": CITE,
            "x/migration_plan.md": CITE,
            "x/report_2026-12-04.md": CITE,
            "notes.txt": CITE,
        }
        self.assertEqual(self.run_check(files), [])

    def test_live_non_muse_areas_are_scanned(self):
        paths = ["README.md", "ai/agents/grok-bot/decision-table.md", "skills/load/README.md", "ai/agents/muse-notes.md"]
        problems = self.run_check(dict.fromkeys(paths, CITE))
        self.assertCountEqual([p.split(" -> ")[0] for p in problems], [f"new-citation: {path}" for path in paths])

    def test_baseline_tolerates_existing_citations_after_line_move(self):
        line = "a.md -> v003 | " + CITE.strip() + "\n"
        self.assertEqual(self.run_check({"a.md": "前置き\n\n" + CITE}, "# comment\n" + line), [])

    def test_new_citation_fails_even_when_the_file_is_baselined(self):
        line = "a.md -> v003 | " + CITE.strip() + "\n"
        (problem,) = self.run_check({"a.md": CITE + "DESIGN-LAW v004 を見る。\n"}, line)
        self.assertIn("new-citation: a.md -> v004", problem)

    def test_editing_a_baselined_line_is_new_and_stale(self):
        line = "a.md -> v003 | " + CITE.strip() + "\n"
        problems = self.run_check({"a.md": CITE.replace("v003", "v004")}, line)
        self.assertEqual(len(problems), 2)
        self.assertTrue(any(p.startswith("new-citation") for p in problems))
        self.assertTrue(any(p.startswith("stale-baseline") for p in problems))

    # Regression: PR #96 left stale entries after replacing two documents.
    def test_fixed_or_deleted_baseline_entry_is_stale(self):
        line = "a.md -> v003 | " + CITE.strip() + "\n"
        (problem,) = self.run_check({"a.md": "書式は [decision-answers.md](decision-answers.md) が所有する。\n"}, line)
        self.assertTrue(problem.startswith("stale-baseline"))
        (problem,) = self.run_check({"b.md": "x\n"}, line)
        self.assertIn("a.md -> v003", problem)

    def test_duplicate_lines_are_counted(self):
        line = "a.md -> v003 | " + CITE.strip() + "\n"
        self.assertEqual(self.run_check({"a.md": CITE + CITE}, line + line), [])
        (problem,) = self.run_check({"a.md": CITE + CITE}, line)
        self.assertTrue(problem.startswith("new-citation"))
        (problem,) = self.run_check({"a.md": CITE}, line + line)
        self.assertTrue(problem.startswith("stale-baseline"))

    def test_repeated_diagnostics_reuse_one_message_per_entry(self):
        allowed = "a.md -> v003 | " + CITE.strip() + "\n"
        stale = "a.md -> v002 | README v002\n"
        problems = self.run_check({"a.md": CITE + "README v003\n" + CITE * 2}, allowed + stale * 2)
        self.assertEqual(len(problems), 5)
        self.assertIn("new-citation: a.md -> v003 (line 2)", problems[0])
        self.assertIn("new-citation: a.md -> v003 (line 1,3,4)", problems[1])
        self.assertIs(problems[1], problems[2])
        self.assertTrue(problems[3].startswith("stale-baseline: 'a.md -> v002"))
        self.assertIs(problems[3], problems[4])

    def test_cli_exit_codes_and_sorted_output(self):
        ok = self.cli({"a.md": "x\n"})
        self.assertEqual(ok.returncode, 0, ok.stdout)
        bad = self.cli({"b.md": CITE, "a.md": "DESIGN-LAW v004\n"})
        self.assertEqual(bad.returncode, 1)
        out = bad.stdout.splitlines()
        self.assertEqual(len(out), 2)
        self.assertTrue(all(l.startswith("version-citations: ") for l in out))
        self.assertIn("a.md", out[0])
        self.assertIn("b.md", out[1])
        listed = self.cli({"b.md": CITE, "a.md": "DESIGN-LAW v004\n"}, "", "--list")
        self.assertEqual(listed.returncode, 0)
        self.assertEqual(listed.stdout.splitlines(), ["a.md -> v004 | DESIGN-LAW v004", "b.md -> v003 | " + CITE.strip()])


if __name__ == "__main__":
    unittest.main()
