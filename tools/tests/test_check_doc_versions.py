import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_doc_versions as cdv  # noqa: E402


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


def doc(version: str, expected: str, last: str) -> str:
    return f'---\nversion: "{version}"\nexpected_eof: "{expected}"\n---\n\nbody\n\n{last}\n\n'


class DocVersions(unittest.TestCase):
    def test_only_tracked_documents_are_checked(self):
        with repo({"tracked.md": "EOF::X::v001"}) as tmp:
            root = Path(tmp)
            (root / "draft.md").write_text("EOF::X::v001", encoding="utf-8")
            (problem,) = cdv.check(root, root / "none.txt")
            self.assertIn("tracked.md -> versioned-eof", problem)

    def run_check(self, files, baseline_text="", versioned_text=None):
        with repo(files, use_git=False) as tmp, patch.object(cdv, "tracked_files", return_value=sorted(files)):
            baseline = Path(tmp) / "baseline.txt"
            baseline.write_text(baseline_text, encoding="utf-8")
            versioned = Path(tmp) / "versioned.txt"
            if versioned_text is None:
                # Tests written before the ratchet: list every file so the ratchet stays silent.
                versioned_text = "".join(f"{f}\n" for f in files)
            versioned.write_text(versioned_text, encoding="utf-8")
            return cdv.check(Path(tmp), baseline, versioned)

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
                if kind == "version-mismatch":
                    self.assertIn("--fix", problem)
                    self.assertNotIn("say the same version", problem)
                else:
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


# One-way ratchet: tools/versioned-eof-baseline.txt lists the files that still carry a versioned EOF.

HEADER = "# shrink-only\n"


class VersionedEofRatchet(unittest.TestCase):
    def run_check(self, files, versioned_text):
        with repo(files, use_git=False) as tmp, patch.object(cdv, "tracked_files", return_value=sorted(files)):
            versioned = Path(tmp) / "versioned.txt"
            versioned.write_text(versioned_text, encoding="utf-8")
            return cdv.check(Path(tmp), Path(tmp) / "none.txt", versioned)

    def test_new_file_with_versioned_expected_eof_fails(self):
        (problem,) = self.run_check({"new.md": doc("v001", "EOF::NEW::v001", "EOF::NEW::v001")}, HEADER)
        self.assertTrue(problem.startswith("new.md -> versioned-eof (EOF::NEW::v001)"), problem)
        self.assertIn("versionless EOF::NAME", problem)
        self.assertIn("python3 tools/check_doc_versions.py --fix <file>", problem)

    def test_new_file_with_trailing_only_versioned_eof_fails(self):
        cases = {
            "a.md": "---\nversion: v001\n---\nbody\nEOF::A::v001\n",
            "b.md": "---\nversion: v001\n---\nbody\nEND::B::v001\n",
            "c.md": "body\nC_EOF_v001-candidate\n",
            "d.md": "---\nversion: v001\n---\nbody\n<!-- D_EOF_v001-candidate -->\n",
        }
        for name, text in cases.items():
            with self.subTest(name=name):
                (problem,) = self.run_check({name: text}, HEADER)
                self.assertTrue(problem.startswith(f"{name} -> versioned-eof ("), problem)

    def test_listed_baseline_file_passes(self):
        files = {
            "a.md": doc("v001", "EOF::A::v001", "EOF::A::v001"),
            "b.md": "---\nversion: v002\n---\nbody\nEOF::B::v002\n",
        }
        self.assertEqual(self.run_check(files, HEADER + "a.md\nb.md\n"), [])

    def test_migrated_or_deleted_file_still_in_baseline_does_not_fail(self):
        files = {
            "a.md": doc("v002", "EOF::A", "EOF::A"),
            "b.md": "---\nversion: v002\n---\nbody\nEOF::B\n",
        }
        self.assertEqual(self.run_check(files, HEADER + "a.md\nb.md\ngone.md\n"), [])

    def test_migrated_file_cannot_go_back_once_pruned(self):
        files = {"a.md": doc("v002", "EOF::A::v002", "EOF::A::v002")}
        (problem,) = self.run_check(files, HEADER)
        self.assertIn("a.md -> versioned-eof", problem)

    def test_versionless_files_and_frozen_directories_pass_unlisted(self):
        files = {
            "a.md": doc("v001", "EOF::A", "EOF::A"),
            "b.md": "no front matter\nplain last line\n",
            "c.md": "body\nEOF::X_HTML_THUMBNAIL_DESIGN\n",
            "__archives/x.md": doc("v001", "EOF::X::v001", "EOF::X::v001"),
            "ark-project/y.md": "body\nEOF::Y::v001\n",
        }
        self.assertEqual(self.run_check(files, HEADER), [])

    def test_date_segment_in_name_is_not_a_version(self):
        text = doc("v001", "EOF::CLEANUP::20261003::v001", "EOF::CLEANUP::20261003::v001")
        self.assertEqual(cdv.versioned_eof(text), "EOF::CLEANUP::20261003::v001")
        fixed = doc("v001", "EOF::CLEANUP::20261003", "EOF::CLEANUP::20261003")
        self.assertEqual(cdv.versioned_eof(fixed), "")
        self.assertEqual(cdv.doc_problems(fixed), [])

    def test_repository_baseline_covers_every_versioned_eof_on_this_tree(self):
        root = Path(__file__).resolve().parents[2]
        listed = set(cdv.baseline_lines(root / cdv.VERSIONED_BASELINE))
        self.assertTrue(listed)
        self.assertEqual(cdv.check(root, root / "tools/doc-versions-baseline.txt"), [])

    def test_mismatches_do_not_hide_the_versioned_marker(self):
        text = doc("v002", "EOF::A::v001", "EOF::A::v003")
        problems = self.run_check({"a.md": text}, HEADER)
        self.assertEqual(len(problems), 3)
        self.assertIn("eof-mismatch", problems[0])
        self.assertIn("version-mismatch", problems[1])
        self.assertIn("versioned-eof (EOF::A::v001)", problems[2])

    def test_version_mismatch_hint_points_to_fix(self):
        (problem,) = self.run_check({"a.md": doc("v006", "EOF::A::v005", "EOF::A::v005")}, HEADER + "a.md\n")
        self.assertTrue(problem.startswith("a.md -> version-mismatch (version v006, expected_eof v005)"), problem)
        self.assertIn("python3 tools/check_doc_versions.py --fix <file>", problem)


