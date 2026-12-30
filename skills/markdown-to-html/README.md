---
title: "Markdown to HTML"
version: v002
updated: 2026-12-29
scope: "markdown-to-htmlの説明・起動Query・形成と確認記録"
---
# Markdown to HTML

既存Markdownの内容・出典・関係を保ち、辿りやすいHTML閲覧版を作る個人Skillです。呼出し名は `$markdown-to-html`、表示名は「Markdown to HTML」を維持します。Markdownを編集原本、HTMLを派生した閲覧版として扱い、本文の要約・意味変更やWeb公開を自動的に含めません。

## 起動Query（Copy & Paste）

```text
$markdown-to-html スキルを使い、現在の依頼・会話・添付資料で指定されたMarkdownを、内容と出典・関係を保った、読みやすく辿りやすいHTML閲覧版にしてください。

スキルを直接利用できない場合は、次の共有SKILL.mdを全文読んで適用してください。取得・表示が途中で切れたら未読箇所から末尾まで回収してください。必須資料を取得できない場合は、未確認範囲・影響・最小の回復方法を示してください。
https://github.com/yusukefujiijp/ai-project/blob/main/skills/markdown-to-html/SKILL.md

現行SKILL.mdに従い、対象のMarkdown全文を確認してください。Markdownを編集原本、HTMLを閲覧用の派生版として扱い、本文・引用・数値・不確実性、表・図・脚注・リンクの意味と対応を保持してください。

SKILL.mdを読んだだけでスキルの登録や実行用ファイルの取得が済んだとみなさず、選んだ変換方法に必要な環境と資源を確認してください。標準経路ではPython 3とPandocが使えるか確かめ、同梱の scripts/render.py、assets/reader.css、assets/reader.js を元の相対配置で揃えてください。原文にヘブライ文字があれば、assets/fonts/ 内の NotoSerifHebrew.ttf と完全な OFL.txt も必要です。Mermaidを描画する場合は、版を固定して確認した公式配布バンドルと完全なライセンスを別途用意してください。

文書の用途と私のFeedbackを踏まえ、構成・文字組み・余白・目次・表や図の見せ方などは、あなたの判断と工夫に委ねます。スマートフォンの縦画面を重視し、内容を十分に読めて、必要な箇所へ自然に移動できる形にしてください。必要な工夫を選び、操作や装飾は本文を読む目的に合わせてください。

原文との対応、表示、主要な操作を確認し、実際に確認できた範囲と未確認の点を区別してください。完成したHTMLを現在の依頼に沿う保存先へ保存し、開けるリンクを提示してください。通常の設計判断はAI側で進め、対象の特定や内容の意味に関わる重要な不足だけを確認してください。
```

## 形成と確認記録

