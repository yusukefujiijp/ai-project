---
title: "x-html-thumbnail"
version: v002-candidate
updated: 2026-12-30
---

# x-html-thumbnail

## 用途

完成HTMLを、Xのフィードで題材と見せ場が伝わるサムネイル画像につなぐ。使うときは [SKILL.md](SKILL.md) へ進む。起動と枚数はSKILL.md、制作中の判断は [サムネイル制作基準](references/thumbnail-design.md) が持つ。

## 起動Query

候補版を試すときは、このQueryの末尾に完成HTMLを添える。共有原本を取得できない環境では、同じ候補一式の `SKILL.md` と `references/thumbnail-design.md` も添付する。任意のX本文は、入力として分かる形で添えられる。

```text
【x-html-thumbnail: 完成HTMLからXポスト用のサムネイルを作る】
宛先：このQueryをHumanが直接入力するThreadのCurrent AI
Query Version：v002-candidate
Mode：候補版によるX向けサムネイル制作・比較。

- x-html-thumbnail の SKILL.md と制作基準が同じ候補一式として添付されていれば、その組を優先してください。
- 同一版の組がそろわない場合は、main の先頭コミットのSHAを一度だけ確定し、次の両URLの main を同じSHAに置き換えて共有原本を取得してください。添付と共有原本を混ぜないでください。
  - SKILL.md https://github.com/yusukefujiijp/ai-project/blob/main/skills/x-html-thumbnail/SKILL.md
  - 制作基準 https://github.com/yusukefujiijp/ai-project/blob/main/skills/x-html-thumbnail/references/thumbnail-design.md
- Skillを直接利用できない場合も、まず SKILL.md を全文読み、§3の順に完成HTMLと枚数を確認してください。制作前に、制作基準が同じ候補一式または同じリビジョンの x-html-thumbnail 用であることを照合し、冒頭から末尾の EOF::X_HTML_THUMBNAIL_DESIGN まで全文を読んで適用してください。
- 必須Source、読取順、Identity、Binding、Exact EOFを守り、取得・表示切れは未読箇所から回収してください。必須資料や完成HTMLを取得できない場合、または両資料が同じ版だと確認できない場合は、影響する制作を保留し、未確認範囲・制作への影響・最小の回復方法を示してください。
- 末尾の完成HTMLから、Xポスト用のサムネイルを指定枚数で作ってください。X本文も与えられた場合は、画像と組み合わせて確認してください。各案の狙いと確認範囲、推奨理由、代替テキストを添えてください。採用はHumanが判断します。

枚数: 複数
HTML:
```

## 実作例 『エージェント管理の古典』

[公開HTMLの固定版](https://github.com/yusukefujiijp/agent-output-management/blob/65b21c41239e4174fd7ff4b97aa6001190ecb0ac/index.html) の「評価」は、速度と品質を一緒に見るという関係を扱っている。既存のサムネイルA・B・Cは、この見せ場を異なる構図で見せた静止画候補。元画像は三案とも1774×887px。縦横比を保って同じ320×160pxで見比べた。

- **A（速度と品質を見るエージェント管理(1).png）**。大きな共通枠に「速度」「品質」が並ぶ。320px幅でも主見出しが一行で読め、二つの語を大きく追える。二項目を一組として見せたいときに向く。
- **B（速度と品質を見る評価カード.png）**。中央に寄せた枠の右上に発光点がある。320px幅でも主見出しと両ラベルが読め、発光点が見える。中央の図に目を運ぶきっかけを置いた案。
- **C（速度と品質を見るエージェント管理.png）**。見出しを左、二つのラベルをまとめた図を右に置く。320px幅では主見出しが「速度と品質を」「見る」の二行に分かれ、右側の両ラベルが読める。文章と図を左右に見せる案。

この三案は構図探索で、枠の大きさ、配置、光の置き方も一緒に変わっている。たとえばBを残して発光点の強さを比べる回は、構図・文字・枠の位置をそろえ、発光点だけを変える。A・B・Cの結果はこのHTMLと観察幅にひも付ける。次の題材では、そのHTMLから見せ場と構図を考える。

## このSkillを三点で構成する理由

このSkillは、完成HTMLからXポスト用のサムネイルを作るためのもの。同時に、Arkで専用Skillを育てるとき、短い入口から詳しい制作基準にたどり着けるかを確かめるモデルケースでもある。

入口と詳細を分け、詳細の正本を一つにする考え方は、既存のSNS投稿Skillを参考にした。このSkillの仕事に沿って改訂する制作Promptは、同梱の `references/` に置く。独立した仕事や複数のSkillが実際に同じ基準を必要とするときは、ルートの `prompts/` が共有原本の候補になる。[構成の比較元](https://github.com/yusukefujiijp/ai-project/blob/main/skills/write-social-post/README.md)

観察するのは、元の会話を知らないAIが同じ版の制作基準へ到達できたか、その判断が候補の差や推奨理由に現れたか、Humanの訂正を受けたときに適切な文書へ戻れたか。採用した構図や作風は事例として記録し、他のSkillに持ち帰るときは、再現した利点と成立条件を添える。

## 前後の担当

- 入力となる単一HTMLの生成は [disposable-html](https://github.com/yusukefujiijp/ai-project/blob/main/skills/disposable-html/SKILL.md) が担当する。
- このSkillは完成HTMLを根拠に、画像の制作、比較、採用候補の引き渡しまでを扱う。
- 完成した成果をGitHubへ配置する回は [Artifact → GitHub](https://github.com/yusukefujiijp/ai-project/blob/main/prompts/artifact-to-github.md) へつなぐ。X投稿の実行と、画像添付またはリンクカードの表示確認は、採用後の公開工程で扱う。

改訂 v002-candidate（2026-12-30）: Codex Bot の下書き提案（マージは人間の判断待ち）。起動Queryに両資料の共有原本URLを加え、同一版の添付を優先すること、共有原本を同じコミットから取得すること、取得・照合できない場合の保留条件を明記した。
