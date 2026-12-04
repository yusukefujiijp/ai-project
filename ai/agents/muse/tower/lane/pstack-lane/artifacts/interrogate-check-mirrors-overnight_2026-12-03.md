---
title: "/interrogate 夜間ラウンド報告 check_mirrors"
version: v001
canonical_path: ai/agents/muse/tower/lane/pstack-lane/artifacts/interrogate-check-mirrors-overnight_2026-12-03.md
role: interrogate round report
status: preserved edition (2026-12-04)
created: 2026-12-04
updated: 2026-12-04
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_LANE_ARTIFACTS_INTERROGATE_CM_NIGHT::v001
---

# /interrogate 監査報告 ── check_mirrors.py（鏡の新鮮度チェッカー）

- 実施: 2026-12-03 未明（夜間タスク、YusukeJP 承認済み）
- 対象: `~/workspace/pstack-port/check_mirrors.py`（87行、pstack-backup の鏡がローカル原本と一致するかを比較し MATCH/DRIFT を出す検証器）
- 方式: /interrogate ── Codex（gpt-6.2-sol、read-only sandbox）が攻撃し、管制側（Muse）が全指摘を実フィクスチャで再実行して裏取りしたものだけを「確定」とする
- 制約の遵守: 完全 read-only。実ファイルの変更・repo への push は一切なし。作業は全て `~/workspace/codex-experiment/interrogate-mirrors/` 内（作業コピー、fixture HOME、file:// の模擬 repo）
- 証拠ファイル: `baseline.txt`（実物の基準実行）、`verification.txt`（管制側の再実行ログ全件）、`fixtures/`（模擬ツリー）、`check_mirrors_fixture.py`（RAW のみ file:// に向けた同一ロジック）

## ベースライン（実物をそのまま実行）

全29項目 MATCH、`RESULT: ALL MATCH`、exit 0（`baseline.txt` に記録）。現行の実データでは健全。以下は全て「壊れた入力・失敗した取得・想定外の形式」に対する挙動の問題である。

## 確定した問題（深刻度順・全て管制側の再実行で裏づけ済み）

### 1. 取得失敗が「一致」になり得る ── fetch は成否も HTTP ステータスも見ない

`fetch()`（11–13行）は `curl -sL` の標準出力だけを受け取り、終了コード・標準エラー・HTTP ステータスを全て捨てる。

- 再現A（鏡が repo から消え、ローカルが0バイト）: `fixtures/repo/poteto-mode.md` を削除し、対応ローカルを0バイトにして実行 → **`MATCH router poteto-mode` … `RESULT: ALL MATCH`、exit 0**。鏡が存在しないのに「全て一致」。
- 再現B（鏡が消え、ローカルは非空）: 同じ削除のみ → `DRIFT router poteto-mode`。つまり取得失敗は UNKNOWN ではなく DRIFT として報告される（問題6と連動）。
- 実ネットワークでの機構確認: 存在しない鏡名への `curl -sL https://raw.githubusercontent.com/.../no-such-file-xyz.md` は本文 `404: Not Found` を返し **curl の終了コードは 0**。404 本文が「鏡の内容」として比較に使われる。ステータスを確認するコードは存在しない。
- 部分応答（転送途中の切断で stdout がローカルと偶然一致する破片を返す場合）も同じ理由で MATCH になり得る（Codex がメモリ内差し替えで再現、管制側も機構に同意）。

docstring は「Exit code 0 when all match, 1 when any drift/unknown」と謳い、UNKNOWN という状態を用意しているのに、取得失敗はその状態に到達しない。**宣言の化石化の典型例**（後述）。

### 2. rule-table は表本体を全削除しても MATCH

77行目以降の rule-table 検査は、双方の全文に固定7見出し文字列が「含まれているか」だけを見る。行の説明文・列・順序・ルールの追加削除は一切見ない。

- 再現: 鏡 `rule-table.md` を7見出しだけのファイルに置換 → **`MATCH rule-table`、`RESULT: ALL MATCH`**。規則文が全て消えても「一致」。

他の26項目＋2項目が本文の完全一致を要求する中で、この項目だけ検査の強さが桁違いに弱い。docstring の「Compares each pstack-backup mirror against its local original」という宣言とも釣り合っていない。

### 3. renderer-smoke / bundle-lint は「最初のコードブロック」しか見ない

65行目・72行目は正規表現の最初の一致だけを抽出して比較する。鏡の末尾に同じフェンス種別の**別の**ブロックが追加されても見えない。

