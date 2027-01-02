import unittest

from ark_harness.contracts import TreeEntry, repo_path


class RepoPathTests(unittest.TestCase):
    def assert_rejected(self, value):
        with self.assertRaises(ValueError) as caught:
            repo_path(value)
        self.assertEqual(str(caught.exception), "path must be a canonical relative POSIX path")

    def test_empty_dot_and_parent_components(self):
        for value in ("", "/", "//", "/a", "//a/b", "a//b", "a///b", "a/", "a//",
                      ".", "./a", "a/./b", "a/.", "..", "../a", "a/../b", "a/.."):
            with self.subTest(value=value):
                self.assert_rejected(value)

    def test_backslash_and_ascii_controls_anywhere(self):
        for code in (*range(32), ord("\\"), 127):
            char = chr(code)
            for value in (char + "x", "a/b" + char + "c", "x" + char):
                with self.subTest(value=value):
                    self.assert_rejected(value)

    def test_valid_names_are_returned_unchanged(self):
        for value in ("a", ".hidden", "...", "a/.b/..c/d.", "a b/ ", "資料/原本.md",
                      "a\u0080b", "a\u2028b", "a\uff0fb", "C:/file", "a/%2e%2e/b"):
            with self.subTest(value=value):
                self.assertIs(repo_path(value), value)

    def test_preserves_subclass_and_non_string_behavior(self):
        class CustomPath(str):
            def startswith(self, prefix):
                return self == "reserved" or super().startswith(prefix)

        path = CustomPath("ok")
        self.assertIs(repo_path(path), path)
        self.assert_rejected(CustomPath("reserved"))
        self.assert_rejected(None)
        with self.assertRaises(AttributeError):
            repo_path(1)
        with self.assertRaises(TypeError):
            repo_path(b"file")

    def test_tree_entry_preserves_field_error(self):
        with self.assertRaises(ValueError) as caught:
            TreeEntry(path="bad/../path", mode="100644", type="blob", sha="a" * 40)
        self.assertEqual(str(caught.exception), "TreeEntry.path: path must be a canonical relative POSIX path")
