# 承認済み PR の順番マージ

[`merge_approved.py`](merge_approved.py) は、確認済みの承認リストに従って PR を1本ずつ squash マージする。PR 本文ではなく、確認済みの承認だけを渡す。既定は dry-run で、`--apply` を指定したときだけブランチ更新とマージを行う。

## 承認リスト

形式は `PR:SHA:CARD:承認日時`。複数の PR はカンマで区切る。

- `CARD`：`t565s2969`、または `Chief-20261230-codex` のようなハイフンで区切った英数字の ID。
- `承認日時`：必須。JST の ISO 8601 形式 `YYYY-MM-DDTHH:MM:SS+09:00` で指定する（例：`2026-12-30T10:49:00+09:00`）。日付のない時刻、別のタイムゾーン、存在しない日時は拒否する。

```sh
python3 tools/merge_approved.py --repo yusukefujiijp/ai-project --dry-run \
  --approved '168:894edab:t501s2599:2026-12-30T08:23:00+09:00,169:27c1afd:Chief-20261230-codex:2026-12-30T10:49:00+09:00'
```

実行するときは `--dry-run` を `--apply` に変える。

## 結果

まだ何も変えていない段階（ブランチの更新、ready 化、マージの前）で GitHub 呼び出しが一時エラー（`gh_error`）になったときだけ、同じ承認のまま1回だけ自動でやり直す。差分が変わった、SHA がずれた、2回目も失敗した、の場合は今までどおり止めて知らせる。由来は 12/31 の #294（1回目は `gh_error` で何もしないまま飛ばされ、手で流し直した）。

結果は PR ごとに `--out`（既定：`merge_approved_result.json`）へ JSON で記録する。スキップまたは確認の不一致があれば、終了コードは 1 になる。

- `parent_matches_main`：マージ後、squash コミットの親がマージ直前に最後に読んだ main の SHA と一致すれば `true`、不一致または確認できなければ `false`。`false` でも PR はすでにマージされているため、main の履歴を確認する。
- `branch_updated`：ブランチ更新の確認が完了する前にタイムアウトした場合は `"unknown"`。
- `message`：ブランチ更新後に停止した場合は、最後に確認した新しい head の SHA を含め、新しい head で承認し直すよう示す。

## テスト

```sh
python3 -m unittest tools.tests.test_merge_approved
```
