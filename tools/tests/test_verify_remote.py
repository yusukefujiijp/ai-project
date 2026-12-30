import hashlib
import io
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

    def test_byte_size_requires_a_nonnegative_integer(self):
        for text, invalid_sizes in (("", [False, 0.0, -1, None]), ("x", [True, 1.0, "1"])):
            file = blob(text)
            expected = {"file": file["oid"]}
            vr.verify(COMMIT, expected, {"f0": file}, None)
            for size in invalid_sizes:
                with self.subTest(text=text, size=size), self.assertRaisesRegex(ValueError, "byteSize"):
                    vr.verify(COMMIT, expected, {"f0": file | {"byteSize": size}}, None)

    def test_malformed_response_is_unverified(self):
        argv = ["verify_remote.py", COMMIT, "a.md", "b", "--branch", "main"]
        responses = [
            ["invalid"], {"data": "invalid"}, {"data": {"repository": [1]}},
            {"data": {"repository": self.remote | {"ref": True}}},
            {"data": {"repository": self.remote | {"ref": {"target": "invalid"}}}},
            {"data": {"repository": self.remote | {"f0": [1]}}},
        ]
        for response in responses:
            with (
                self.subTest(response=response),
                patch.object(sys, "argv", argv),
                patch.object(vr, "local_blobs", return_value=self.expected),
                patch("subprocess.check_output", return_value=json.dumps(response).encode()),
                patch("sys.stderr", new_callable=io.StringIO) as err,
                patch("sys.stdout", new_callable=io.StringIO) as out,
            ):
                self.assertEqual(vr.main(), 1)
                self.assertTrue(err.getvalue().startswith("unverified: "))
                self.assertEqual(out.getvalue(), "")

    def test_missing_moved_or_invalid(self):
        with self.assertRaises(ValueError):
            vr.verify(COMMIT, self.expected, [], None)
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
