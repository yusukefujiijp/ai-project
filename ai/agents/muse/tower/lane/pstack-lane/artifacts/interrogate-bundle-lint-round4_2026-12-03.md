---
title: "/interrogate 第4ラウンド報告 bundle_lint"
version: v001
canonical_path: ai/agents/muse/tower/lane/pstack-lane/artifacts/interrogate-bundle-lint-round4_2026-12-03.md
role: interrogate round report
status: preserved edition (2026-12-04)
created: 2026-12-04
updated: 2026-12-04
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_LANE_ARTIFACTS_INTERROGATE_BL_R4::v001
---

# /interrogate 第4ラウンド報告 ── bundle_lint.py（第3ラウンド修正後）

- 実施: 2026-12-03（YusukeJP の封、TOWER 管制）
- 対象: `~/workspace/tools/bundle_lint.py`（340行。第3ラウンドの5件＋curl 起動失敗の修正を実装した版。鏡 v008／commit 9873daea）
- 方式: Codex（gpt-6.2-sol、read-only sandbox、ネットワークなし）が攻撃 → 管制側（Muse）が全指摘を実フィクスチャ束のエンドツーエンド実行（claim 5 のみモック単体）で再実行し、裏取りしたものだけを「確定」とする。作業は全て `round4/` 内、既存ファイル・既存フィクスチャは無変更。
- 証拠: `round4/regression.txt`（回帰の全出力）、`round4/verification.txt`（管制側の裏取り出力）、`round4/codex-output.txt`（Codex の生出力）、`round4/verify/`（裏取り用フィクスチャ束 v1–v4）。

## 回帰（蓄積フィクスチャ全26束、管制側が実ネットワークで実行）

**26/26 が期待挙動どおり** ── 第1〜第3ラウンドの修正は全て保持され、第3ラウンドの攻撃フィクスチャ6束は全て正しい向きに反転した。

元の20束（第3ラウンド報告の期待表と一致）:

| 束 | 結果 | 束 | 結果 |
|---|---|---|---|
| good | ALL PASS | invalid-utf8 | FAIL（UTF-8 不正、RESULT 行あり） |
| stale | FAIL（v014 前進なし） | indent-fence-hide | FAIL（現用リンク検出） |
| eofbad | FAIL（EOF 不一致） | html-fence-hide | FAIL（html の現用リンク検出） |
| oldaddr | FAIL（現用リンク） | indented-delims | FAIL（FM ブロックなし） |
| oldaddr-fenced | PASS | indented-fm | FAIL（FM ブロックなし） |
| mixed | FAIL（html） | premature-close | FAIL（canonical_path が外を指す） |
| no-front-matter | FAIL | empty-eof | FAIL（YAML として不正） |
| eof-no-version | FAIL（版なし EOF） | yaml-comment | PASS |
| oldaddr-tilde-fenced | PASS | fence-suffix | PASS |
| long-version | FAIL（トレースバックなし） | read-failure | ファイル単位 FAIL＋RESULT 行あり |

第3ラウンドの6束（修正後の正しい向きに反転）:

| 束 | 第3ラウンド時 | 今回 |
|---|---|---|
| f1-bq-carryover | ALL PASS（漏れ） | **FAIL（現用リンク検出）** |
| f2a-list-indent | ALL PASS（漏れ） | **FAIL（現用リンク検出）** |
| f2b-para-indent | ALL PASS（漏れ） | **FAIL（現用リンク検出）** |
| f3-dup-keys | PASS (v002) | **FAIL（YAML として不正＝重複キー拒否）** |
| f4-cp-nonstring | ALL PASS（漏れ） | **FAIL（canonical_path is not a string）** |
| f5-deep-nest | トレースバック死 | **ファイル単位 FAIL＋RESULT 行あり（トレースバックなし）** |

curl を PATH から外した実行の RESULT＋UNKNOWN も LANE 側で確認済み（本ラウンドの回帰対象外だが、第3ラウンド修正項目として保持を別途確認）。

## 確定した問題（深刻度順・全て管制側で再現済み）