- 再現: `renderer-smoke.md` 末尾に `print("different")` の ```python ブロックを、`bundle-lint.md` 末尾に同じく ````python ブロックを追加 → **両項目とも MATCH、RESULT: ALL MATCH**。鏡の中に矛盾する第2のスクリプトが紛れても検出できない。

### 4. 検査対象は固定29件 ── リスト外の鏡は存在しないものとして扱われる

比較対象は手書きの `pairs`（26件）＋特殊3件に固定。repo 側に新しい鏡が増えても、リストに足さない限り永遠に検査されない。docstring の「**each** pstack-backup mirror」という宣言はこの固定範囲を明示していない。

- 再現: `fixtures/repo/unlisted.md`（内容 "repo version"）と対応ローカル（内容 "local version"、中身が違う）を追加 → 出力に unlisted の行は現れず **`RESULT: ALL MATCH`**。ズレているペアが目の前にあっても無言で通る。
- なお実 repo 側に現在リスト外の鏡ファイルが実在するかは、本タスクでは未確認（repo の一覧取得は管制側の通常手段で可能だが、今回の確定範囲はフィクスチャ内の挙動まで）。

### 5. 特殊3項目のローカル欠損でゲート全体がトレースバック死する

通常項目のローカル読み取りは try/except で UNKNOWN を出す（53–57行）が、renderer-smoke（63行）、bundle-lint（70行）、rule-table の AGENTS.md（78行）の読み取りには例外処理がない。

- 再現A: `fixtures/home/workspace/tools/renderer_smoke.py` を削除 → 通常項目の MATCH 行を出した直後に **FileNotFoundError のトレースバックで停止、RESULT 行なし**。
- 再現B: `fixtures/home/AGENTS.md` を削除 → bundle-lint まで進んで同じくトレースバック死。
- 終了コードは 1 で、通常の「DRIFT あり」の 1 と区別できない。どの項目で何が起きたかも分からない。bundle_lint 第2ラウンドの「1ファイルの読み取り失敗が全体を止める」と同じクラスで、通常項目側だけ直っている非対称な状態。

### 6. 取得失敗は全項目 DRIFT になり、UNKNOWN は一度も出ない

- 再現: RAW を存在しないディレクトリに向け全 fetch を失敗させる → **29行全て DRIFT、`RESULT: 29 DRIFT/UNKNOWN`、UNKNOWN 行は0件**。
- docstring は個別行を「MATCH or DRIFT」と宣言しつつ終了コードの説明では unknown に触れており、宣言同士も実装とも揃っていない。運用上の害: 「ネットワークが落ちている」のか「本当に29件全部ズレた」のか、出力だけでは判別できない。パニックの向きが悪い（全部ズレた、に見える）。

### 7. 改行の正規化が非対称で、同じ本文でも DRIFT になる

鏡側 `mirror_body` は前後の改行を `.strip('\n')` で落とすが、ローカル側 `local_body` は末尾だけ `.rstrip('\n')`。さらに鏡側はバイト列を UTF-8 デコードするだけで CRLF を保持し、front matter 除去の正規表現も LF 前提。

- 再現A: ローカル本文の**先頭**に LF を1個追加（本文自体は同一）→ `DRIFT router poteto-mode`。
- 再現B: 鏡の全 LF を CRLF に変換（意味内容は同一）→ `DRIFT router poteto-mode`（FM が剥がれず、改行コードも残るため二重にズレる）。

「同じ内容なのにズレている」という false DRIFT は、検証器への信頼を静かに蝕む（bundle_lint のチルダ囲み false fail と同族）。

### 8. EOF マーカーの値は比較対象外

鏡末尾の `EOF::` 行は値ごと除去されるため、マーカーの値（版番号等）が変わっても検出しない。

- 再現: 鏡の `EOF:: fixture end` を `EOF:: DIFFERENT` に置換 → `MATCH router poteto-mode`、`RESULT: ALL MATCH`。

マーカーは「除去するための目印」と割り切るなら現行が正しく、版の同一性まで担わせるなら false MATCH。仕様として言語化されていない点だけが問題。

## 裏づけなしの指摘（Codex 申告・管制側で確定できなかったもの）

- 実際の HTTP 404 応答そのものを使った false MATCH の実演: Codex の sandbox から実ネットワークに出られず、管制側は「404 本文＋curl exit 0」という機構までを実測で確認した。404 本文がローカルと一致する形の完全な実演はしていない（現実には 404 本文が任意のローカル本文と一致する確率はほぼなく、実害経路は問題1の「取得失敗＋空ローカル」「部分応答」の方）。
- 実 repo にリスト外の鏡ファイルが現時点で実在するか（問題4の現実発生 여부）: 未確認。

## 所見 ── 「宣言の化石化」の観点から

このスクリプトの最大の特徴は、**docstring の宣言と実装の間に、静かなずれが3層ある**ことだ。

1. 「each mirror を比較する」── 実装は固定29件の手書きリスト。宣言は全称、実装は列挙。
2. 「drift/**unknown** で exit 1」── UNKNOWN は通常項目のローカル読み取り失敗でしか発生せず、最も起きやすい失敗（取得失敗）は DRIFT に化ける。
3. 「mirror と original を比較する」── rule-table だけは本文比較ではなく見出しの存在確認であり、宣言の強さと検査の強さが釣り合っていない。

いずれも「嘘をつくコード」ではない。書かれた時点では宣言と実装は一致していたはずで、その後の運用（項目の追加、特殊項目の後付け）が宣言を置き去りにした ── 版の化石化と同族の、宣言側の化石化である。対策の方向は bundle_lint の修正で確立した型と同じ: (a) 取得は成否とステータスを見て、失敗は UNKNOWN と名指しする（静かに化けさせない）。(b) 宣言を実装に合わせて書き直すか、実装を宣言に合わせて強くするか、どちらかを束で決める。(c) 特殊項目の例外処理を通常項目と対称にする。

なお健全な点も記録する: ベースラインは全29件 MATCH で、日常の新鮮度チェックとしての実務は今日も果たされている。問題は全て「失敗の仕方」と「端の入力」におけるもので、通常運用の検出力を否定するものではない。

## 次の一手（提案・未封）

修正は本タスクの範囲外（検査と報告まで）。直す場合は pstack LANE の束として: fetch の成否/ステータス確認と UNKNOWN の一貫化、特殊項目の例外処理の対称化、rule-table 検査の強さの判断（本文比較に寄せるか、見出し確認であることを宣言に明記するか）、リストの網羅性の担保（repo 一覧との突合か、宣言の書き換えか）。修正が入れば新ルールどおり /interrogate が再発動し、今回のフィクスチャ群がそのまま回帰集合になる。

EOF::PSTACK_LANE_ARTIFACTS_INTERROGATE_CM_NIGHT::v001
