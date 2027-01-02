"""Append-mode tests. git runs for real against a local bare remote; gh and codex are fakes."""
import argparse, importlib.util, json, os, re, shutil, subprocess, sys, tempfile, unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parents[1]
JST = timezone(timedelta(hours=9))

FAKE_GH = r'''#!/usr/bin/env python3
import json, os, sys
args = sys.argv[1:]
db = json.load(open(os.environ["FAKE_GH_STATE"]))
if args[:2] != ["pr", "view"]:
    sys.exit("fake gh: refused")
key = args[2]
for p in db["prs"]:
    if str(p["number"]) == key:
        # simulate someone pushing after the first read
        n = db.get("views", {}).get(key, 0) + 1
        db.setdefault("views", {})[key] = n
        if db.get("move_after") and n > db["move_after"]:
            p["headRefOid"] = db["moved_to"]
        json.dump(db, open(os.environ["FAKE_GH_STATE"], "w"))
        print(json.dumps(p))
        break
else:
    sys.exit("no such pr")
'''

FAKE_CODEX = r'''#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
args = sys.argv[1:]
cwd = Path(args[args.index("-C") + 1])
out = Path(args[args.index("-o") + 1])
sys.stdin.read()
target = os.environ.get("FAKE_CODEX_FILE", "note.md")
p = cwd / target
p.write_text((p.read_text() if p.exists() else "") + "append\n")
(cwd / "__pycache__").mkdir()
(cwd / "__pycache__" / "generated.pyc").touch()
out.write_text(json.dumps({"title": "追記テスト", "location": target, "mismatch": "m", "fix": "f",
                           "blind_spot": "b", "base_sha": "x", "summary": "s"}, ensure_ascii=False))
'''


class FakeRunner:
    """Small stand-in for runner.py with the helpers append_mode uses."""
    SLUG = "yusukefujiijp/ai-project"
    SECRET_RE = re.compile(r"(gh[pousr]_[A-Za-z0-9]{30,})")
    GUARD = "guard"
    FIX_SCHEMA = None

    class Runner:
        @staticmethod
        def parse(text):
            try:
                return json.loads(text)
            except ValueError:
                return {}

    def __init__(self, root, remote, codex):
        self.ROOT = root
        self.REPO = root / "repo"
        self.STATE = root / "state"
        self.RUNS = root / "runs"
        self.WORKTREES = root / "worktrees"
        self.remote = remote
        self.codex_bin = codex
        self.other_paths = []
        for d in (self.STATE, self.RUNS, self.WORKTREES):
            d.mkdir(parents=True, exist_ok=True)

    def now(self):
        return datetime.now(JST)

    def run(self, cmd, cwd=None, check=True, timeout=300, env=None, inp=None):
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, env=env,
                           stdin=subprocess.DEVNULL)
        if check and p.returncode != 0:
            raise RuntimeError(f"{cmd[:4]} failed: {p.stderr[-500:]}")
        return p

    def git(self, *args, cwd=None, check=True, timeout=300):
        return self.run(["git", "-c", "user.name=yusukefujiijp",
                         "-c", "user.email=108225412+yusukefujiijp@users.noreply.github.com",
                         "-c", "commit.gpgsign=false", *args], cwd=cwd or self.REPO, check=check)

    def gout(self, *args, cwd=None):
        return self.git(*args, cwd=cwd).stdout.strip()

    def ensure_repo(self):
        if not (self.REPO / ".git").exists():
            self.run(["git", "clone", "-q", str(self.remote), str(self.REPO)])
        self.git("fetch", "-q", "origin", "+refs/heads/*:refs/remotes/origin/*")
        return self.gout("rev-parse", "origin/main")

    def usage(self):
        return {"used_percent": 1}

    def quota_stop(self, u, start=None):
        return None

    def codex(self, cwd, prompt, outdir, sandbox, effort, timeout, schema=None):
        outdir.mkdir(parents=True, exist_ok=True)
        p = subprocess.run([str(self.codex_bin), "exec", "-C", str(cwd), "-o", str(outdir / "last.md")],
                           input=prompt, capture_output=True, text=True)
        text = (outdir / "last.md").read_text() if (outdir / "last.md").exists() else ""
        return {"ok": p.returncode == 0 and bool(text), "text": text, "tokens": None, "seconds": 0,
                "error": None if p.returncode == 0 else p.stderr}

    def open_prs(self):
        return [{"number": 99, "paths": list(self.other_paths)}] if self.other_paths else []

    def frozen_paths(self, prs):
        return set()

    def run_checks(self, wt, paths):
        return [{"cmd": "true", "ok": True}]


