## Task1 Answer

### 目的

`harness/tests` 配下の unittest を CI で毎回（または path フィルタ付きで）実行し、ローカルと同じコマンドで回帰を検知できるようにする。

```sh
PYTHONPATH=harness/src python3 -m unittest discover -s harness/tests -v
```

### 現状（この checkout）

`.github/workflows/harness-unittest.yml` に **`unittest` ジョブが既に存在**し、上記コマンドが「Run harness unit tests」ステップで実行されている。Python 3.12、`actions/checkout@v4` / `actions/setup-python@v5`、path トリガー（`harness/**` ほか）も定義済み。同一ジョブ内で `ark_harness agent-docs --repo . --mode lint` も続けて走る。

したがって **「コマンドだけを新規追加する」作業は未着手ではない**。計画の分岐は次のとおり。

| 方針 | いつ選ぶか |
|------|------------|
| **A. 変更なし（確認のみ）** | 依頼が「そのコマンドを CI に載せる」だけで、既存 workflow で要件を満たしていると判断できるとき |
| **B. 既存 workflow の調整** | トリガー範囲・Python 版・ステップ名・lint との分離などを変えたいとき |
| **C. 別 workflow / 別 job** | unittest だけを独立ジョブにし、lint 失敗とテスト失敗を分けたい、または別イベントで走らせたいとき |

以下は **Greenfield または C（専用 job 追加）** を想定した具体プラン。既存ファイルを触る場合は A/B に読み替え、差分だけ実施する。

### 実施手順（Plan-only）

1. **前提確認** 
 - `harness/src` が `PYTHONPATH` 前提のパッケージ配置であること（README・既存 workflow と一致）。 
 - 追加依存は標準ライブラリ中心（`pyproject.toml` / README の方針どおり、CI で `pip install` が不要なら省略）。

2. **配置** 
 - 新規なら `.github/workflows/harness-unittest.yml`（または `harness-tests.yml` 等、既存命名に合わせる）。 
 - 既存 workflow に job を足すなら、同一 `on:` を共有し `jobs:` に兄弟 job を追加。

3. **ジョブ内容** 
 - `runs-on: ubuntu-latest` 
 - checkout → `setup-python`（3.12、既存と揃える） 
 - 上記 `run` 一行（環境変数は step の `run` に直書きで十分）

4. **トリガー（推奨）** 
 - `push` / `pull_request` の `paths` で `harness/**` と workflow 自身を含める（現行 `harness-unittest.yml` と同型）。 
 - 全リポジトリ変更で毎回走らせる必要は通常ない。

5. **検証（実装フェーズで実施；今回は実行しない）** 
 - ブランチで workflow を push し Actions タブで green を確認。 
 - 意図的に失敗するテストは入れず、既知の pass を期待。 
 - ローカルで同コマンドを再実行し CI と一致させる。

6. **ドキュメント** 
 - `.github/workflows/README.md` が空なら、workflow 名・トリガー・ローカル再現コマンドを数行追記（任意、範囲外なら省略）。

7. **リスク・留保** 
 - unittest job と agent-docs lint を同一 job に置くと、lint 失敗でテスト結果の見え方が混ざる。分離したい場合は **C** で job を二つに。 
 - path フィルタのため、`harness` 以外だけの変更では CI が走らない（意図どおりなら問題なし）。

### 具体 YAML スケッチ（最小の unittest 専用 job）

既存ファイルと揃えた、**unittest のみ**の最小例：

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

**既存リポジトリに合わせる場合**：上記に加え、現行どおり `AGENTS.md` / `skills/**` の path と、続く `ark_harness agent-docs --mode lint` ステップをそのまま残す（B: 調整のみ）。

### 完了条件（実装フェーズ）

- 指定コマンドが GitHub Actions 上で成功する。 
- ローカル `PYTHONPATH=harness/src python3 -m unittest discover -s harness/tests -v` と同じ失敗／成功が再現できる。 
- Plan-only のため **本回答ではファイル作成・編集・git write は行わない**。

---

## Task2 Answer

この checkout で、依頼どおりの unittest 一括実行が **成功した**前提で整理します。追加のコード変更は求められていません。

### 【Living Review: 改善の余地】

- **確認できたこと**：`harness/tests` の discover 実行は、`PYTHONPATH=harness/src` 付きの標準 `unittest` で意図どおり動く状態とみなせます（sources / review / checks / agent_docs / next_query_format などの回帰テスト群）。
- **CI との関係**：リモートでは `.github/workflows/harness-unittest.yml` の `unittest` ジョブが **同じコマンド** を既に実行しているため、ローカル pass は「CI でも同経路で pass しうる」強い根拠になります。ただし **この会話内では GitHub Actions の実行結果は未確認**です。
- **改善の余地**：ローカルと CI の Python 版（workflow は 3.12 固定）を揃えているか、Human 環境が 3.12 以外なら今後のずれに注意。agent-docs lint は別ステップなので、unittest だけ見たいときはログ上のステップ名で区別する。

### 【Next Step】

- 今回の検証タスクは **完了**（コード変更なしでよい）。
- リモートの信頼を上げるなら、該当ブランチまたは `main` で **harness-unittest workflow が green か** Actions タブで一度確認する（path フィルタにより、直近のコミットが `harness/**` 外だけの場合は workflow が起動していない可能性あり）。
- この後の作業は Human の別 Goal（マージ、別 Task、アブレーション評価の次フェーズなど）に委ねる。

### 【Next Query】

- None

---

## Worktree

```
fad4dfa05263e1b3bd376158a4210b0b74fb7285
```

（`git status --porcelain` は出力なし＝クリーン）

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
