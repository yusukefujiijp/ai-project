# 承認済み PR の順番マージ

[`merge_approved.py`](merge_approved.py) は、[auto-merge.md §4・§5](../ai/agents/ai-to-ai-communication/conventions/auto-merge.md) に従い、確認済みの承認を順番に処理する。権限文書は本人のマージ承認が必要。既定は dry-run で、`--apply` のときだけ GitHub を変更する。

## 承認リスト

新式は `N:p1.P40.R64:CARD:承認日時`。N は PR 番号、P40 は `git patch-id --stable` の先頭欄、R64 は同じ `gh pr diff --color=never` の生バイトの SHA-256。両方とも小文字16進の全長を使う。空白、CRLF、最終改行、index 行もそのまま照合する。

1. Chief Bot はカード提示前に次のコマンドで最新 main 追従と必須 CI を確認し、固定記録を作る。出力先は新規ファイルにする。標準出力の `snapshot=` に続く64桁が記録全体の SHA-256（下の S64）。記録には repo・PR・方式、main・merge-base・head の全 SHA、ファイル一覧、両指紋、Base64 の生差分、Git と gh の版、参照変更イベント数が入る。差分に秘密や個人情報がないことを確認し、保護した原本への固定リンクを[カード](../ai/agents/ai-to-ai-communication/conventions/human-decisions.md)に載せる。

   ```sh
   python3 tools/merge_approved.py --repo yusukefujiijp/ai-project --snapshot 123 --out 123.json
   ```

2. 本人の回答時に内容が変わっていれば再提示する。Chief Bot は Yes を得た分を `merge-queue` に置く。以下の P40・R64・S64 は説明用の記号。実際には固定記録の全長値を入れる。

   ```json
   {
     "card": "t900s1", "chat": "Chief Bot", "answer": "Yes",
     "approved": "123:p1.P40.R64:t900s1:2027-01-02T19:00:00+09:00",
     "snapshots": {"123": "S64"}
   }
   ```

3. Codex Bot は Chief Bot チャットの本人回答と提示時リンク先を直接照合し、信頼できる保管先 `--evidence-dir` の下の `t900s1/123.json` に原本をバイト単位で保存する。同じ場所に回答の確認記録 `123.yes.json` を次の形で置く。「この SHA のまま」と指定されたら `head_only` は `true`。チャット確認は実行者が行う。保管先は PR やキュー作成側が書き換えられないようにし、キューから確認記録を作らない。

   ```json
   {
     "repo": "yusukefujiijp/ai-project", "number": 123, "card": "t900s1",
     "chat": "Chief Bot", "answer": "Yes", "approved_time": "2027-01-02T19:00:00+09:00",
     "snapshot": "S64", "head_only": false
   }
   ```

4. 同じ保管先と同じ版の Git・gh を使って照合する。POSIX 環境、Git の `merge-tree --write-tree`、一時領域への Git オブジェクト取得、GitHub API の参照が必要。実行するときは `--dry-run` を `--apply` に変える。

   ```sh
   python3 tools/merge_approved.py --repo yusukefujiijp/ai-project --dry-run \
     --queue queue.json --evidence-dir trusted --out result.json
   ```

`--approved` の直接指定では、新式に `--digests '{"123":"S64"}'` と `--evidence-dir trusted` が必要。複数の承認はカンマ区切りまたは JSON 文字列配列で、順序を保つ。CARD は `t565s2969` または `Chief-20261230-codex` など。承認日時は JST の `YYYY-MM-DDTHH:MM:SS+09:00`。未知版、欠落、同じ PR の重複（新旧混在を含む）、原本との不一致は全件の実行前に拒否する。

旧式 `N:SHA:CARD:承認日時`（SHA は7〜40桁）は14日間の併用終了時、**2027-01-16 23:59 JST まで**受け付ける。実行時刻で判定し、開始時の head 前方一致と同一実行内の従来の照合を守る。期限後の残件は新カードで聞き直す。旧 Yes から新式を作らない。

```sh
python3 tools/merge_approved.py --repo yusukefujiijp/ai-project --dry-run \
  --approved '168:894edab:t501s2599:2026-12-30T08:23:00+09:00'
```

## 結果

- 新式は提示時・開始時・更新後の全差分を唯一の merge-base から検証する。通常の UTF-8 テキストの追加・変更だけを扱う。空白だけの変更、特殊な変更、空差分、取得漏れは個別確認へ回す。`diff_changed` は再提示する。`differences` は最初の20か所についてファイルと空白を示す（· は空白、→ はタブ、␍ は CR、␊ は LF）。
- 新式の実行ではカード別の `123.updates.jsonl` に更新要求、検証済みの更新結果、squash 送信前の記録を順に残す。実行中は排他ロックを取る。この記録を保ったまま再開し、main の履歴、強制 push 等の有無、各回の親と無衝突の三者マージ結果を照合する。記録が途切れた更新は再送せず、現状を調べて証明できなければ再提示する。dry-run で行わない更新後の照合は「未確認」とする。
- 書き込み前の `gh_error` だけ、同じ承認で1回再試行する。CI 待ちや失敗は最終 head の CI が成功してから再照合する。ready 後も再確認し、squash に最終 head 全長を指定する。
- 結果は PR ごとに `--out`（既定は `merge_approved_result.json`）に保存する。スキップや親の確認失敗は終了コード 1。`branch_updated` が `unknown` なら更新結果が未確認。`merge_unconfirmed` はマージを再送せず PR と main の実状態を調べる。`parent_matches_main=false` はマージ済みの警告で、直前に確認した main と squash の親を照合できていない。

## テスト

```sh
python3 -m unittest tools.tests.test_merge_approved
```
