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


def doc(body: str, version: str | None = None) -> str:
    fm = f'---\nversion: "{version}"\nexpected_eof: "EOF::X::{version}"\n---\n\n' if version else ""
    return fm + body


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
        (problem,) = self.run_check({"a.md": doc(CITE)})
        self.assertIn("new-citation: a.md -> v003", problem)
        self.assertIn("(line 1)", problem)

    def test_plain_link_without_version_passes(self):
        self.assertEqual(self.run_check({"a.md": doc("書式は [decision-answers.md](decision-answers.md) が所有する。\n")}), [])

    def test_document_names_without_md_suffix_count(self):
        for name in ("DESIGN-LAW", "CURRENT", "README", "charter", "CONTROL", "SKILL", "AGENTS"):
            with self.subTest(name=name):
                self.assertEqual(len(self.run_check({"a.md": doc(f"{name} v004 を参照。\n")})), 1)

    def test_version_without_a_document_on_the_line_passes(self):
        self.assertEqual(self.run_check({"a.md": doc("この手順は v004 で採用した。\n")}), [])

    def test_suffix_versions_count(self):
        (problem,) = self.run_check({"a.md": doc("'handoff.md'、'v002-candidate'、blob abc。\n")})
        self.assertIn("a.md -> v002-candidate", problem)

    def test_version_inside_a_file_name_is_not_a_citation(self):
        files = {"a.md": doc(
            "'ai-plan-mode-v005.md' と single-prompt-v005.md と 2026-12-08-v001-restatement.md を移した。\n"
            "- 構造：[v001.schema.json](../../formats/task-records/v001.schema.json)\n"
        )}
        self.assertEqual(self.run_check(files), [])

    def test_front_matter_is_not_scanned(self):
        text = '---\nversion: "v002"\norigin: "decision-answers.md v003"\n---\n\nbody\n'
        self.assertEqual(self.run_check({"a.md": text}), [])

    def test_eof_markers_are_not_citations(self):
        text = doc("本文\n\nEOF::OTHER_README::v004\n") + '  eof_sentinel: "EOF::SEED::v002-candidate"\n'
        text += "先頭から 'EOF::AI_NEXT_THREAD_HANDOFF::v002-candidate' まで [handoff.md](handoff.md) を読む。\n"
        self.assertEqual(self.run_check({"a.md": text}), [])

    def test_history_sections_and_own_history_lines_are_skipped(self):
        text = doc(
            "本文\n\n## 改訂履歴\n\n- v003（2026-12-12）: [decision-answers.md](decision-answers.md) を更新\n"
            "### 小見出し\nDESIGN-LAW v003 の記録\n\n## 次の節\n\n改訂 v002（2026-12-05）: 'x.md' を v002 にした。\n"
            "README版: v002 / 2026-10-27（Asia/Tokyo）\n"
        )
        self.assertEqual(self.run_check({"a.md": text}), [])
        (problem,) = self.run_check({"a.md": doc("## 履歴\n\nold\n\n## 本文\n\nREADME v024 を見る。\n")})
        self.assertIn("a.md -> v024", problem)

    def test_same_number_as_own_version_still_counts(self):
        (problem,) = self.run_check({"a.md": doc("判断表（decision-answers v003）の指示文。[decision-answers.md](decision-answers.md)\n", version="v003")})
        self.assertIn("a.md -> v003", problem)

    def test_citation_inside_a_fenced_paste_query_counts(self):
        text = doc("FENCE\n定義の正本は SKILL.md と方法 v001 です。\nFENCE\n".replace("FENCE", "~~~"))
        (problem,) = self.run_check({"a.md": text})
        self.assertIn("a.md -> v001", problem)

    def test_muse_and_historical_areas_are_not_scanned(self):
        files = {
            "ai/agents/muse/README.md": doc(CITE),
            "ai/agents/muse/tower/lane/herd-lane/README.md": doc(CITE),
            "__archives/a.md": doc(CITE),
            "skills/__archives/a.md": doc(CITE),
            "ark-project/ark27/README.md": doc(CITE),
            "control-center/changes/STR-001.md": doc(CITE),
            "notes/records/a.md": doc(CITE),
            "x/artifacts/a.md": doc(CITE),
            "x/handoff.md": doc(CITE),
            "x/dialogue-log.md": doc(CITE),
            "x/migration_plan.md": doc(CITE),
            "x/report_2026-12-04.md": doc(CITE),
            "notes.txt": CITE,
        }
        self.assertEqual(self.run_check(files), [])

    def test_live_non_muse_areas_are_scanned(self):
        for path in ("README.md", "ai/agents/grok-bot/decision-table.md", "skills/load/README.md", "ai/agents/muse-notes.md"):
            with self.subTest(path=path):
                self.assertEqual(len(self.run_check({path: doc(CITE)})), 1)

    def test_baseline_tolerates_existing_citations(self):
        line = "a.md -> v003 | " + CITE.strip() + "\n"
        self.assertEqual(self.run_check({"a.md": doc(CITE)}, "# comment\n" + line), [])

    def test_new_citation_fails_even_when_the_file_is_baselined(self):
        line = "a.md -> v003 | " + CITE.strip() + "\n"
        (problem,) = self.run_check({"a.md": doc(CITE + "DESIGN-LAW v004 を見る。\n")}, line)
        self.assertIn("new-citation: a.md -> v004", problem)

    def test_editing_a_baselined_line_is_new_and_stale(self):
        line = "a.md -> v003 | " + CITE.strip() + "\n"
        problems = self.run_check({"a.md": doc(CITE.replace("v003", "v004"))}, line)
        self.assertEqual(len(problems), 2)
        self.assertTrue(any(p.startswith("new-citation") for p in problems))
        self.assertTrue(any(p.startswith("stale-baseline") for p in problems))

    def test_fixed_or_deleted_baseline_entry_is_stale(self):
        line = "a.md -> v003 | " + CITE.strip() + "\n"
        (problem,) = self.run_check({"a.md": doc("書式は [decision-answers.md](decision-answers.md) が所有する。\n")}, line)
        self.assertTrue(problem.startswith("stale-baseline"))
        (problem,) = self.run_check({"b.md": "x\n"}, line)
        self.assertIn("a.md -> v003", problem)

    def test_duplicate_lines_are_counted(self):
        line = "a.md -> v003 | " + CITE.strip() + "\n"
        self.assertEqual(self.run_check({"a.md": doc(CITE + CITE)}, line + line), [])
        (problem,) = self.run_check({"a.md": doc(CITE + CITE)}, line)
        self.assertTrue(problem.startswith("new-citation"))
        (problem,) = self.run_check({"a.md": doc(CITE)}, line + line)
        self.assertTrue(problem.startswith("stale-baseline"))

    def test_moving_a_line_keeps_the_baseline_valid(self):
        line = "a.md -> v003 | " + CITE.strip() + "\n"
        self.assertEqual(self.run_check({"a.md": doc("前置き\n\n" + CITE)}, line), [])

    def test_cli_exit_codes_and_sorted_output(self):
        ok = self.cli({"a.md": "x\n"})
        self.assertEqual(ok.returncode, 0, ok.stdout)
        bad = self.cli({"b.md": doc(CITE), "a.md": doc("DESIGN-LAW v004\n")})
        self.assertEqual(bad.returncode, 1)
        out = bad.stdout.splitlines()
        self.assertEqual(len(out), 2)
        self.assertTrue(all(l.startswith("version-citations: ") for l in out))
        self.assertIn("a.md", out[0])
        self.assertIn("b.md", out[1])
        listed = self.cli({"b.md": doc(CITE), "a.md": doc("DESIGN-LAW v004\n")}, "", "--list")
        self.assertEqual(listed.returncode, 0)
        self.assertEqual(listed.stdout.splitlines(), ["a.md -> v004 | DESIGN-LAW v004", "b.md -> v003 | " + CITE.strip()])


if __name__ == "__main__":
    unittest.main()
