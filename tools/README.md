# PR 前のローカル検査

信頼できる作業コピーで、新しいファイルを対象ごとに `git add` してから、ルートで次を実行する。追跡対象は Git の索引から、ファイルの内容は作業コピーから読む検査がある。コミットと同じ内容で測るには未ステージの変更も確認する。

```sh
python3 tools/preflight.py
```

[各ワークフロー](../.github/workflows/)の検査と単体テストを最大4並列で実行する。完了順にコマンド名・秒数・出力を表示し、失敗があっても残る検査を続ける。終了コードはすべて通れば 0、検査に失敗すれば 1。負荷を抑える場合は `--jobs 1` で直列に戻せる。

`python3 -m unittest discover -s tools/tests` は、[Harness](../harness/README.md) の回帰テストも実行する。Python 3.12 以降と、`fcntl.flock` が使える POSIX 環境が必要。子プロセスで `harness/src` を読み込み経路に加え、`harness/tests` を探索する。共通検査では全体を1件として数え、失敗時は子プロセスの終了コードと出力を表示する。探索結果が0件の場合や全件スキップの場合も失敗とする。

これは修正箇所を早く知るための任意の手順。リモートへの書き込みは行わない。PR の最終コミットでの GitHub Actions の確認と[マージ条件](../ai/agents/ai-to-ai-communication/conventions/auto-merge.md)はそのまま適用する。ワークフローの Python コマンドを変更したら、[実行一覧](preflight.py)と[対応テスト](tests/test_preflight.py)も確認する。
