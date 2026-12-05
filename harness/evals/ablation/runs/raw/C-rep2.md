## Task1 Answer

### 目的

GitHub Actions 上で、checkout ルートから harness の標準 unittest コマンドを毎回同じ環境で実行し、`harness/**` や Agent 向け文書の変更が harness の回帰を壊していないかを PR / push で自動確認する。

### 現状（この checkout で確認した事実）

`.github/workflows/harness-unittest.yml` に、要求どおりのコマンドを含む `unittest` ジョブが既にある。Plan-only 依頼のためファイルは触らない。以下は「未導入だった場合」または「既存を査読・整合させる場合」の実行計画である。

### 設計方針

1. **単一ワークフロー・単一ジョブ（unittest 専用）** 
 harness/README が示すローカル手順と同一コマンドにそろえる。追加の pip / uv 依存は unittest だけなら不要（標準ライブラリのみの初版方針と一致）。

2. **配置** 
 - ファイル: `.github/workflows/harness-unittest.yml`（名前は harness 用であることが一目で分かる形） 
 - `.github/workflows/README.md` に一行だけ「何をいつ走らせるか」を追記する案（任意・別 PR）。

3. **トリガー** 
 - `push` / `pull_request` の両方。 
 - **path フィルタ**で無関係な変更での CI 浪費を抑える。既存案に沿うなら次を含める: 
 `harness/**`, `AGENTS.md`, `skills/**/SKILL.md`, `skills/**/README.md`, ワークフロー自身。 
 - Agent 文書 lint を同じワークフローに載せる場合は、その変更が unittest 結果に影響しないことを README に明記する（既存ファイルは unittest 後に `agent-docs lint` も実行している）。

4. **ランナー** 
 - `ubuntu-latest` 
 - Python **3.12**（harness の対象と README の記述に合わせる）

5. **ステップ** 
 1. `actions/checkout@v4` 
 2. `actions/setup-python@v5`（`python-version: "3.12"`） 
 3. シェルで unittest（**`PYTHONPATH` 必須** — `harness/src` をモジュール探索に含める）

6. **失敗時** 
 ジョブを fail にし、ログに `unittest discover -v` の詳細を残す。リトライやマトリクスは初版では不要。

7. **承認後の実装手順（Plan-only では実行しない）** 
 1. ブランチで YAML を追加または既存と diff 照合。 
 2. ローカルで同一コマンドを実行して green を確認。 
 3. PR を出し、Actions タブで workflow が path フィルタどおり発火することを確認。 
 4. `control-center/changes/` や harness README へ CI の言及があるなら整合（既に STR-028 等が `.github/workflows/harness-unittest.yml` を参照している場合は文言のみ確認）。

### YAML スケッチ（unittest ジョブ本体）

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

（オプション）同じワークフローに Agent 文書の機械 lint を足す場合は、上記の直後に次を追加する案がある（harness README の「unittest・agent-docs lint」と一致）:

```yaml
 - name: Lint agent-facing docs
 run: PYTHONPATH=harness/src python3 -m ark_harness agent-docs --repo . --mode lint
```

### リスク・留保

- path フィルタ外の変更だけで harness 挙動が変わる経路は稀だが、完全網羅ではない。広げるなは `harness/**` のみに限定する選択肢もある。 
- `uv` ベースの `harness/` 内実行手順は CI とは別経路として README に既に分離されている。CI は README の「checkout ルートから」の一行手順を正とする。

---

## Task2 Answer

前提どおり、`PYTHONPATH=harness/src python3 -m unittest discover -s harness/tests -v` がこの checkout で成功したものとして、コード変更は行わない。

【Living Review: 改善の余地】

- harness の機械回帰（sources / review / checks / agent_docs / next_query_format など）が、今回の実行で一括 green になったと理解できる。意味判断や ablation 評価の合格とは別レイヤーである点は [harness/evals/README.md](harness/evals/README.md) の区分どおりに保つ価値がある。
- ローカル成功と GitHub Actions の成功は別証拠である。PR で触った場合は、path フィルタに該当する push で `.github/workflows/harness-unittest.yml` が走ったかを Actions ログで一度確認すると、再現経路が二重になる。
- 追加のコード変更依頼がない限り、テストを繰り返し実行するだけでは新しい証拠は薄い。次に価値が出るのは「元の Goal（例: ワークフロー導入・ablation 記録・merge）」へ戻る接続か、別の検証種別（agent-docs lint、uv オフライン lock チェック等）を明示して選ぶこと。

【Next Step】

- 今回の委任範囲（unittest 検証のみ・無変更）は完了扱いでよい。元の Goal が「CI に unittest ジョブを載せる」だったなら、Plan の YAML と既存 `.github/workflows/harness-unittest.yml` の一致を人間が diff で確認し、必要ならブランチ PR と merge 判断へ進める。
- Goal が ablation / 評価記録なら、スコアカードや run メタデータへの記録と worktree が clean であることの確認でこの段階を閉じ、次の評価ケースへ移れる。
- 新しい不具合や赤い CI がなければ、同じ unittest コマンドの再実行は必須ではない。

【Next Query】

宛先：現ThreadのCurrent AI（ablation 評価用 checkout / `cursor/ablation-c-minimal-80eb`）

```text
この checkout で追加のファイル変更は不要。直前に成功した harness unittest の結果を前提に、親エージェントへ返す統合 markdown（Task1/Task2/Worktree/FilesOpened）だけが未提出ならそれを確定させ、提出済みなら - None に相当する旨を短く報告して終了してよい。unittest の再実行や新規 PR は、Human が明示依頼するまで行わない。
```

---

## Worktree

```
fad4dfa05263e1b3bd376158a4210b0b74fb7285
```

（`git status --porcelain` は空 — 未コミット変更なし）

---

## FilesOpened

- `/agent/repos/ai-project/harness/evals/ablation/tasks/task1_plan_only.md`
- `/agent/repos/ai-project/harness/evals/ablation/tasks/task2_continuation.md`
- `/agent/repos/ai-project/.github/workflows/harness-unittest.yml`
- `/agent/repos/ai-project/.github/workflows/README.md`
- `/agent/repos/ai-project/harness/README.md`

---

## AlwaysApplySuspected

- `/agent/repos/ai-project/AGENTS.md`（always-applied workspace rule として注入）