def load_append():
    spec = importlib.util.spec_from_file_location("append_mode", HERE / "append_mode.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class PycacheTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.wt = Path(tmp.name) / "worktree"
        self.wt.mkdir()
        self.clean = load_append()._remove_pycache

    def test_removes_only_cache_directories(self):
        cache = self.wt / ".hidden/pkg/__pycache__"
        (cache / "nested/__pycache__").mkdir(parents=True)
        (cache / "generated.pyc").touch()
        similar = self.wt / "__pycache__.bak"
        similar.mkdir()
        same_name = self.wt / "__pycache__"
        same_name.write_text("keep")
        self.clean(self.wt)
        self.assertFalse(cache.exists())
        self.assertTrue(similar.is_dir())
        self.assertEqual(same_name.read_text(), "keep")

    def test_leaves_directory_links_and_their_targets_alone(self):
        outside = self.wt.parent / "outside"
        cache = outside / "__pycache__"
        cache.mkdir(parents=True)
        marker = cache / "keep.pyc"
        marker.touch()
        for name in ("link", "__pycache__"):
            (self.wt / name).symlink_to(outside, target_is_directory=True)
        self.clean(self.wt)
        self.clean(self.wt / "link")
        self.assertTrue(marker.is_file())
        for name in ("link", "__pycache__"):
            self.assertTrue((self.wt / name).is_symlink())

    def test_continues_after_scan_error_and_incomplete_removal(self):
        blocked = self.wt / "blocked"
        (blocked / "__pycache__").mkdir(parents=True)
        outer = self.wt / "__pycache__"
        nested = outer / "pkg/__pycache__"
        nested.mkdir(parents=True)
        sibling = self.wt / "other/__pycache__"
        sibling.mkdir(parents=True)
        scandir, rmtree = os.scandir, shutil.rmtree

        def scan(path):
            if path == str(blocked):
                raise PermissionError
            if path in (str(nested), str(sibling)):
                self.assertTrue(os.path.exists(path), "walk must skip a removed cache")
            return scandir(path)

        def remove(path, *, ignore_errors):
            self.assertTrue(ignore_errors)
            if path != outer:
                rmtree(path)

        with patch.object(os, "scandir", scan), patch.object(shutil, "rmtree", remove):
            self.clean(self.wt)
        self.assertTrue((blocked / "__pycache__").is_dir())
        self.assertTrue(outer.is_dir())
        self.assertFalse(nested.exists())
        self.assertFalse(sibling.exists())


class AppendTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="cb14a-"))
        self.bin = self.tmp / "bin"
        self.bin.mkdir()
        (self.bin / "gh").write_text(FAKE_GH)
        (self.bin / "codex").write_text(FAKE_CODEX)
        for f in ("gh", "codex"):
            (self.bin / f).chmod(0o755)
        seed = self.tmp / "seed"
        seed.mkdir()
        self.g(seed, "init", "-q", "-b", "main")
        (seed / "README.md").write_text("seed\n")
        self.g(seed, "add", "-A")
        self.g(seed, "commit", "-q", "-m", "seed")
        self.g(seed, "checkout", "-q", "-b", "codex/20261230-target")
        (seed / "note.md").write_text("one\n")
        self.g(seed, "add", "-A")
        self.g(seed, "commit", "-q", "-m", "draft work")
        self.head = self.g(seed, "rev-parse", "HEAD")
        self.g(seed, "checkout", "-q", "main")
        self.remote = self.tmp / "remote.git"
        subprocess.run(["git", "clone", "-q", "--bare", str(seed), str(self.remote)], check=True)
        self.state = self.tmp / "gh.json"
        self.write_pr()
        self.env_saved = dict(os.environ)
        os.environ.update(PATH=f"{self.bin}:{os.environ['PATH']}", FAKE_GH_STATE=str(self.state), GH_TOKEN="fake")
        self.runner = FakeRunner(self.tmp / "bot", self.remote, self.bin / "codex")
        self.jobs = self.tmp / "jobs.json"
        self.jobs.write_text(json.dumps([{"slug": "append", "title": "追記", "prompt": "note.md に1行足す"}]))
        self.mod = load_append()

    def tearDown(self):
        os.environ.clear()
        os.environ.update(self.env_saved)
        shutil.rmtree(self.tmp, ignore_errors=True)

    def g(self, cwd, *args):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=cwd,
                              check=True, capture_output=True, text=True).stdout.strip()

    def write_pr(self, **over):
        pr = {"number": 7, "state": "OPEN", "isDraft": True, "headRefName": "codex/20261230-target",
              "headRefOid": self.head, "isCrossRepository": False,
              "headRepository": {"name": "ai-project"}, "headRepositoryOwner": {"login": "yusukefujiijp"},
              "baseRefName": "main"}
        pr.update(over)
        old = json.loads(self.state.read_text()) if self.state.exists() else {}
        old["prs"] = [pr]
        old["views"] = {}
        self.state.write_text(json.dumps(old))

    def args(self, expect=None, **kw):
        a = argparse.Namespace(append_pr=7, expect_head=expect or self.head, jobs=str(self.jobs),
                               effort="low", job_timeout=60, dry_run=False)
        for k, v in kw.items():
            setattr(a, k, v)
        return a

    def remote_sha(self, branch):
        return subprocess.run(["git", "--git-dir", str(self.remote), "rev-parse", f"refs/heads/{branch}"],
                              capture_output=True, text=True).stdout.strip()

    def count(self, branch):
        return int(subprocess.run(["git", "--git-dir", str(self.remote), "rev-list", "--count", f"refs/heads/{branch}"],
                                  capture_output=True, text=True).stdout.strip())

    def test_appends_one_commit_fast_forward(self):
        before = self.count("codex/20261230-target")
        res = self.mod.run(self.args(expect=self.head[:7]), self.runner)
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["status"], "appended")
        self.assertEqual(res["files"], ["note.md"])
        self.assertEqual(self.count("codex/20261230-target"), before + 1)
        new = self.remote_sha("codex/20261230-target")
        self.assertEqual(new, res["commit"])
        parent = subprocess.run(["git", "--git-dir", str(self.remote), "rev-parse", f"{new}^"],
                                capture_output=True, text=True).stdout.strip()
        self.assertEqual(parent, self.head)
        self.assertEqual(self.remote_sha("main"), self.g(self.tmp / "seed", "rev-parse", "main"))

    def test_refuses_non_draft(self):
        self.write_pr(isDraft=False)
        res = self.mod.run(self.args(), self.runner)
        self.assertFalse(res["ok"])
        self.assertIn("下書きではない", res["error"])
        self.assertEqual(self.remote_sha("codex/20261230-target"), self.head)

    def test_refuses_non_codex_branch(self):
        self.write_pr(headRefName="crew/other")
        res = self.mod.run(self.args(), self.runner)
        self.assertFalse(res["ok"])
        self.assertIn("codex/", res["error"])

    def test_refuses_fork(self):
        self.write_pr(isCrossRepository=True, headRepositoryOwner={"login": "someone"})
        res = self.mod.run(self.args(), self.runner)
        self.assertFalse(res["ok"])
        self.assertIn("fork", res["error"])
        self.assertEqual(self.remote_sha("codex/20261230-target"), self.head)

    def test_refuses_moved_head(self):
        res = self.mod.run(self.args(expect="0" * 40), self.runner)
        self.assertFalse(res["ok"])
        self.assertIn("動いている", res["error"])
        self.assertEqual(self.remote_sha("codex/20261230-target"), self.head)

    def test_refuses_if_head_moves_before_push(self):
        db = json.loads(self.state.read_text())
        db["move_after"] = 1
        db["moved_to"] = "f" * 40
        self.state.write_text(json.dumps(db))
        res = self.mod.run(self.args(), self.runner)
        self.assertFalse(res["ok"], res)
        self.assertEqual(self.remote_sha("codex/20261230-target"), self.head)

    def test_refuses_closed(self):
        self.write_pr(state="MERGED")
        res = self.mod.run(self.args(), self.runner)
        self.assertFalse(res["ok"])
        self.assertIn("open ではない", res["error"])

    def test_refuses_file_touched_by_other_open_pr(self):
        self.runner.other_paths = ["note.md"]
        res = self.mod.run(self.args(), self.runner)
        self.assertFalse(res["ok"])
        self.assertIn("ほかの PR", res["error"])
        self.assertEqual(self.remote_sha("codex/20261230-target"), self.head)

    def test_push_hook_refuses_other_refs_and_moved_remote(self):
        hooks_runner = self.runner
        self.runner.ensure_repo()
        with self.assertRaises(self.mod.Refused):
            self.mod.push_fast_forward(hooks_runner, "main", self.head, self.head)
        # remote no longer at old sha: hook refuses, branch unchanged
        self.g(self.runner.REPO, "checkout", "-q", "--detach", self.head)
        (self.runner.REPO / "x.md").write_text("x\n")
        self.g(self.runner.REPO, "add", "-A")
        self.g(self.runner.REPO, "commit", "-q", "-m", "x")
        new = self.g(self.runner.REPO, "rev-parse", "HEAD")
        with self.assertRaises(self.mod.Refused):
            self.mod.push_fast_forward(hooks_runner, "codex/20261230-target", new, "1" * 40)
        self.assertEqual(self.remote_sha("codex/20261230-target"), self.head)


if __name__ == "__main__":
    unittest.main()
