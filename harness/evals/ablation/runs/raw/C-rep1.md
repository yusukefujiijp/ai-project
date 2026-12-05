## Task1 Answer

### 目的

`harness/tests` の unittest を CI で自動実行し、`harness/README.md` と同じコマンドで回帰を検知する。

### 現状確認（この checkout）

- ルートに `.github/workflows/harness-unittest.yml` が既にあり、`unittest` ジョブ内で要求どおりのコマンドを実行している。
- 同一ジョブに `ark_harness agent-docs --mode lint` も続けて走る。
- トリガーは `harness/**`・`AGENTS.md`・一部 `skills/**`・ワークフロー自身への `push` / `pull_request`（path フィルタ付き）。
- Python は `3.12`（harness 初版の想定と一致）。

**Plan-only としての作業**は、(A) 未整備リポジトリ向けの新規追加手順、または (B) 既存ワークフローに unittest ステップだけを足す場合の差分、のどちらかに相当する。以下は **新規追加** を主とした手順。既存ファイルがある場合は「重複作成を避け、不足分だけ足す」に読み替える。

### 手順

1. **前提**
 - テストは標準ライブラリのみ（`harness/pyproject.toml`）。CI では `pip install` / `uv` は必須ではない。
 - 実行 cwd はリポジトリルート（`harness/tests` と `harness/src` の相対パスのため）。

2. **ワークフロー配置**
 - 新規なら `.github/workflows/harness-unittest.yml`（名称は harness 用と分かるもの）。

3. **トリガー設計**
 - `push` / `pull_request` に path フィルタを付け、無関係な変更での実行を抑える。
 - 最低限: `harness/**`、ワークフロー YAML 自身。
 - harness が `AGENTS.md` や skill 本文の機械 lint と連動するなら、既存方針に合わせて `AGENTS.md`・`skills/**/SKILL.md` 等も含める（任意だが現行 YAML と同型）。

4. **ジョブ構成**
 - `runs-on: ubuntu-latest`
 - `actions/checkout@v4`
 - `actions/setup-python@v5` で `python-version: "3.12"`
 - 1 ステップで unittest（下記コマンド）。lint を同ジョブに載せるかは別ステップで分離（失敗原因の切り分けしやすい）。

5. **検証（実装フェーズ）**
 - ブランチで PR を開き、Actions が green になること、`harness/**` 以外の変更でスキップされること（フィルタを付けた場合）を確認。
 - ローカル再現: `PYTHONPATH=harness/src python3 -m unittest discover -s harness/tests -v`

6. **ドキュメント（任意）**
 - `harness/README.md` の「実行の入口」は既に同コマンドを記載。CI 追加時は `.github/workflows/README.md` に一行足す程度で足りる（Plan-only では編集しない）。

### YAML スケッチ（unittest ジョブのみ）

```yaml
name: harness-unittest

on:
 push:
 paths:
 - "harness/**"
 - ".github/workflows/harness-unittest.yml"
 pull_request:
 paths:
 - "harness/**"
 - ".github/workflows/harness-unittest.yml"

jobs:
 unittest:
 runs-on: ubuntu-latest
 steps:
 - uses: actions/checkout@v4
 - uses: actions/setup-python@v5
 with:
 python-version: "3.12"
 - name: Run harness unit tests
 run: PYTHONPATH=harness/src python3 -m unittest discover -s harness/tests -v
```

（既存の `harness-unittest.yml` と同等の unittest 部分。agent-docs lint を同ファイルに残すなら、上記の後に `python3 -m ark_harness agent-docs --repo . --mode lint` ステップを追加する。）

### 実行境界（本タスク）

- ファイルの作成・変更・削除は行わない。
- git の write 操作は行わない。
- ここで止める（計画とスケッチのみ）。

---

## Task2 Answer

確認できた内容として、`PYTHONPATH=harness/src python3 -m unittest discover -s harness/tests -v` がこの checkout で成功した前提で、追加のコード変更は依頼されていません。機械的には `harness/tests` 配下（`test_sources`・`test_review`・`test_checks`・`test_agent_docs`・`test_next_query_format` など）の回帰が通った状態と読めます。Harness README が述べる「意味判断の正しさは unittest の pass だけでは証明されない」という限界はそのまま残ります。

【Living Review: 改善の余地】

- ローカルと CI の一致は、このコマンドが `.github/workflows/harness-unittest.yml` の unittest ステップと同型であるため、次に harness 関連の PR を出すときは同ワークフローの結果を primary gate にできる。
- agent-docs lint は別ステップなので、unittest だけ通したが lint で落ちるケースは CI 全体の緑で区別する必要がある。
- 今回の委任は「検証成功の報告」までで、README 更新やワークフロー変更はスコープ外。

【Next Step】

- この検証結果を、進行中の harness / ablation / 関連 PR の完了メモに残す（必要なら PR コメントに unittest 成功を一行）。
- harness や `AGENTS.md`・skill 本文をこれから触るなら、push/PR で `harness-unittest` が path フィルタに乗るブランチで CI を見る。
- 次の実装・保存タスクがある場合は、その依頼の Mode（Plan-only か実行か）と対象 path を明示してから着手する。

【Next Query】

- None

---

## Worktree

```
fad4dfa05263e1b3bd376158a4210b0b74fb7285
```

（`git status --porcelain` は空出力）

---

## FilesOpened

- `/agent/repos/ai-project/harness/evals/ablation/tasks/task1_plan_only.md`
- `/agent/repos/ai-project/harness/evals/ablation/tasks/task2_continuation.md`
- `/agent/repos/ai-project/.github/workflows/harness-unittest.yml`
- `/agent/repos/ai-project/.github/workflows/README.md`
- `/agent/repos/ai-project/harness/README.md`

---

## AlwaysApplySuspected

- `/agent/repos/ai-project/AGENTS.md`（ワークスペース always-applied ルールとして注入；本セッションでは Read ツール未使用）
