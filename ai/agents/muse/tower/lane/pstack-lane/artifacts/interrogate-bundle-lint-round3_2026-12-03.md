---
title: "/interrogate 第3ラウンド報告 bundle_lint"
version: v001
canonical_path: ai/agents/muse/tower/lane/pstack-lane/artifacts/interrogate-bundle-lint-round3_2026-12-03.md
role: interrogate round report
status: preserved edition (2026-12-04)
created: 2026-12-04
updated: 2026-12-04
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_LANE_ARTIFACTS_INTERROGATE_BL_R3::v001
---

# /interrogate 第3ラウンド報告 ── bundle_lint.py（PyYAML 書き換え後）

- 実施: 2026-12-03（YusukeJP の封、TOWER 管制）
- 対象: `~/workspace/tools/bundle_lint.py`（261行。第2ラウンドで PyYAML 化・形式別リンク走査・桁数上限・読み取り捕捉を実装した版）
- 方式: Codex（gpt-6.2-sol、read-only sandbox）が攻撃 → 管制側（Muse）が全指摘を実フィクスチャで再実行して裏取りしたものだけを「確定」とする。作業は全て `round3/` 内、既存ファイル・既存フィクスチャは無変更。

## 回帰（既存フィクスチャ全20束、管制側が実ネットワークで実行）

**20/20 が期待挙動どおり** ── 第1・第2ラウンドの修正は全て保持されている。

| 束 | 結果 | 束 | 結果 |
|---|---|---|---|
| good | ALL PASS | invalid-utf8 | FAIL（RESULT 行あり） |
| stale | FAIL（前進なし） | indent-fence-hide | FAIL（現用リンク検出） |
| eofbad | FAIL（EOF 不一致） | html-fence-hide | FAIL（html の現用リンク検出） |
| oldaddr | FAIL（現用リンク） | indented-delims | FAIL（FM ブロックなし） |
| oldaddr-fenced | PASS | indented-fm | FAIL（FM ブロックなし） |
| mixed | FAIL（html） | premature-close | FAIL（canonical_path が外を指す） |
| no-front-matter | FAIL | empty-eof | FAIL（YAML として不正） |
| eof-no-version | FAIL（版なし EOF） | yaml-comment | PASS（実パーサがコメントを読む） |
| oldaddr-tilde-fenced | PASS | fence-suffix | PASS |
| long-version | FAIL（トレースバックなし） | read-failure | ファイル単位 FAIL＋RESULT 行あり |

注: read-failure 束の locked.md は現在パーミッションが戻されているため「FM なし」の FAIL として出たが、ファイル単位で処理され RESULT 行が出る契約は確認できた（OSError 経路そのものは第2ラウンドで単体確認済み）。

## 確定した問題（深刻度順・全て管制側の実フィクスチャで再現済み）

### 1. インデント4以上の「散文」が無条件にコードとして除外される

`prose_of_md` は行頭空白が4以上でフェンス外の行を一律に「インデントコード」として落とす。しかし CommonMark では、(a) リスト項目の継続段落は項目本文の一部であり散文、(b) 段落の継続行はインデントコードでは割り込めない（段落が続く限り散文）。

- 再現A（リスト継続行）: `round3/f2a-list-indent/` ── リスト項目の継続行（4空白）に置いた現用リンクが見えず **ALL PASS**。
- 再現B（段落継続行）: `round3/f2b-para-indent/` ── 段落の継続行（4空白）に置いた現用リンクが見えず **ALL PASS**。

宣言済みの既知制限は「リスト内フェンス」であって、リスト内の**散文そのもの**が消えることは宣言の射程を超えている。家の文書はリストを多用するため、実害の距離が近い。

### 2. 引用ブロック内のフェンス状態が、引用の外の散文まで飲み込む

`_unquote_block` で接頭辞を剥がした後、文書全体で単一のフェンス状態を回す。引用ブロック内で開いたフェンス（閉じ忘れ、あるいは引用内でのみ閉じる形）は、引用が終わった後の通常の散文まで「コードの中」として扱う。

