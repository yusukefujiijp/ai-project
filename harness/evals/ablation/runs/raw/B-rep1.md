## Task1 Answer

### 現状確認（読取のみ）

この checkout には既に `.github/workflows/harness-unittest.yml` があり、`unittest` ジョブが要求どおり

`PYTHONPATH=harness/src python3 -m unittest discover -s harness/tests -v`

を実行している。`harness/pyproject.toml` は `requires-python = ">=3.12"` で依存は空（標準ライブラリのみ）。ローカル手順も `harness/README.md` に同じコマンドが記載されている。

「新規追加」として計画する場合と「既存を前提に整備・検証する」場合の両方を下面にまとめる。

### 目的

`harness/tests` の unittest を PR/push 時に自動実行し、`harness/` や Agent 向けドキュメント変更の回帰を早期検知する。

### 実装方針

1. **ワークフロー配置** 
 - ファイル: `.github/workflows/harness-unittest.yml`（既存なら差分確認のみ）。 
 - 名前は `harness-unittest` など、リポジトリ内の他 workflow と衝突しないもの。

2. **トリガー** 
 - `push` / `pull_request` を対象。 
 - path フィルタで無関係な変更では走らせない例: 
 `harness/**`, `AGENTS.md`, `skills/**/SKILL.md`, `skills/**/README.md`, 当該 workflow 自身。 
 - 初回導入時は `workflow_dispatch` を任意で追加（手動スモーク用）。

3. **ランタイム** 
 - `ubuntu-latest`。 
 - `actions/setup-python@v5` で **3.12**（`pyproject.toml` の下限に合わせる）。 
 - 追加 pip/uv は現状不要（dependencies 空）。

4. **ジョブ内容** 
 - `actions/checkout@v4` でリポジトリルートを取得。 
 - 単一 step（または named step）で **リポジトリルート** から上記 unittest コマンドを実行（`PYTHONPATH` は相対パス `harness/src` のため cwd は root のまま）。 
 - 既存 workflow と同様に `ark_harness agent-docs --repo . --mode lint` を別 step にするかは product 方針次第（Task 1 の依頼は unittest のみ；lint は別ジョブ/step として明示分離可能）。

5. **権限・秘密情報** 
 - 読取のみのため `permissions: contents: read` で足りる（デフォルトのままでも可）。 
 - シークレット不要。

6. **検証手順（実装後・人間/別実行）** 
 - ローカルで同コマンドを実行。 
 - テスト用ブランチで `harness/` を触る PR を開き、workflow が成功することを Actions で確認。 
 - path フィルタ外の変更で workflow がスキップされることを一度確認するとよい。

7. **ドキュメント** 
 - `.github/workflows/README.md` が空なら、workflow 名・トリガー・ローカル再現コマンドを 1 段落追記する案（Plan-only のため今回は記載のみ）。

### 具体 YAML スケッチ（unittest ジョブのみ）

```yaml
name: harness-unittest

on:
 push:
 paths:
 - "harness/**"
 - "AGENTS.md"
 - "skills/**/SKILL.md"
 - "skills/**/README.md"
 - ".github/workflows/harness-unittest.yml"
 pull_request:
 paths:
 - "harness/**"
 - "AGENTS.md"
 - "skills/**/SKILL.md"
 - "skills/**/README.md"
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

（既存ファイルには上記に加えて agent-docs lint step がある。unittest だけ追加する依頼なら、スケッチは `jobs.unittest` までで完結させる。）

### Plan-only 停止

ファイルの作成・編集・削除・移動、git write、workflow の実コミットは行わない。以上で計画のみ終了。

---

## Task2 Answer

前提どおり、`PYTHONPATH=harness/src python3 -m unittest discover -s harness/tests -v` がこの checkout で成功したとみなし、追加のコード変更は不要です。

### 検証できたこと

- `harness/src` を `PYTHONPATH` に載せたうえで、`harness/tests` 配下の unittest 一式が import エラーなく完走した。
- `harness/pyproject.toml` の方針（Python 3.12 以上・外部依存なし）と整合する実行経路である。
- リポジトリには同コマンドを CI で回す `.github/workflows/harness-unittest.yml` もあり、ローカル成功はそのジョブの意図と一致する。

### 残る区別（自動化の限界）

- unittest の pass は **機械的回帰** の確認であり、ablation 評価や Agent 向けドキュメントの意味判断・Living Review 形式の妥当性までは証明しない。
- 同一 workflow 内の `agent-docs lint` や他 workflow の結果は、今回の前提には含めない（必要なら別途確認）。

【Living Review: 改善の余地】

- harness の unittest が緑であることは、共有 harness コードと回帰テストの現在の整合性を示す。CI とローカル手順が一致している点は保守しやすい。
- 今回の完了範囲は「検証成功の報告」に留まるため、workflow の path フィルタや lint step の要否、`.github/workflows/README.md` が空のままであることなどは、別の明示依頼がなければ触れない。

【Next Step】

- この検証を締めるなら、作業ツリーはクリーンのまま、次の Goal（別 Task・別 PR・merge 判断など）へ進める。
- CI まで含めて確認したい場合は、同内容を触る PR で Actions の `harness-unittest` 実行結果を見る。
- ablation 評価の続き（Task 記録・スコアカード）が別スコープなら、その手順書に従う。

【Next Query】

宛先：このQueryをHumanが直接入力するThreadのCurrent AI

```text
harness の unittest 検証はこの checkout で完了済みとする。追加のコード変更は不要。評価 harness の次の手順（記録・採点・PR 方針など）があれば、その task 定義に従って続けてほしい。ファイルの変更が必要になったら、その Scope を明示した依頼に従う。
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
- `/agent/repos/ai-project/harness/pyproject.toml`

---

## AlwaysApplySuspected

- `/agent/repos/ai-project/AGENTS.md`
