#!/usr/bin/env python3
"""Append mode: add ONE commit, without force-push, to an existing open draft PR on a codex/ branch.

Called by runner.py as `--append-pr <N> --expect-head <sha>` while the runner holds runner.lock.
Refuses when the PR is not an open draft, the head branch does not start with codex/, the head
lives in a fork, the head moved since it was read (expected SHA), or the push would not be a
fast-forward. Never touches main or branches that are not the PR's own codex/ head.
"""
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

SHA_RE = re.compile(r"^[0-9a-f]{7,40}$")
CODEX_BRANCH_RE = re.compile(r"^codex/[A-Za-z0-9][A-Za-z0-9._/-]{0,200}$")
VIEW_FIELDS = ("number,state,isDraft,headRefName,headRefOid,isCrossRepository,"
               "headRepository,headRepositoryOwner,baseRefName")


class Refused(Exception):
    pass


def _gh(runner, *args):
    if tuple(args[:2]) != ("pr", "view"):
        raise Refused(f"append mode only reads PRs, not gh {' '.join(args[:2])}")
    env = dict(os.environ, GH_PROMPT_DISABLED="1", GH_NO_UPDATE_NOTIFIER="1")
    p = runner.run(["gh", *args, "-R", runner.SLUG], cwd=runner.REPO, timeout=120, env=env)
    return p.stdout.strip()


def read_pr(runner, number):
    try:
        return json.loads(_gh(runner, "pr", "view", str(number), "--json", VIEW_FIELDS))
    except (ValueError, RuntimeError) as e:
        raise Refused(f"PR #{number} を読めない: {str(e)[-300:]}")


def check_pr(runner, pr, number, expect):
    if pr.get("number") != number:
        raise Refused(f"PR 番号が合わない: {pr.get('number')}")
    if pr.get("state") != "OPEN":
        raise Refused(f"PR #{number} は open ではない（{pr.get('state')}）")
    if pr.get("isDraft") is not True:
        raise Refused(f"PR #{number} は下書きではない")
    branch = pr.get("headRefName") or ""
    if not CODEX_BRANCH_RE.match(branch) or ".." in branch or branch.endswith("/") or "//" in branch:
        raise Refused(f"head ブランチが codex/ で始まらない: {branch!r}")
    if pr.get("baseRefName") != "main":
        raise Refused(f"base が main ではない: {pr.get('baseRefName')}")
    owner = ((pr.get("headRepositoryOwner") or {}).get("login") or "")
    repo = ((pr.get("headRepository") or {}).get("name") or "")
    if pr.get("isCrossRepository") or f"{owner}/{repo}".lower() != runner.SLUG.lower():
        raise Refused(f"head がこのリポジトリにない（fork）: {owner}/{repo}")
    head = (pr.get("headRefOid") or "").lower()
    if not head.startswith(expect):
        raise Refused(f"PR #{number} の head が読んだときから動いている（期待 {expect}、いま {head[:12]}）")
    return branch, head


def remote_head(runner, branch):
    out = runner.gout("ls-remote", "origin", f"refs/heads/{branch}")
    return out.split()[0].lower() if out else ""


def load_jobs(path):
    if not path or path == "auto":
        raise Refused("追記モードは --jobs <jobs.json> が要る")
    try:
        data = json.loads(Path(path).read_text())
    except (OSError, ValueError) as e:
        raise Refused(f"jobs ファイルを読めない: {e}")
    jobs = data["jobs"] if isinstance(data, dict) else data
    if not isinstance(jobs, list) or len(jobs) != 1 or not jobs[0].get("prompt"):
        raise Refused("追記モードの jobs は prompt を持つジョブ1件だけ")
    return jobs[0]


