# Codex Bot 実行役（runner）の正本

実装の正本はこのフォルダの [runner.py](runner.py)（起動・待ち行列）と [append_mode.py](append_mode.py)（追記処理）です。直すときはここを直し、マージ後に両方を box の `/workspace/codex-bot/` へ反映します。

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

通常の修正では、新しい `codex/YYYYMMDD-...` ブランチに push して下書き PR を作ります。追記モードでは、既存の下書き PR に1コミットだけ足します。起動には次の3引数が必須です。

`python3 /workspace/codex-bot/runner.py --append-pr <N> --expect-head <sha> --jobs <jobs.json>`

- `--append-pr` には、同じリポジトリの `codex/` ブランチから `main` に向けて開いている下書き PR の番号を指定します。fork は対象外です。
- `--expect-head` には、事前に確認した PR の head SHA（先頭から16進数で7〜40桁）を指定します。開始時に PR とリモートの head を照合し、push 直前にも下書き状態・ブランチ・head が変わっていないか確かめます。不一致なら push しません。
- `--jobs` には、空でない `prompt` を持つジョブ1件だけを入れた JSON ファイルを指定します（例：`[{"prompt":"README の誤字を直す"}]`）。`auto` は使えません。

検査に通ると、確認した head を唯一の親とする1コミットを作り、対象ブランチへ fast-forward で push します。push 後はリモートの head が新しいコミットと一致し、PR が下書きのままかを確認します。

## 安全の決まり（変わらないもの）

- どちらのモードでもマージしない。`main` への push と強制 push は禁止。PR は下書きだけ。
- Codex 使用率 90% 以上で止まる。Codex にトークンやサンドボックスのネットワークは渡さない。
- 開いている PR が触っているファイルには手を出さない。追記モードでは追記先の PR だけを除く。

## テスト

```bash
python3 -m unittest discover -s ai/agents/grok-bot/codex-bot/tests
```

偽の codex・gh と、一時フォルダの bare リポジトリを使います。GitHub にも本物の Codex にもつなぎません。テスト用に `CODEX_BOT_CODEX` と `CODEX_BOT_REMOTE` で codex の場所とリモートを差し替えられます。

## box への反映手順

マージ済みの変更が `origin/main` にあることを確認し、リポジトリのルートで次を実行します。動いている runner は止めず、ロックが空くまで待ちます。すでにあるファイルを退避してから、両ファイルを同じコミットから反映します。`state/`、バックアップ、トークンはコピーしません。

```bash
(
  set -e
  repo=$PWD
  rev=$(git log -1 --format=%H origin/main)
  mkdir -p /workspace/codex-bot/state
  cd /workspace/codex-bot
  exec 9>state/runner.lock
  flock 9
  backup=$(mktemp -d ./backup.XXXXXXXX)
  for file in runner.py append_mode.py; do
    if [ -f "$file" ]; then cp -p "$file" "$backup/"; fi
    git -C "$repo" show "$rev:ai/agents/grok-bot/codex-bot/$file" > "$file.new"
  done
  chmod +x runner.py.new
  mv append_mode.py.new append_mode.py
  mv runner.py.new runner.py
  python3 -m py_compile runner.py append_mode.py
  python3 -c 'from append_mode import run'
  python3 runner.py --queue-status
)
```

両ファイルの文法検査と追記処理の読み込みが成功し、待ち行列が JSON で表示されれば確認完了です。`--queue-status` だけでは `append_mode.py` を読み込みません。追記処理が「append_mode.py がありません」（終了コード 2）で止まったら、両ファイルが同じフォルダにあるか確認します。
