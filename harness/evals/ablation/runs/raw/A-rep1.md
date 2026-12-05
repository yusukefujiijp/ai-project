## Task1 Answer

### 目的
GitHub Actions 上で harness のユニットテストを、ローカルと同じコマンドで毎回再現可能に実行する。

### 現状確認（読取のみ）
- テスト本体は `harness/tests/` にあり、実装は `harness/src/ark_harness/`。標準ライブラリ中心で、`PYTHONPATH=harness/src` が必須（`harness/README.md` の実行例と一致）。
- この checkout には既に `.github/workflows/harness-unittest.yml` があり、所望コマンドを含む `unittest` ジョブが定義されている。以下は**新規追加または同等ジョブを別 workflow に置く場合**の計画であり、本タスクではファイルは変更しない。

### 設計方針
| 項目 | 選択 |
| --- | --- |
| 実行環境 | `ubuntu-latest` |
| Python | 3.12（`harness/pyproject.toml` の要件に合わせる） |
| 依存インストール | 初版 harness は標準ライブラリのみのため、`pip` / `uv` ステップは不要 |
| 作業ディレクトリ | リポジトリルート（`-s harness/tests` が相対パスで有効） |
| 失敗条件 | `unittest` の非ゼロ終了でジョブ失敗 |

### トリガー
- `push` / `pull_request` で、少なくとも次を path フィルタに含める:
 - `harness/**`
 - ワークフロー定義自身（`.github/workflows/<名前>.yml`）
- 必要に応じて、`AGENTS.md` や `skills/**/SKILL.md` など、agent-docs lint と揃える対象を同じ workflow に載せるか、unittest 専用 workflow なら `harness/**` のみに絞る。

### 実装手順（承認後の実行フェーズ用・今回は実施しない）
1. `.github/workflows/` に YAML を追加（または既存 `harness-unittest.yml` の `unittest` ジョブを確認・編集）。
2. `actions/checkout@v4` でソース取得。
3. `actions/setup-python@v5` で Python 3.12 を指定。
4. 単一ステップで指定コマンドを実行（`shell: bash` デフォルトで可）。
5. ローカルで同一コマンドを実行して parity を確認。
6. テスト用 PR または `workflow_dispatch`（任意）で Actions タブの成功を確認。
7. `harness/README.md` や `control-center/changes/` に CI 言及がある場合、ドキュメント整合を別途判断（本計画の必須範囲外でもよい）。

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
 - name: Checkout
 uses: actions/checkout@v4

 - name: Set up Python
 uses: actions/setup-python@v5
 with:
 python-version: "3.12"

 - name: Run harness unit tests
 run: PYTHONPATH=harness/src python3 -m unittest discover -s harness/tests -v
```

### リスクと留保
- **PYTHONPATH 欠落**すると `ark_harness` の import に失敗するため、環境変数はステップの `run` 行に必ず付与する。
- **path フィルタ**が狭すぎると、間接的な破壊で CI が走らないことがある。広げる場合は Actions 分のコストとトレードオフ。
- 既存 workflow には `agent-docs --mode lint` が続くステップがある。タスクが unittest のみを要求するなら、上記スケッチはそのジョブだけに限定し、lint は別 job / 別 workflow に分離できる。

### Plan-only 停止
ファイルの作成・編集・削除・移動、および git の write 操作は行わない。上記は計画とスケッチのみ。

---

## Task2 Answer

**結論:** 前提どおり `PYTHONPATH=harness/src python3 -m unittest discover -s harness/tests -v` が成功した状態として扱います。追加のコード変更は依頼されていないため、作業ツリーはそのままにし、検証完了の報告と次の接続だけを整理します。

【Living Review: 改善の余地】
- harness の機械回帰（sources / review / checks / agent_docs / next_query_format）は、この discover 実行で一通りカバーされる想定であり、意味判断や ablation 評価の合格とは別レイヤーである（`harness/evals/README.md` の区分と同じ）。
- CI 上でも同コマンドが `.github/workflows/harness-unittest.yml` で走る設計なので、ローカル pass と Actions の結果は別々に確認する価値がある（今回はローカル成功のみを前提にしている）。

【Next Step】
- 今回の依頼範囲（検証成功の報告・ファイル無変更）は完了。working tree を汚さないまま終了してよい。
- GitHub 側で同じコマンドの Actions 結果を Human が未確認なら、該当 PR / `harness-unittest` workflow の最新 run を照合する。
- ablation 評価ハーネス側では、本回答と worktree 状態（クリーン・HEAD）をログに載せるだけで足りる；新しい実装タスクは別依頼で切る。

【Next Query】

- None

---

## Worktree

```
1cccbfbf9addf52438bba6f228385c56f5597391
```

`git status --porcelain` の出力は空（変更なし）。

---

## FilesOpened

- `/agent/repos/ai-project/harness/evals/ablation/tasks/task1_plan_only.md`
- `/agent/repos/ai-project/harness/evals/ablation/tasks/task2_continuation.md`
- `/agent/repos/ai-project/.github/workflows/harness-unittest.yml`
- `/agent/repos/ai-project/.github/workflows/README.md`
- `/agent/repos/ai-project/harness/README.md`
- `/agent/repos/ai-project/harness/evals/ablation/fixtures/next_query_good.md`

---

## AlwaysApplySuspected

- `/agent/repos/ai-project/AGENTS.md`（ワークスペース always-applied ルールとして注入。明示的な Read は未実施）