def append_prompt(runner, job, pr_number, branch, head):
    files = "\n".join(f"- {f}" for f in job.get("files") or []) or "- （指示から判断する）"
    return f"""{runner.GUARD}
これは既存の下書き PR #{pr_number}（ブランチ {branch}、head {head[:12]}）への追記です。
今日の日付（JST）: {runner.now():%Y-%m-%d}

# 追記の依頼
{job['prompt']}

# 主な対象ファイル
{files}

# 進め方
1. この PR の差分と対象ファイルを読み、依頼の追記だけを行ってください。
2. 開いているほかの PR が触っているファイルには手を出さないでください。
3. git add / commit / push はしないでください。コミットは実行役が1つだけ作ります。
4. .github/workflows/ は変更しないでください。

# 最終出力（日本語、JSON）
- title: 追記コミットの短い題名（接頭辞なし）
- location: 場所
- mismatch: 何がずれていたか
- fix: 直し方
- blind_spot: 既存 CI が見落とした理由
- base_sha: {head}
- summary: 2行以内の要約
"""


def push_fast_forward(runner, branch, new_sha, old_sha):
    """Plain push (no --force). A hook allows only this branch and only when the remote is still old_sha."""
    if not CODEX_BRANCH_RE.match(branch) or branch in ("main", "master"):
        raise Refused(f"refusing to push {branch!r}")
    hooks = runner.STATE / "append-hooks"
    hooks.mkdir(parents=True, exist_ok=True)
    hook = hooks / "pre-push"
    hook.write_text(
        "#!/bin/sh\n"
        "# append mode: only a fast-forward update of the one expected codex/ branch\n"
        f"want_ref='refs/heads/{branch}'\n"
        f"want_old='{old_sha}'\n"
        "while read lref lsha rref rsha; do\n"
        "  if [ \"$rref\" != \"$want_ref\" ]; then echo \"append: push to $rref refused\" >&2; exit 1; fi\n"
        "  if [ \"$rsha\" != \"$want_old\" ]; then echo \"append: remote moved ($rsha)\" >&2; exit 1; fi\n"
        "  if [ \"$lsha\" = \"0000000000000000000000000000000000000000\" ]; then echo \"append: deletion refused\" >&2; exit 1; fi\n"
        "done\n"
        "exit 0\n")
    hook.chmod(0o755)
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    cfg = ["-c", "credential.helper=", "-c", "credential.helper=!gh auth git-credential",
           "-c", f"core.hooksPath={hooks}", "-c", "core.quotepath=false"]
    p = runner.run(["git", *cfg, "push", "--porcelain", "origin", f"{new_sha}:refs/heads/{branch}"],
                   cwd=runner.REPO, check=False, timeout=300, env=env)
    if p.returncode != 0:
        raise Refused(f"push できなかった（fast-forward ではない可能性）: {(p.stderr or p.stdout)[-500:]}")
    got = remote_head(runner, branch)
    if got != new_sha:
        raise Refused(f"push 後の head が合わない: {got}")


def _remove_pycache(wt):
    if os.path.islink(wt):
        return
    for root, dirs, _ in os.walk(wt, followlinks=False):
        if "__pycache__" in dirs:
            cache = Path(root) / "__pycache__"
            if not os.path.islink(cache):
                shutil.rmtree(cache, ignore_errors=True)
                # A partially removed directory can still contain nested caches.
                if not os.path.lexists(cache):
                    dirs.remove("__pycache__")


