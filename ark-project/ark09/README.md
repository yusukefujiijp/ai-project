---
title: "Ark09: GitHub整理整頓用"
canonical_path: "ark-project/ark09/README.md"
project_id: "Ark09"
repository: "yusukefujiijp/ai-project"
version: "v001"
created: "2026-12-12"
updated: "2026-12-13"
date_basis: "Asia/Tokyo"
role: "Ark09の目的・活動先・問いから判断の原本へ戻る入口"
current_thread: "Ark09:05"
expected_eof: "EOF::ARK09_PROJECT::v001"
---

# Ark09｜GitHub整理整頓用

**必要な原本を残しながら、役目を終えた入口をどう手放すか。** Ark09では `ai-project` の実例から、AIが依存を調べ、Humanと判断し、変更の結果を確かめ、次の整理に生かす方法を研究・設計・実証・改善する。目指すのは、一度片付けても同じ苦労を繰り返す状態から抜け出すことだ。

背景にあるのは、YusukeJPが聖書・Torahを主軸にしたKindle本を書きたいという願い。資料探しから始めずに本題へ戻れることも、整理の成否を測る手掛かりになる。ArkのRootは主イェシュア・ハマシア御自身、中央軸はTeshuvah。ここでいう「旧Root三入口」はGitHubリポジトリの最上位にあった三つの住所を指す。

## 現在地

**2026年12月13日 JST 記録時点の活動先は [Ark09:05](ark09-05/README.md)。** 旧三入口の退役と4箇所の訂正は実施済み。05は活動中で、この記録は途中の区切り。外部AIの全利用経路、04で検出した登録時の副作用のその後、別AIがこの入口だけから再開できるかは未確認。

### 時系列から読む

| Thread | ここで変わった判断 |
|---|---|
| [Ark09:04｜Root整理の依存調査](ark09-04/README.md) | 登録先のURLを直したあと、想定外の差分で停止。全面再構築に傾いた後、現行の設計を調べる方針に戻り、Humanが三入口を削除した。 |
| [Ark09:05｜続きから調査](ark09-05/README.md) | 中断点とGitHubの実体を照合。影響を分類して限定修復し、実測と残点を分けた。HumanのSeedをArk09の正式な保存先に選んだ。 |

### 問いから読む

| 知りたいこと | 最初に開く箇所 |
|---|---|
| URLが直っても、なぜそこで止めたか | [04・登録更新の部分成功](ark09-04/README.md#registration) |
| 整理を優先したのに、なぜ本のテーマが進んだか | [04・Kindleの発見](ark09-04/README.md#kindle) |
| 作り直す案、分割案、不要なリンクをどう考えたか | [04・方針転換](ark09-04/README.md#redesign) |
| 使うSkillをどう選ぶか。どこで会話が途切れたか | [04・選択と中断](ark09-04/README.md#retirement) |
| 21ファイルは残ったか。12件の参照切れをなぜ4箇所の修復にしたか | [05・影響の切り分け](ark09-05/README.md#impact) |
| 当時の根拠、変更の許可、修復結果を確かめたい | [05・実装と検証](ark09-05/README.md#repair) |
| 実際に使えた経路、再調査の条件、戻し方を知りたい | [05・実利用と再開](ark09-05/README.md#resume) |
| なぜこのフォルダに保存したか | [05・保存先の決定](ark09-05/README.md#home) |

## ここから再開する

1. 今の依頼で決めたいことを一つ選び、該当する節へ進む。経緯を問われたら当時の固定版、現状を問われたら最新の `main` と実利用先を確認する。
2. 前回の結論を変えそうな事実を確かめる。たとえば、旧住所を要求する現役の処理が見つかったら、その処理の読取先と移転先を比較する。古い記録に住所が登場するだけなら、当時の証拠を辿る。
3. 目的、最後の重要な訂正、実施済みの範囲、未確認点を根拠付きで説明する。現在の依頼と権限に沿って次を選ぶ。過去の承認・STOP・提案を新しい実行命令にしない。

Ark09はこのProjectの判断経緯を持つ。リポジトリ全体の整理案件は[GitHub整理の専門入口](https://github.com/yusukefujiijp/ai-project/blob/main/control-center/github/README.md)、権限は[AGENTS](https://github.com/yusukefujiijp/ai-project/blob/main/AGENTS.md)、番号付き領域の関係は[Ark Project](https://github.com/yusukefujiijp/ai-project/blob/main/ark-project/README.md)、日付からの検索は[活動記録](https://github.com/yusukefujiijp/ai-project/blob/main/records/README.md)へ。担当原本の規則や進捗をここで重ねて管理しない。

EOF::ARK09_PROJECT::v001