以下は[移管前のHub固定版](https://github.com/yusukefujiijp/ai-project/blob/369b5f1f287d212848def6121a2ad374aa3e2d77/skills/README.md#markdown-to-html-entry)から引き継いだ記録です。「今回」「本入口」「共有ファイル数」「未確認」は各記録の当時の範囲を表します。現在の利用手順は[SKILL.md](SKILL.md)を確認し、後続の観測・Human Correctionを優先します。保存・登録・本文取得と、自然な選択・実利用の効果を区別します。

**形成と判断の訂正。** 2026-10-17の対話で、YusukeJPは初期の二つのSkillがGitHubへ未共有だったことは意図的ではなく、当時の保存仕様が未確定だった可能性を説明しました。前者はHuman報告、後者は経緯の仮説です。今回、登録側の履歴で2026-10-07 01:22 JSTの改訂「Simplify Markdown reading editions and preserve Hebrew rendering」を確認しました。既定の余分な操作を減らす方針、条件付きのヘブライ語フォント・RTL、文書別CSSの入口が既にあり、「初期から未更新」とは扱いません。作成当初の日付・本文は未確定です。[Ark00:01:03の固定Handoff](https://github.com/yusukefujiijp/ai-project/blob/d523f016305b5cc8893ab24277a503ba016ca36c/ark-project/ark00-01/ark00-01-03/handoff.md)にも、Markdownを原本としてHTML閲覧版へつなぐ方向が記録されています。方向の記録があったことと、Skill一式が共有されていたことは別です。

今回のAI評価では、内容を保ちながら読みやすくする中核と最近の簡素な設計は継承する価値があります。頻繁に使われているというHuman報告だけで品質を実証済みにせず、実物と挙動を確認しました。改訂前の八ファイルは[確認時点の保存版](https://github.com/yusukefujiijp/ai-project/tree/fd8186dff992681bc5d23cc57fa83d5b5aad34a0/skills/markdown-to-html)へ残します。これは2026-10-17に観測した版であり、作成時の原本とは称しません。

**今回の改訂。** 隔離した入力で、診断レポートの保存先にMarkdown原本またはHTML出力を指定すると上書きされること、予約prefixのある見出しのID変更後に原文のリンクが切れることを再現しました。HTML・診断レポート・入力資源の衝突を、シンボリックリンク／ハードリンクを含めて書込前に拒否し、見出し変更後のリンクを前方参照・衝突・URLエンコードされたfragmentも含めて再接続しました。生成時の診断と、内容比較・ブラウザ確認が別であることも本文へ明示しました。表示用CSS・JavaScript・フォント・アイコン・表示設定は保持しています。

共有対象は、SKILL.md、agents/openai.yaml、scripts/render.py、scripts/test_render.py、assets/reader.css、assets/reader.js、assets/icon.svg、assets/fonts/NotoSerifHebrew.ttf、assets/fonts/OFL.txtの九ファイルです。検証用ブラウザ、Mermaid配布物、日本語の検証用フォント、生成した例示HTMLはSkillへ追加していません。旧配置の一括整理、別Skillの改訂、Web公開は対象外です。

**確認範囲。** 形式検査と、Pandocを使う隔離回帰テスト13件が通過しました。期待回答・元会話を渡さない独立文脈でも、実際に日本語ノートを変換し、内容照合25項目、ブラウザ31項目、コードのキーボード横スクロール、配色5組を確認しました。表の全セル、同じ脚注の二往復、Unicode結合文字、数式、コード、原文の「未測定」を保持しています。その独立生成後に入力資源保護を追加したため、最終helperによる再生成が検証済みHTMLとバイト一致することも別途確認しました。

主作業では、画像、数式、正常なMermaid図と意図的な構文不正を含む別文書を確認しました。Chromium 153.0.8010.0、幅320・390・1280pxで、ページ全体の横はみ出し、文書内リンク、目次、脚注、図の失敗表示、実際のヘブライ語フォント使用、キーボード、印刷用表示、JavaScript無効時の本文保持を確認し、代表画面を目視しました。ネットワークを切った生成HTMLの確認では外部リソース要求はありませんでした。実スマートフォン、Safari・Firefox、スクリーンリーダー、全Markdown方言、全入力の印刷、主観的な読みやすさの改善効果は未検証です。

**保存と取得の確認（2026-10-17）。** [共有更新 commit `c8dda67`](https://github.com/yusukefujiijp/ai-project/commit/c8dda6797308b8c91a8a8db30bfc6f719ffdc2f0)で、九ファイルと本入口をmainへ保存しました。Remoteから再取得し、本文・コード・設定・ライセンス・画像・フォントの全バイト、および本入口の全文一致を確認しました。改訂前の八ファイルも固定保存版のtreeとblobを照合し、改訂前に固有の本文・helperと、改訂後と同一blobの六資源を再取得して一致を確認しました。

新しい登録物を作らず、既存の同じ登録物へ反映しました。登録先Remoteでも九ファイルのバイト一致を確認しています。継続中の会話のSkill読取経路では旧本文が返る一方、新しい独立文脈では登録済みSkillから改訂本文を末尾まで取得できました。取得本文と共有固定版は、正規化・空白除去なしで全文一致しました（10,654文字／UTF-8 bytes、blob `7e23808bbea068730786f4fcb137be9aa1080b84`、SHA-256 `40725ff20721e95583e138e48e13a485c3451038dcc5bb5cefeba976dd98751d`）。旧本文が返った原因、全会話への反映時点、実際のSkill選択UI、自然発動、全環境での動作は、この保存・取得確認から断定しません。

## 読む先・更新する先

使い方とコピー用QueryはこのREADME、実行時の判断・手順は[SKILL.md](SKILL.md)、UIの表示・起動設定は[agents/openai.yaml](agents/openai.yaml)が所有します。Queryを専用フォルダへ分けず、このREADMEで保守します。[Skills Hub](../README.md)は一覧と共有・配布の共通方針への入口です。形成史は必要な時に参照し、通常利用の追加必読にはしません。

2026-10-20、Humanの承認に基づき、Hubに集まっていた個別の説明・Query・記録をこのREADMEへ移しました。この移管から新たな挙動検証・環境への反映・実利用効果を認定しません。

2026-12-29、Codex Bot の下書き提案（マージは人間の判断待ち）。起動Queryに共有原本URL、全文読解と取得切れの回収手順、変換に必要な資源の案内をまとめました。
