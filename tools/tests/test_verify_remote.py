import hashlib
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import verify_remote as vr

COMMIT = "1" * 40


def blob(text):
    data = text.encode()
    oid = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
    return dict(oid=oid, byteSize=len(data), text=text, isTruncated=False)


class ReadbackTests(unittest.TestCase):
    def setUp(self):
        self.remote = {"ref": {"target": {"oid": COMMIT}}, "f0": blob("日本語\r\n"), "f1": blob("")}
        self.expected = {"a.md": self.remote["f0"]["oid"], "b": self.remote["f1"]["oid"]}

    def test_one_query_uses_variables_and_checks_branch(self):
        paths = ['a"日本語.md', 'empty']
        with patch("subprocess.check_output", return_value=b'{"data":{"repository":{"ok":true}}}') as call:
            vr.fetch(COMMIT, paths, "topic/test")
        call.assert_called_once()
        body = json.loads(call.call_args.kwargs["input"])
        self.assertEqual(body["variables"], {"p0": COMMIT + ":" + paths[0], "p1": COMMIT + ":empty",
                                              "branch": "refs/heads/topic/test"})
        self.assertNotIn("日本語", body["query"])
        vr.verify(COMMIT, self.expected, self.remote, "main")

    def test_partial_errors_fail(self):
        with patch("subprocess.check_output", return_value=b'{"errors":[{}],"data":{"repository":{"f0":{}}}}'):
            with self.assertRaises(ValueError):
                vr.fetch(COMMIT, ["a.md"], None)

    def test_missing_moved_or_invalid(self):
        for change in ({"ref": None}, {"ref": {"target": {"oid": "2" * 40}}}, {"f1": None},
                       {"f1": self.remote["f0"]}, {"f0": blob("other")}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                vr.verify(COMMIT, self.expected, self.remote | change, "main")
        for change in (dict(isTruncated=True), dict(text=None), dict(text="日本語\n"),
                       dict(oid="0" * 40), dict(byteSize=0)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                vr.verify(COMMIT, self.expected, self.remote | {"f0": self.remote["f0"] | change}, None)

    def test_refuse_lfs_pointer(self):
        pointer = blob("version https://git-lfs.github.com/spec/v1\n")
        with self.assertRaisesRegex(ValueError, "LFS"):
            vr.verify(COMMIT, {"file": pointer["oid"]}, {"f0": pointer}, None)

    def test_path_must_be_exact_regular_file(self):
        with patch("subprocess.check_output", side_effect=[b"commit\n", b"120000 blob abc\tlink\0"]):
            with self.assertRaises(ValueError):
                vr.local_blobs(COMMIT, ["link"])
        for ref, paths in [("main", ["a"]), (COMMIT, ["a", "a"]), (COMMIT, [])]:
            with self.assertRaises(ValueError):
                vr.local_blobs(ref, paths)
