import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_doc_versions as cdv  # noqa: E402


def repo(files: dict[str, str]) -> tempfile.TemporaryDirectory:
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    return tmp


def doc(version: str, expected: str, last: str) -> str:
    return f'---\nversion: "{version}"\nexpected_eof: "{expected}"\n---\n\nbody\n\n{last}\n\n'


class DocVersions(unittest.TestCase):
    def run_check(self, files, baseline_text=""):
        with repo(files) as tmp:
            baseline = Path(tmp) / "baseline.txt"
            baseline.write_text(baseline_text, encoding="utf-8")
            return cdv.check(Path(tmp), baseline)

    def test_agreeing_markers_pass_in_every_marker_format(self):
        files = {
            "a.md": doc("v005", "EOF::ARK_A::v005", "EOF::ARK_A::v005"),
            "b.md": doc("v002-candidate", "B_EOF_v002-candidate", "B_EOF_v002-candidate"),
            "c.md": doc("1.14.0", "END::C::v1.14.0", "END::C::v1.14.0"),
            "d.md": "---\nexpected_eof: EOF::D::v001\n---\nno version field\nEOF::D::v001\n",
            "e.md": "no front matter\nEOF::E::v009\n",
        }
        self.assertEqual(self.run_check(files), [])

    def test_bumped_version_without_bumped_eof_is_named(self):
        (problem,) = self.run_check({"a.md": doc("v006", "EOF::ARK_A::v005", "EOF::ARK_A::v005")})
        self.assertIn("a.md -> version-mismatch (version v006, expected_eof v005)", problem)

    def test_trailing_eof_left_on_old_version_is_named(self):
        (problem,) = self.run_check({"a.md": doc("v006", "EOF::ARK_A::v006", "EOF::ARK_A::v005")})
        self.assertIn("a.md -> eof-mismatch (expected_eof EOF::ARK_A::v006, last line EOF::ARK_A::v005)", problem)

    def test_suffix_must_match_exactly(self):
        (problem,) = self.run_check({"a.md": doc("v001-human-authorized", "EOF::A::v001", "EOF::A::v001")})
        self.assertIn("version-mismatch", problem)

    def test_declared_eof_without_trailing_marker_fails(self):
        (problem,) = self.run_check({"a.md": doc("v001", "EOF::ARK_A::v001", "last paragraph of prose")})
        self.assertIn("a.md -> eof-missing (expected_eof EOF::ARK_A::v001)", problem)

    def test_frozen_directories_are_not_scanned(self):
        files = {
            "__archives/x.md": doc("v002", "EOF::X::v001", "prose"),
            "ark-project/y.md": doc("v002", "EOF::Y::v001", "prose"),
        }
        self.assertEqual(self.run_check(files), [])

    def test_baseline_tolerates_existing_and_flags_fixed_entries(self):
        files = {"a.md": doc("v002", "EOF::A::v001", "EOF::A::v001")}
        line = "a.md -> version-mismatch (version v002, expected_eof v001)\n"
        self.assertEqual(self.run_check(files, "# comment\n" + line), [])
        (problem,) = self.run_check(files, line + "b.md -> eof-missing (expected_eof EOF::B::v001)\n")
        self.assertTrue(problem.startswith("stale-baseline"))
        self.assertIn("b.md -> eof-missing", problem)

    # Versionless EOF markers (EOF::NAME, END::NAME, NAME_EOF): version lives only in "version:".

    def test_versionless_marker_matching_trailing_line_passes(self):
        files = {
            "a.md": doc("v003", "EOF::NAME", "EOF::NAME"),
            "b.md": doc("v003", "END::NAME", "END::NAME"),
            "c.md": doc("1.2.0", "NAME_EOF", "NAME_EOF"),
            "d.md": "---\nexpected_eof: EOF::D\n---\nno version field\nEOF::D\n",
        }
        self.assertEqual(self.run_check(files), [])

    def test_versionless_marker_without_trailing_marker_fails_with_guidance(self):
        for expected in ("EOF::NAME", "END::NAME", "NAME_EOF"):
            with self.subTest(expected=expected):
                (problem,) = self.run_check({"a.md": doc("v003", expected, "last paragraph of prose")})
                self.assertIn(f"a.md -> eof-missing (expected_eof {expected})", problem)
                self.assertIn(cdv.GUIDANCE, problem)

    def test_versionless_marker_with_other_trailing_marker_fails_as_missing(self):
        (problem,) = self.run_check({"a.md": doc("v003", "EOF::NAME", "EOF::OTHER")})
        self.assertIn("a.md -> eof-missing (expected_eof EOF::NAME)", problem)
        self.assertIn(cdv.GUIDANCE, problem)

    def test_versionless_marker_with_leftover_version_suffix_is_mismatch(self):
        for expected, last in (("EOF::NAME", "EOF::NAME::v003"), ("NAME_EOF", "NAME_EOF_v003")):
            with self.subTest(expected=expected):
                (problem,) = self.run_check({"a.md": doc("v003", expected, last)})
                self.assertIn(f"a.md -> eof-mismatch (expected_eof {expected}, last line {last})", problem)
                self.assertIn(cdv.GUIDANCE, problem)

    def test_versionless_marker_never_reports_version_mismatch(self):
        # Bumping "version:" alone is fine: the EOF marker carries no version to disagree with.
        self.assertEqual(cdv.doc_problems(doc("v009", "EOF::NAME", "EOF::NAME")), [])
        self.assertEqual(cdv.version_token("EOF::NAME"), "")
        self.assertEqual(cdv.version_token("EOF::NAME::v003"), "v003")
        self.assertEqual(cdv.version_token("NAME_EOF_v0.1.0"), "v0.1.0")

    def test_legacy_versioned_markers_still_fail_as_before(self):
        cases = {
            "version-mismatch": (doc("v006", "EOF::ARK_A::v005", "EOF::ARK_A::v005"), "version-mismatch (version v006, expected_eof v005)"),
            "eof-mismatch": (doc("v006", "EOF::ARK_A::v006", "EOF::ARK_A::v005"), "eof-mismatch (expected_eof EOF::ARK_A::v006, last line EOF::ARK_A::v005)"),
            "eof-missing": (doc("v001", "B_EOF_v001", "prose"), "eof-missing (expected_eof B_EOF_v001)"),
            "end-mismatch": (doc("v002", "END::C::v002", "END::C::v001"), "eof-mismatch (expected_eof END::C::v002, last line END::C::v001)"),
        }
        for kind, (text, key) in cases.items():
            with self.subTest(kind=kind):
                (problem,) = self.run_check({"a.md": text})
                self.assertTrue(problem.startswith(f"a.md -> {key}"), problem)
                self.assertIn("say the same version", problem)
                self.assertIn(cdv.GUIDANCE, problem)

    def test_existing_baseline_lines_still_match_their_problems(self):
        baseline = Path(__file__).resolve().parents[1] / "doc-versions-baseline.txt"
        lines = [l for l in baseline.read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
        self.assertTrue(lines)
        for line in lines:
            path, problem = line.split(" -> ", 1)
            m = problem.split("(version ", 1)[1]
            version, token = m.rstrip(")").split(", expected_eof ")
            with self.subTest(line=line):
                self.assertTrue(problem.startswith("version-mismatch"), problem)
                found = cdv.doc_problems(doc(version, f"EOF::X::{token}", f"EOF::X::{token}"))
                self.assertEqual(found, [problem])


if __name__ == "__main__":
    unittest.main()