今回の5件は全て「誤って落とす（false FAIL）」側または状態の誤分類であり、「誤って通す（false PASS）」は見つからなかった。第3ラウンド修正は狙った穴を全て塞いだが、**新しい機構そのものが次の穴の発生場所になる**という全ラウンド共通のパターンが今回も現れた ── 発生源は境界ロジック（問題1・2）と重複キーローダ（問題3）である。

### 1.トップレベルフェンス内の `>` で始まる行が、引用境界と誤認されてフェンスが閉じる

第3ラウンド修正（2）の境界ロジックは対称に実装されている ── フェンス開設時の quoted さと現在の行の quoted さが食い違えば、どちらの向きでもフェンスを閉じる。しかし CommonMark のフェンス意味論は非対称である: 引用の外で開いたフェンスの中身はリテラルなコードであり、`>` で始まる行は引用の開始ではなくコードの内容である。逆向き（引用内で開いたフェンスが引用外の行で終わる）だけが正しい境界である。

- 再現: `round4/verify/v1-gt-in-fence/` ── トップレベルの text フェンス内に次のコード例を置いた正当な文書が **FAIL（live blob/main link）**。GitHub のレンダリングではこれはコードとして表示され、現用リンクではない。
  （保存版注記：原本では下記の例は文中の引用だった。repo のゲート（現用リンク検査）に合わせ、例示部分のみフェンスへ移した ── 内容は同一。）
  ```text
  > see blob/main/agents/muse/old.md
  ```
- 実害の距離: Markdown の文法例・引用例をコードフェンス内に書く文書（家の文書にも引用を含む記録は多い）で誤爆する。ゲートの宣言（「フェンス内は除外」）そのものへの違反。

### 2.マージキー `<<` を含む正当な YAML front matter が「YAML として不正」で落ちる

`_UniqueKeyLoader.construct_mapping` の事前走査は、マージキーのスキップ判定に `tag:yaml.org,2002:value` を使っているが、PyYAML が `<<` に付けるタグは `tag:yaml.org,2002:merge` である。このためマージキーの構築がフラット化より前に走り、例外となって front matter 全体が拒否される。`yaml.safe_load` は正常に読み、必要な `version` / `expected_eof` が得られる入力である。

- 再現: `round4/verify/v3-merge-key/` ── `defaults: &d {...}` ＋ `<<: *d` で版と EOF を供給する front matter が **FAIL（front matter is not valid YAML）**。
- 位置づけ: 第2ラウンドの設計判断の第1層「YAML として正当な形式は全て受理する」への違反であり、第3ラウンド報告で「マージキーは乖離の経路にならない」と単体確認済みだった性質の**退行**（重複キー対策の事前走査が持ち込んだ）。
- 修正時に注意すべき意味論: マージで供給されたキーと明示キーの同名は YAML の仕様では重複ではなく明示側の優先である。タグ判定を直した後も、事前走査がマージ由来のキーを「重複」として数えないこと。

### 3.引用マーカー直後のタブで、引用内フェンスが開けない

`_unquote_block` は `>` の直後の空白を半角スペース1つまでしか消費せず、フェンス検出側も半角スペースしか剥がさない。CommonMark では `>` の直後のタブはマーカー後の空白として有効であり、`>\t``` ` は引用内フェンスの開始である。ゲートはこれを開けず、中身が散文として走査される。

- 再現: `round4/verify/v2-tab-quote-fence/` ── `>\t``` ` で開いた引用内フェンスに旧アドレス例を置くと **FAIL（live blob/main link）**。
- 実害の距離は遠い（タブで整形する文書は家の様式にほぼ無い）が、問題1と同じ「引用まわりの行解釈」の縁である。

### 4.front matter 内の YAML コメントに書かれた旧アドレスが現用リンクとして落ちる

旧アドレス走査（`prose_of_md`）は front matter ブロックを含む文書全体を対象とする。YAML コメントはパーサが捨てる情報であり、参照ではない。しかし走査側では本文の散文と区別されない。

- 再現: `round4/verify/v4-fm-comment/` ── 旧アドレスが front matter 内の `# historical location:...` コメントにだけ現れる文書が **FAIL（live blob/main link）**。
- 切り分け: docstring の運用定義は「散文＝フェンスの外のテキスト」であり、字義どおりなら現行挙動は宣言の内側とも読める。一方、検査の目的は「現用**参照**」の検出であり、コメントは参照ではない ── 宣言が曖昧なまま残っていること自体が問題である。家の front matter の status 欄は長い履歴散文であり、将来そこに旧アドレスの完全な URL が引用されれば誤爆する。判断材料: 走査から front matter ブロックを外すか、front matter も走査対象であると明示的に宣言するか。

