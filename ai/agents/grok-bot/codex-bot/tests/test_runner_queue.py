"""Queue tests for runner.py. codex, gh and the GitHub remote are fakes; nothing leaves the temp dir."""
import fcntl, json, os, shutil, subprocess, sys, tempfile, time, unittest
from pathlib import Path

RUNNER_SRC = Path(__file__).resolve().parents[1] / "runner.py"

FAKE_CODEX = r'''#!/usr/bin/env python3
import json, os, sys, time
from pathlib import Path
args = sys.argv[1:]
out = args[args.index("-o") + 1]
cwd = args[args.index("-C") + 1]
prompt = sys.stdin.read()
log = Path(os.environ["FAKE_CODEX_LOG"])
with log.open("a") as f:
    f.write(json.dumps({"cwd": cwd, "prompt": prompt}) + "\n")
hold = log.with_suffix(".hold")
if hold.exists():
    log.with_suffix(".ready").touch()
    deadline = time.monotonic() + 30
    while hold.exists():
        if time.monotonic() >= deadline:
            sys.exit("fake codex timed out waiting for the queue test")
        time.sleep(0.01)
if "--output-schema" in args:
    name = "job-" + str(int(time.time() * 1000) % 100000) + "-" + str(os.getpid())
    (Path(cwd) / (name + ".md")).write_text("fake change\n")
    res = {"title": "偽の修正 " + name, "location": name, "mismatch": "m", "fix": "f", "blind_spot": "b",
           "base_sha": "x", "summary": "s"}
else:
    res = {"candidates": []}
open(out, "w").write(json.dumps(res, ensure_ascii=False))
'''

FAKE_GH = r'''#!/usr/bin/env python3
import json, os, sys
args = sys.argv[1:]
state = os.environ["FAKE_GH_STATE"]
db = json.load(open(state)) if os.path.exists(state) else {"prs": [], "next": 1}
if args[:2] == ["pr", "list"]:
    print(json.dumps([{k: p[k] for k in ("number", "title", "url", "headRefName", "headRefOid", "isDraft")} for p in db["prs"]]))
elif args[:2] == ["pr", "create"]:
    assert "--draft" in args, "not draft"
    head = args[args.index("--head") + 1]
    n = db["next"]; db["next"] += 1
    sha = subprocess_sha(head)
    db["prs"].append({"number": n, "title": args[args.index("--title") + 1], "url": f"https://example.invalid/pull/{n}",
                      "headRefName": head, "headRefOid": sha, "isDraft": True})
    json.dump(db, open(state, "w"))
    subprocess.run(["git", "--git-dir", os.environ["FAKE_REMOTE"], "update-ref", f"refs/pull/{n}/head", sha], check=True)
    print(f"https://example.invalid/pull/{n}")
elif args[:2] == ["pr", "view"]:
    key = args[2]
    for p in db["prs"]:
        if key in (p["url"], str(p["number"])):
            print(json.dumps({"isDraft": True, "headRefOid": p["headRefOid"], "baseRefName": "main", "state": "OPEN"}))
            break
    else:
        sys.exit("no such pr")
else:
    sys.exit("fake gh: refused " + " ".join(args[:2]))
'''


class QueueTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="cb14q-"))
        self.root = self.tmp / "bot"
        self.root.mkdir()
        shutil.copy(RUNNER_SRC, self.root / "runner.py")
        self.bin = self.tmp / "bin"
        self.bin.mkdir()
        (self.bin / "codex").write_text(FAKE_CODEX)
        helper = ('#!/usr/bin/env python3\nimport subprocess\n'
                  'def subprocess_sha(head):\n'
                  '    return subprocess.run(["git", "--git-dir", os.environ["FAKE_REMOTE"], "rev-parse", "refs/heads/" + head], capture_output=True, text=True).stdout.strip()\n')
        gh = helper + FAKE_GH.split("\n", 1)[1]
        (self.bin / "gh").write_text(gh)
        for f in ("codex", "gh"):
            (self.bin / f).chmod(0o755)
        # seed repo -> bare remote
        seed = self.tmp / "seed"
        seed.mkdir()
        self.git(seed, "init", "-q", "-b", "main")
        (seed / "README.md").write_text("# seed\n")
        (seed / "tools").mkdir()
        (seed / "tools" / "check_ok.py").write_text("print('ok')\n")
        self.git(seed, "add", "-A")
        self.git(seed, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "seed")
        self.remote = self.tmp / "remote.git"
        subprocess.run(["git", "clone", "-q", "--bare", str(seed), str(self.remote)], check=True)
        self.home = self.tmp / "home"
        sess = self.home / ".codex" / "sessions"
        sess.mkdir(parents=True)
        self.set_usage(5)
        self.env = dict(os.environ)
        self.env.update({
            "HOME": str(self.home),
            "PATH": f"{self.bin}:{os.environ['PATH']}",
            "CODEX_BOT_CODEX": str(self.bin / "codex"),
            "CODEX_BOT_REMOTE": str(self.remote),
            "FAKE_REMOTE": str(self.remote),
            "FAKE_GH_STATE": str(self.tmp / "gh.json"),
            "FAKE_CODEX_LOG": str(self.tmp / "codex.log"),
            "GH_TOKEN": "fake",
            "PYTHONDONTWRITEBYTECODE": "1",
        })
        self.procs = []

    def tearDown(self):
        for p in self.procs:
            if p.poll() is None:
                p.terminate()
                try:
                    p.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    p.kill()
                    p.wait(timeout=5)
            p.stdout.close()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def git(self, cwd, *args):
        subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True)

    def set_usage(self, pct):
        line = {"timestamp": "2026-12-30T00:00:00Z", "payload": {"rate_limits": {"primary": {
            "used_percent": pct, "resets_at": int(time.time()) + 86400 * 3, "window_minutes": 10080}}}}
        (self.home / ".codex" / "sessions" / "s.jsonl").write_text(json.dumps(line) + "\n")

    def jobs(self, name):
        p = self.tmp / f"{name}.json"
        p.write_text(json.dumps([{"slug": name, "title": name, "prompt": f"prompt {name}"}]))
        return str(p)

    def runner(self, *args, background=False):
        cmd = [sys.executable, str(self.root / "runner.py"), *args]
        if background:
            p = subprocess.Popen(cmd, env=self.env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            self.procs.append(p)
            return p
        return subprocess.run(cmd, env=self.env, capture_output=True, text=True, timeout=180)

    def hold_lock(self):
        (self.root / "state").mkdir(exist_ok=True)
        f = open(self.root / "state" / "runner.lock", "a+")
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return f

    def q(self, sub):
        d = self.root / "state" / "queue" / sub
        return sorted(p.name for p in d.glob("*.json")) if d.exists() else []

    def wait_for_codex(self, runner, timeout=30):
        deadline = time.monotonic() + timeout
        while not (self.tmp / "codex.ready").exists():
            if runner.poll() is not None:
                out, _ = runner.communicate(timeout=5)
                self.fail(f"runner exited before fake codex started ({runner.returncode}): {out}")
            if time.monotonic() >= deadline:
                self.fail("timed out waiting for fake codex to start")
            time.sleep(0.01)

    def remote_branches(self):
        out = subprocess.run(["git", "--git-dir", str(self.remote), "for-each-ref", "--format=%(refname:short)", "refs/heads/"],
                             capture_output=True, text=True).stdout.split()
        return [b for b in out if b != "main"]

    def test_busy_invocation_is_queued_and_exit_zero(self):
        lock = self.hold_lock()
        try:
            r = self.runner("--mode", "fix", "--jobs", self.jobs("alpha"), "--label", "alpha")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertRegex(r.stdout.strip().splitlines()[-1], r"^queued \S+ label=alpha ahead=0$")
            pend = self.q("pending")
            self.assertEqual(len(pend), 1)
            req = json.loads((self.root / "state" / "queue" / "pending" / pend[0]).read_text())
            self.assertEqual(req["label"], "alpha")
            self.assertIn("queued_at", req)
            self.assertEqual(req["args"]["jobs"], str(Path(self.jobs("alpha")).resolve()))
            self.assertEqual(req["jobs_data"][0]["slug"], "alpha")
        finally:
            lock.close()
        self.assertEqual(self.remote_branches(), [])

    def test_queue_drains_in_fifo_after_current_run(self):
        # Keep the first job inside fake codex until both requests are pending.
        hold = self.tmp / "codex.hold"
        hold.touch()
        try:
            first = self.runner("--mode", "fix", "--jobs", self.jobs("first"), "--label", "first", background=True)
            self.wait_for_codex(first)
            with (self.root / "state" / "runner.lock").open("r+") as lock:
                with self.assertRaises(BlockingIOError):
                    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            for name in ("second", "third"):
                r = self.runner("--mode", "fix", "--jobs", self.jobs(name), "--label", name)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertIn("queued", r.stdout)
            self.assertEqual(len(self.q("pending")), 2)
        finally:
            hold.unlink()
        out, _ = first.communicate(timeout=180)
        self.assertEqual(first.returncode, 0, out)
        self.assertEqual(self.q("pending"), [])
        done = self.q("done")
        self.assertEqual(len(done), 2, done)
        got = [json.loads((self.root / "state" / "queue" / "done" / n).read_text())["label"] for n in done]
        self.assertEqual(got, ["second", "third"])
        # Sorted done filenames alone cannot tell us the execution order.
        calls = (self.tmp / "codex.log").read_text().splitlines()
        self.assertEqual(len(calls), 3)
        for call, name in zip(calls, ("first", "second", "third")):
            self.assertIn(f"prompt {name}", json.loads(call)["prompt"].splitlines())
        self.assertEqual(len(self.remote_branches()), 3)
        prs = json.loads((self.tmp / "gh.json").read_text())["prs"]
        self.assertEqual(len(prs), 3)
        self.assertTrue(all(p["isDraft"] for p in prs))

    def test_running_leftover_is_not_run_again(self):
        lock = self.hold_lock()
        try:
            r = self.runner("--jobs", self.jobs("crash"), "--label", "crash")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        finally:
            lock.close()
        pend = self.q("pending")
        self.assertEqual(len(pend), 1)
        qd = self.root / "state" / "queue"
        (qd / "running").mkdir(exist_ok=True)
        os.replace(qd / "pending" / pend[0], qd / "running" / pend[0])
        r = self.runner("--jobs", self.jobs("later"), "--label", "later")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(self.q("interrupted"), pend)
        self.assertEqual(self.q("running"), [])
        branches = self.remote_branches()
        self.assertEqual(len(branches), 1, branches)
        self.assertTrue(any("later" in b for b in branches), branches)

    def test_brake_leaves_queue(self):
        self.set_usage(95)
        lock = self.hold_lock()
        try:
            r = self.runner("--jobs", self.jobs("held"), "--label", "held")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        finally:
            lock.close()
        r = self.runner("--jobs", self.jobs("brake"), "--label", "brake")
        self.assertEqual(len(self.q("pending")), 2, r.stdout + r.stderr)
        self.assertEqual(self.q("done"), [])
        self.assertEqual(self.remote_branches(), [])

    def test_append_hook_without_module_errors_cleanly(self):
        r = self.runner("--append-pr", "12", "--expect-head", "abc1234")
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        self.assertIn("append_mode.py がありません", r.stdout + r.stderr)
        r = self.runner("--append-pr", "12")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("--expect-head", r.stdout + r.stderr)

    def test_enqueue_flag_goes_behind_older_requests(self):
        lock = self.hold_lock()
        try:
            self.runner("--jobs", self.jobs("old"), "--label", "old")
        finally:
            lock.close()
        # idle, but an older request is waiting: --enqueue must not jump ahead, and both run in order
        r = self.runner("--enqueue", "--jobs", self.jobs("new"), "--label", "new")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        done = self.q("done")
        got = [json.loads((self.root / "state" / "queue" / "done" / n).read_text())["label"] for n in done]
        self.assertEqual(got, ["old", "new"])


if __name__ == "__main__":
    unittest.main()
