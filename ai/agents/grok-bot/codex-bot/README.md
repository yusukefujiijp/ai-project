# Codex Bot 実行役（runner）の正本

このフォルダの `runner.py` が正本です。実際に動くのは box の `/workspace/codex-bot/runner.py` で、リポジトリの外にあります。直すときはここを直し、マージのあとで box へ反映します。

## 待ち行列（2026-12-30 追加）

- `runner.lock` が使用中のとき、新しい起動（`--jobs <file>` など）は失敗しません。依頼を `state/queue/pending/` に JSON 1つで積み、`queued <id> label=<名前> ahead=<前の件数>` の1行を出して終了コード 0 で戻ります。
- JSON には `queued_at`（時刻）、`label`、`args`（起動時の引数）、`jobs_data`（jobs ファイルの中身の写し）が入ります。写しを持つので、あとで元の jobs ファイルが変わっても積んだときの内容で動きます。
- 実行中の runner は、自分の依頼を終えてロックを外す前に、待ち行列を古い順（ファイル名の時刻順）に処理します。待ち行列が空になるか、ブレーキ（Codex 使用率 90%、上限到達、使用量が読めない、`--pace` の今日の分、シグナル停止）に当たるまで続けます。ブレーキで残った依頼は `pending/` に残り、次に runner が起動されたときに古い順で処理されます。そのとき新しい起動も後ろに並びます。
- ロックを外したあとにもう一度ロックを取り、残っていれば処理します。積んだ側も、積んだ直後にロックが取れたら処理します。これで「処理し終えた直後に積まれた依頼」が取り残されません。
- 取り出しは `pending/` から `running/` への rename（原子的）です。終わった依頼は `done/`、終了コードが 0 以外なら `failed/` に移ります。途中で runner が落ちて `running/` に残った依頼は、次の処理のときに `interrupted/` へ移し、二度は実行しません。
- `--enqueue`：空いていても、先に並んでいる依頼があれば後ろに並びます。
- `--queue-status`：`pending` / `running` / `done` / `interrupted` / `failed` の一覧を JSON で出します。
- `--usage` はロックを取らないので、これまでどおりすぐ返ります。

## 追記モードの入口

- `--append-pr <N> --expect-head <sha>` は、同じフォルダの `append_mode.py` を呼びます。`append_mode.py` がないときは「append_mode.py がありません」と出して終了コード 2 で止まります。
- `append_mode.py` は別の PR（追記モード）で足します。

## 安全の決まり（変わらないもの）

- マージしない。main に push しない。PR は下書きだけ。既存ブランチの上書きや強制 push はしない（通常の push は新しい `codex/YYYYMMDD-...` ブランチだけ）。
- Codex 使用率 90% 以上で止まる。Codex にトークンやサンドボックスのネットワークは渡さない。
- 開いている PR が触っているファイルには手を出さない。

## テスト

```bash
python3 -m unittest discover -s ai/agents/grok-bot/codex-bot/tests
```

偽の codex・gh と、一時フォルダの bare リポジトリを使います。GitHub にも本物の Codex にもつなぎません。テスト用に `CODEX_BOT_CODEX` と `CODEX_BOT_REMOTE` で codex の場所とリモートを差し替えられます。

## box への反映手順

1. この PR がマージされたあと、`/workspace/codex-bot/state/runner.lock` が空くのを待ちます（`flock -n /workspace/codex-bot/state/runner.lock true` が成功すれば空き）。動いている runner は止めません。
2. 古い runner を退避します：`cp -p /workspace/codex-bot/runner.py /workspace/codex-bot/runner.py.bak-$(date +%Y%m%d-%H%M)`
3. マージ済みの main から写します：`git -C <repo> show origin/main:ai/agents/grok-bot/codex-bot/runner.py > /workspace/codex-bot/runner.py.new && mv /workspace/codex-bot/runner.py.new /workspace/codex-bot/runner.py && chmod +x /workspace/codex-bot/runner.py`
4. 文法を確かめます：`python3 -m py_compile /workspace/codex-bot/runner.py && python3 /workspace/codex-bot/runner.py --queue-status`
5. `state/`、バックアップ、トークンは写しません。