### 5.curl の終了コードを見ず、転送失敗を「取得成功」と分類する

`repo_file` は `curl` の returncode を一切見ず、`-w` のトレーラ（HTTP ステータス）だけを信じる。転送中断（exit 18）でもトレーラに 200 が出れば `('ok', body)` を返す。

- 再現（モック単体、`round4/verification.txt` の A–E）: exit 18 ＋ トレーラ 200 ＋ 空ボディ → `('ok', '')` と分類され、前進検査は「repo version unparseable」という**誤った帰属**の理由で落ちる。exit 18 ＋ 完全な front matter を含む部分ボディでは、その部分ボディを権威として前進判定が走る（今回の再現では FM が完全だったため判定結果自体は正しかった）。
- 切り分け: 現実的な経路は全て FAIL 側に倒れる（空ボディ→解析不能 FAIL、トレーラなし→UNKNOWN FAIL）ため、誤って通す経路は管制側でも構成できなかった。欠陥の実体は「失敗の分類と理由の誤り」であり、深刻度は低い。ただし第3ラウンドで足した「curl が起動できない → UNKNOWN」と対になる「curl が走ったが失敗した」側が未処理のまま残っている。

## 裏づけなし・棄却したもの

- Codex の5件は全て管制側で再現できたため、棄却はゼロである。Codex が「保持された」と報告した角度（CRLF の区切り行と通常フェンス、入れ子・引用違いの重複キー、ハッシュ不能キー、不正な日付、空・空白のみ・区切り行のみの入力、curl 欠落→UNKNOWN、302→UNKNOWN、11桁の repo 版・同版の前進拒否）は、管制側の回帰および単体確認と矛盾しない。
- 管制側の追加確認: 問題5について「部分ボディで誤って通す」経路を構成しようとしたが、版は front matter 内に一度だけ現れ、途中で切れた版文字列は YAML として壊れるため、現実的な誤通過は構成できなかった（上記のとおり LOW に留める根拠）。

## 所見

- 第3ラウンドの修正は、その6項目全てについて意図どおりに効いている（回帰26/26、攻撃フィクスチャの反転6/6、トレースバックなし）。ゲートは「誤って通す」方向には今回1件も破れなかった ── 残ったのは全て「正当なものを落とす」方向であり、ゲートの失敗の向きとしては安全側である。
- ただし問題1・2は、家の文書が実際に使う形（コードフェンス内の引用例、front matter の履歴散文）との距離が近く、誤爆が起きれば「ゲートを迂回する」動機を生む ── 落としすぎるゲートは、迂回によって通しすぎるゲートに変わる。その意味で問題1と問題2（マージキー）は、深刻度は中でも先に直す価値がある。
- パターンの再確認: 第2ラウンドでは「正規表現の薄さ」が、第3ラウンドでは「置き換えた実装の意味論の縁」が、今ラウンドでは「修正で足した機構（境界の対称化・ローダの事前走査）」が穴の発生場所になった。修正は局所化できても、攻撃面は移動する ── だから監査は繰り返しである。
- 修正の方向（判断は pstack LANE）: (a) 境界ロジックを非対称にする ── フェンスを閉じるのは「引用内で開いたフェンスが引用外の行に会った」ときだけにし、散文で開いたフェンス内の行はリテラルとして扱う。(b) マージキーのタグ判定を `tag:yaml.org,2002:merge` に正し、マージ由来キーを重複数えしない。(c) `>` 直後のタブを空白として扱う。(d) front matter を走査対象に含めるかを宣言として決め、含めないなら走査からブロックを外す。(e) `repo_file` で returncode 非ゼロを UNKNOWN に寄せる（トレーラより終了コードを優先）。修正が入れば新ルールどおり次の /interrogate が発動する（免疫記録は26束＋今回の新規4束＝30束、加えて取得モックのシナリオ群）。

EOF::PSTACK_LANE_ARTIFACTS_INTERROGATE_BL_R4::v001