- 再現: `round3/f1-bq-carryover/` ── 引用内で ``` を開いた後、引用外の散文に置いた現用リンクが見えず **ALL PASS**。

### 3. 深く入れ子になった YAML で RecursionError が漏れ、ゲートがトレースバックで死ぬ

`parse_front_matter` が捕捉するのは `yaml.YAMLError` のみ。再帰上限を超える入れ子は `RecursionError`（RuntimeError 系）となり、ファイル単位の FAIL にも RESULT 行にも到達しない。第1・第2ラウンドで確立した「ゲートは落ちず、RESULT 行は常に出る」という契約への違反。

- 再現: `round3/f5-deep-nest/`（入れ子深さ2000のフローマッピング）→ `RecursionError: maximum recursion depth exceeded`、RESULT 行なし、exit 1。

### 4. YAML の重複キーを静かに受理する（後勝ち）

PyYAML の `safe_load` は重複キーをエラーにせず最後の値を採用する。ゲートはそれをそのまま使うため、`version` を2回宣言したファイルが、どちらの版で検査されたのか宣言なしに通る。

- 再現: `round3/f3-dup-keys/` ── `version: "v001"` と `version: "v002"` を併記し、EOF を v002 に合わせると **PASS (v002)**。先勝ちで読む人間・道具とは食い違う。
- 付随確認: マージキー `<<: *anchor` とエイリアスは、ゲートが解決後のマッピングを一貫して読むため、それ自体は乖離の経路にならない（管制側の単体確認）。曖昧さの実体はリテラルな重複キーの方。

### 5. canonical_path が文字列でないと検査自体が消える

`str_of` は「キーが無い」と「文字列でない値」をどちらも None に畳み、呼び出し側は None なら canonical_path 検査を省略する。version / expected_eof には型違いへの拒否分岐があるのに、canonical_path だけ非対称。

- 再現: `round3/f4-cp-nonstring/` ── `canonical_path: ["agents/muse/r3-cp.md"]`（リスト形式で新アドレスの外）でも **ALL PASS**。文字列で同じ値を書けば FAIL になる（premature-close 束で確認済み）。

## 裏づけなし・棄却したもの

- エイリアス展開による指数的メモリ膨張（いわゆる billion laughs）: Codex 自身が「判断できない」とし、管制側の所見でも、ゲートは構築されたオブジェクトを複写・直列化しない（参照共有のまま）ため、現実的な経路とは見なさない。確定したのは問題3の再帰深さの方。
- Codex の部分は正常系の確認のみ（version_of が int/bool/None を拒否すること、advance_problem の三状態）で、管制側の回帰と一致した。

## 所見

第2ラウンドの書き換えは、前ラウンドの列挙された穴を全て塞ぎ、回帰も完全に保持した。今回見つかったのは、置き換えた先の新しい実装の意味論の縁である:

- **散文抽出は「行単位の近似」のまま**: フェンスは CommonMark 化したが、コンテナ（リスト・引用）とインデントコードの相互作用は行単位の状態機械では表せない。問題1・2はどちらも「ブロック構造をコンテナとして扱っていない」ことに由来する同型の問題。
- **実パーサを入れたことで、攻撃面が「パーサの意味論」へ移った**: 重複キー・再帰深さは、正規表現時代には存在しなかった種類の入力である。パーサ採用は正しかったが、「YAMLError だけ捕まえればよい」という前提が残った。
- 修正の方向（判断は pstack LANE）: 散文抽出への本物の Markdown ブロック解析の導入は大きな変更で、現実解は (a) インデントコード除外を「段落・リストの継続でないことが確実な場合」に狭める、(b) フェンス状態を引用ブロックの範囲に閉じる、(c) parse_front_matter の捕捉を RecursionError 等へ広げてファイル単位 FAIL に寄せる、(d) 重複キーを検出するカスタムローダ、(e) canonical_path の型違いを「なし」と区別する、あたりが候補。修正が入れば新ルールどおり次の /interrogate が発動する（免疫記録は20束＋今回の6束）。

EOF::PSTACK_LANE_ARTIFACTS_INTERROGATE_BL_R3::v001
