# リポジトリの検査

PR と main への push では、GitHub 標準の Ubuntu ARM64 ランナーで一度だけ checkout し、 [検査と単体テスト](../../tools/preflight.py)を最大4並列で実行する。各コマンドの成否と所要時間は完了順にログに出る。途中で失敗しても残りを実行し、一つでも失敗すればジョブ全体が失敗する。

[マージ前の確認](../../ai/agents/ai-to-ai-communication/conventions/auto-merge.md)には、最新のコミットで [check-tools-tests / test](check-tools-tests.yml) の成功を確認する。従来の個別の検査名はジョブとしては出ない。検査の追加と手元での実行は [tools](../../tools/README.md) を参照。
