# リポジトリの検査

PR は各 workflow が個別に実行される。[マージ条件](../../ai/agents/ai-to-ai-communication/conventions/auto-merge.md)で照合する workflow 名と job 名は各 YAML を参照する。

`main` への push では `check-tools-tests` の `test` が一度の checkout で全検査と単体テストを順に実行する。個別の失敗はこの job のログに出る。途中の検査が失敗しても残りを実行し、一つでも失敗すれば job が失敗する。

手元でも新規ファイルを `git add` してから、リポジトリ直下で `bash tools/run_checks.sh` を一度実行すれば同じ結果をまとめて確認できる。検査を追加するときは、引数なしで実行できる `tools/check_*.py` と対応する PR 用 workflow を一緒に追加する。