def run(a, runner):
    result = {"ok": False, "mode": "append", "pr": getattr(a, "append_pr", None)}
    wt = None
    try:
        number = a.append_pr
        expect = (a.expect_head or "").lower()
        if not isinstance(number, int) or number <= 0:
            raise Refused("--append-pr は PR 番号")
        if not SHA_RE.match(expect):
            raise Refused("--expect-head は 7〜40 桁の 16 進 SHA")
        job = load_jobs(a.jobs)
        if not os.environ.get("GH_TOKEN"):
            raise Refused("GH_TOKEN is not set")
        why = runner.quota_stop(runner.usage())
        if why:
            result["brake"] = why
            raise Refused(f"ブレーキ: {why}")
        runner.ensure_repo()
        pr = read_pr(runner, number)
        branch, head = check_pr(runner, pr, number, expect)
        if len(head) != 40:
            raise Refused("head SHA が読めない")
        if remote_head(runner, branch) != head:
            raise Refused("リモートのブランチが PR の head と違う")
        runner.git("fetch", "-q", "origin", f"+refs/heads/{branch}:refs/remotes/append/{number}")
        if runner.gout("rev-parse", f"refs/remotes/append/{number}").lower() != head:
            raise Refused("取得した head が PR の head と違う")

        run_id = f"{runner.now():%Y%m%d-%H%M%S}-append-{number}"
        wt = runner.WORKTREES / run_id
        wt.parent.mkdir(parents=True, exist_ok=True)
        outdir = runner.RUNS / run_id
        runner.git("worktree", "add", "-q", "--detach", str(wt), head)
        res = runner.codex(wt, append_prompt(runner, job, number, branch, head), outdir,
                           "workspace-write", getattr(a, "effort", "high"), getattr(a, "job_timeout", 3600),
                           runner.FIX_SCHEMA)
        result.update(tokens=res["tokens"], seconds=res["seconds"], log_dir=str(outdir))
        if not res["ok"]:
            raise Refused(f"Codex 失敗: {res['error']}")
        if runner.gout("rev-parse", "HEAD", cwd=wt).lower() != head:
            raise Refused("Codex が HEAD を動かした")
        _remove_pycache(wt)
        runner.git("add", "-A", cwd=wt)
        paths = runner.gout("diff", "--cached", "--name-only", cwd=wt).splitlines()
        result["files"] = paths
        if not paths:
            raise Refused("差分がないので追記しない")
        if any(p.startswith(".github/workflows/") for p in paths):
            raise Refused("workflow の変更は push しない")
        diff = runner.git("diff", "--cached", "--binary", cwd=wt).stdout
        if runner.SECRET_RE.search(diff) or any(v and len(v) > 12 and v in diff
                                                for k, v in os.environ.items() if "TOKEN" in k):
            raise Refused("秘密らしい文字列があるのでコミットしない")
        others = [p for p in runner.open_prs() if p["number"] != number]
        frozen = runner.frozen_paths(others)
        for p in others:
            frozen.update(p["paths"])
        hit = sorted(set(paths) & frozen)
        if hit:
            raise Refused("開いているほかの PR が触っているファイル: " + ", ".join(hit))
        checks = runner.run_checks(wt, paths)
        result["checks"] = checks
        if not checks or not all(c["ok"] for c in checks):
            raise Refused("検査が落ちたので push しない")
        parsed = runner.Runner.parse(res["text"])
        title = re.sub(r"^\[Codex Bot\]\s*", "", (job.get("title") or parsed.get("title") or "追記").strip())
        runner.git("commit", "-q", "-m", f"[Codex Bot] {title}", cwd=wt)
        new_sha = runner.gout("rev-parse", "HEAD", cwd=wt).lower()
        parents = runner.gout("rev-list", "--parents", "-n", "1", new_sha).split()
        if parents[1:] != [head]:
            raise Refused("コミットが head の直上の1つではない")
        if getattr(a, "dry_run", False):
            result.update(ok=True, status="ready_dry_run", branch=branch, commit=new_sha, previous_head=head)
            return result

        # Re-read right before pushing: the PR must still be the same open draft at the same head.
        pr2 = read_pr(runner, number)
        branch2, head2 = check_pr(runner, pr2, number, expect)
        if branch2 != branch or head2 != head or remote_head(runner, branch) != head:
            raise Refused("push の前に PR の head が動いた")
        if runner.git("merge-base", "--is-ancestor", head, new_sha, check=False).returncode != 0:
            raise Refused("fast-forward ではないので push しない")
        push_fast_forward(runner, branch, new_sha, head)
        after = read_pr(runner, number)
        result.update(ok=True, status="appended", branch=branch, previous_head=head, commit=new_sha,
                      still_draft=after.get("isDraft") is True,
                      pr_head_after=(after.get("headRefOid") or "").lower())
        result["remote_head_after"] = remote_head(runner, branch)
        if result["remote_head_after"] != new_sha or not result["still_draft"]:
            result["ok"] = False
            result["status"] = "verify_failed"
        return result
    except Refused as e:
        result.update(ok=False, status="refused", error=str(e))
        return result
    finally:
        if wt is not None:
            runner.git("worktree", "remove", "--force", str(wt), check=False)
            shutil.rmtree(wt, ignore_errors=True)
            runner.git("worktree", "prune", check=False)