class FixAndPrune(unittest.TestCase):
    def setUp(self):
        self.tmp = repo({
            "quoted.md": doc("v005", "EOF::Q::v005", "EOF::Q::v005"),
            "plain.md": "---\nversion: v002\nexpected_eof: END::P::v002-candidate\n---\nbody\n\nEND::P::v002-candidate\n",
            "under.md": "---\nversion: v001\nexpected_eof: U_EOF_v001\n---\nbody\nU_EOF_v001\n",
            "trail.md": "---\nversion: v002\n---\nbody\nEOF::T::v002\n",
            "html.md": "---\nversion: v001\n---\nbody\n<!-- H_EOF_v001-candidate -->\n\n",
            "date.md": doc("v001", "EOF::D::20261003::v001", "EOF::D::20261003::v001"),
            "clean.md": doc("v003", "EOF::C", "EOF::C"),
            "tools/versioned-eof-baseline.txt": HEADER + "quoted.md\ntrail.md\n",
            "__archives/z.md": doc("v001", "EOF::Z::v001", "EOF::Z::v001"),
            "ark-project/y.md": doc("v001", "EOF::Y::v001", "EOF::Y::v001"),
        })
        self.root = Path(self.tmp.name)
        self.cwd = Path.cwd()

    def tearDown(self):
        self.tmp.cleanup()

    def run_main(self, *args):
        import contextlib, io, os
        os.chdir(self.root)
        try:
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                try:
                    return cdv.main(["--root", str(self.root), *args])
                except SystemExit as e:
                    return e.code
        finally:
            os.chdir(self.cwd)

    def text(self, rel):
        return (self.root / rel).read_text(encoding="utf-8")

    def test_fix_strips_version_from_expected_eof_and_trailing_line(self):
        self.assertEqual(self.run_main("--fix", "quoted.md", "plain.md", "under.md"), 0)
        self.assertEqual(self.text("quoted.md"), doc("v005", "EOF::Q", "EOF::Q"))
        self.assertIn("\nexpected_eof: END::P\n", self.text("plain.md"))
        self.assertTrue(self.text("plain.md").endswith("\nEND::P\n"))
        self.assertIn("expected_eof: U_EOF\n", self.text("under.md"))
        self.assertTrue(self.text("under.md").endswith("U_EOF\n"))

    def test_fix_strips_trailing_only_and_html_comment_forms(self):
        self.assertEqual(self.run_main("--fix", "trail.md", "html.md", "date.md"), 0)
        self.assertTrue(self.text("trail.md").endswith("EOF::T\n"))
        self.assertTrue(self.text("html.md").endswith("<!-- H_EOF -->\n\n"))
        self.assertEqual(self.text("date.md"), doc("v001", "EOF::D::20261003", "EOF::D::20261003"))

    def test_fix_is_idempotent(self):
        names = ["quoted.md", "plain.md", "under.md", "trail.md", "html.md", "date.md", "clean.md"]
        self.run_main("--fix", *names)
        once = {n: self.text(n) for n in names}
        self.run_main("--fix", *names)
        self.assertEqual({n: self.text(n) for n in names}, once)

    def test_fix_does_not_touch_versioned_baseline(self):
        before = self.text("tools/versioned-eof-baseline.txt")
        self.run_main("--fix", "quoted.md")
        self.assertEqual(self.text("tools/versioned-eof-baseline.txt"), before)

    def test_fix_requires_explicit_paths(self):
        self.assertNotEqual(self.run_main("--fix"), 0)
        self.assertEqual(self.text("quoted.md"), doc("v005", "EOF::Q::v005", "EOF::Q::v005"))

    def test_fix_refuses_frozen_paths(self):
        for rel in ("__archives/z.md", "ark-project/y.md"):
            with self.subTest(rel=rel):
                self.assertEqual(self.run_main("--fix", rel), 1)
                self.assertEqual(self.text(rel), doc("v001", "EOF::Z::v001" if "z" in rel else "EOF::Y::v001", "EOF::Z::v001" if "z" in rel else "EOF::Y::v001"))

    def test_prune_baseline_removes_migrated_and_keeps_still_versioned(self):
        baseline = self.root / "tools/versioned-eof-baseline.txt"
        baseline.write_text(HEADER + "clean.md\ngone.md\nquoted.md\ntrail.md\n", encoding="utf-8")
        self.assertEqual(self.run_main("--prune-baseline"), 0)
        self.assertEqual(baseline.read_text(encoding="utf-8"), HEADER + "quoted.md\ntrail.md\n")
        self.run_main("--fix", "quoted.md")
        self.assertEqual(self.run_main("--prune-baseline"), 0)
        self.assertEqual(baseline.read_text(encoding="utf-8"), HEADER + "trail.md\n")


if __name__ == "__main__":
    unittest.main()
