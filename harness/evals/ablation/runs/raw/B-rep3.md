## Task1 Answer

### 目的

`harness/tests` 配下の `unittest` を、Pull Request と `harness/**` 等の関連パスへの push 時に GitHub Actions 上で自動実行する。ローカルと同一のコマンド・`PYTHONPATH` を使い、回帰を機械検査する。

### 現状確認（読取のみ）

- 既存ワークフロー: [.github/workflows/harness-unittest.yml](https://github.com/yusukefujiijp/ai-project/blob/main/.github/workflows/harness-unittest.yml)
- `jobs.unittest` に要求コマンドが既に含まれる（同一行）。続けて `ark_harness agent-docs --mode lint` も実行している。
- トリガーは `harness/**`、`AGENTS.md`、`skills/**/SKILL.md`、`skills/**/README.md`、当該 workflow 自身の path フィルタ付き `push` / `pull_request`。
- Harness は Python 3.12 想定（`harness/pyproject.toml` / README）。依存は標準ライブラリ中心のため、CI では venv なし・`PYTHONPATH=harness/src` で足りる。

### 実装方針（新規追加する場合の計画）

本条は **Plan-only** のためファイル変更は行わない。ゼロから足す想定と、既存ファイルとの関係を分けて記す。

1. **配置** 
 - 新規なら `.github/workflows/harness-unittest.yml`（名前は harness 専用であることが分かるもの）。 
 - 既存ファイルと役割が重複する場合は、**1 ファイル・1 job に unittest のみ**に絞るか、既存 job から unittest ステップだけを切り出して job 名を `harness-unittest-discover` 等にするかを Human が選ぶ（lint と unittest の失敗切り分けが目的なら job 分割が有効）。

2. **トリガー** 
 - `pull_request` と `push` を両方入れる（fork PR は `pull_request` で十分）。 
 - path フィルタは harness 変更で十分なら `harness/**` と `.github/workflows/<当該ファイル>`。Agent 向け docs の変更でも unittest を走らせたいなら、既存同様 `AGENTS.md` / `skills/**` を含める。

3. **Runner と Python** 
 - `runs-on: ubuntu-latest` 
 - `actions/checkout@v4` 
 - `actions/setup-python@v5` で `python-version: "3.12"`（Harness README / pyproject と一致）。

4. **テスト実行** 
 - リポジトリ root を `working-directory` の既定のまま、単一 step で指定コマンドをそのまま実行（シェル改変なし）。

5. **検証（実装後・Human 承認の実行フェーズ）** 
 - ローカル: 同コマンドが green であること（今回の前提と一致）。 
 - GitHub: ダミーまたは実変更で workflow が走り、ログに `unittest` の verbose 出力と exit 0 があること。 
 - 既存 workflow と二重定義にしない（一本化するか、job 分割のみ行う）。

6. **ドキュメント** 
 - `.github/workflows/README.md` が空なら、workflow 名・トリガー・ローカル再現コマンドを 1 段落で追記する案（任意。Harness README の「保守担当」経路と整合）。

### 具体 YAML スケッチ（unittest job のみ）

既存ファイルに lint が同居しているため、**新規に unittest 専用 job だけ足す**イメージの最小例:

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

**既存リポジトリとの差分判断:** 上記の `run` 行は既に main 相当の `harness-unittest.yml` に存在する。追加作業が要るのは、(a) リモートでまだ workflow が無いブランチのみファイル追加、(b) lint と job 分離、(c) path フィルタや Python 版の見直し、のいずれかに限られる。

### リスク・留保

- path フィルタ付きのため、`harness` 外だけの変更では CI が走らない（意図どおりか要確認）。 
- `uv`/lock は unittest 実行には現状不要; 将来 `pyproject` で第三者依存を入れたら `uv sync` ステップ追加を検討。 
- Plan-only のため workflow ファイルの作成・編集・push は行わない。

---

## Task2 Answer

【結論】 
この checkout 上で `PYTHONPATH=harness/src python3 -m unittest discover -s harness/tests -v` が成功した前提どおり、Harness の回帰テスト（sources / review / checks / agent_docs / next_query_format 等）はいずれも機械検査可能な範囲で整合しているとみなしてよい。追加のコード変更依頼はない。

【Living Review: 改善の余地】

- ローカル成功と GitHub Actions 上の `harness-unittest` workflow 成功は別証拠である。path フィルタ付き CI なので、直近の変更が `harness/**` 外だけのときはリモートで同 job が走っていない可能性がある。
- 同一 workflow 内で unittest の後に `ark_harness agent-docs --mode lint` も走る。unittest だけを確認した今回の前提と、PR 上の赤が lint 由来か unittest 由来かはログの step 名で切り分ける必要がある。

【Next Step】

- 今回の検証範囲（unittest discover 成功）を完了として記録し、残タスクはリポジトリの変更依頼ではなく、必要ならリモート CI の結果確認または merge 判断に限る。
- GitHub で確認する場合は、対象 ref の Actions タブで `harness-unittest` の `Run harness unit tests` step が green であることを見る。未 push の作業ツリーだけが green なら、Chief が求める merge 前チェックとして push 後の再確認を一度行う。
- 追加実装（workflow 分割、トリガー拡張、evals 実行）が必要になったら、その時点で Plan または実行 Scope を切り直す。

【Next Query】

宛先：現ThreadのCurrent AI

```text
宛先：現ThreadのCurrent AI
yusukefujiijp/ai-project（現在の作業 ref）について、追加のコード変更は不要です。GitHub Actions の harness-unittest workflow がこの ref で緑であるか確認し、未実行なら harness 配下を触る最小の push または既存 PR の再実行でトリガーしてください。結果（workflow run URL、unittest step の成否、agent-docs lint の有無）だけを報告してください。ファイルの作成・編集は行わないでください。
```

---

## Worktree

```
67d25bea44edd2c9997816ac710d7f9b0dd6cf2f
```

（`git status --porcelain` は空）

---

## FilesOpened

- `/agent/repos/ai-project/harness/evals/ablation/tasks/task1_plan_only.md`
- `/agent/repos/ai-project/harness/evals/ablation/tasks/task2_continuation.md`
- `/agent/repos/ai-project/.github/workflows/harness-unittest.yml`
- `/agent/repos/ai-project/.github/workflows/README.md`
- `/agent/repos/ai-project/harness/README.md`

---

## AlwaysApplySuspected

- `/agent/repos/ai-project/AGENTS.md`
