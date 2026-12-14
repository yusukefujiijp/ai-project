---
title: "改善表（Improve）— 実験版"
canonical_path: "ai/agents/ai-to-ai-communication/conventions/improve-table.md"
version: "v001"
created: "2026-12-15"
updated: "2026-12-15"
origin: "2026-12-15 の実験としての採用（YusukeJP の依頼）。判断表（decision-answers.md）とは別の表として単独ファイルにした"
role: "Experimental table format for deciding what to fix, starting from facts that actually tripped someone"
expected_eof: "EOF::ARK_IMPROVE_TABLE::v001"
---

# 改善表（Improve）— 実験版

## これは何か
- 実際につまずいた事実から、「何を直すか」を人間に決めてもらう表。
- 判断表（Decision）とは別物。判断表は、出された案に Yes／No を出す表。改善表は、起きた事実から出発する。
- 人間が「改善表は？」と聞いたとき、または同じつまずきを2回見たときに出す。

## 名前
- `Improve-<Bot名>-<YYYYMMDD>-<n>`（例：Improve-chief-20261215-2）

## 形（表の上の2行と6つの列）
- 1行目：`種類：改善表（Improve）＝実際につまずいた事実から「何を直すか」を決める表。判断表（Decision）とは別物。`
- 2行目：`答えると起きること：Yes の行の直しだけを実行する。No・未回答は何も変えない。`

| # | 気づき（事実：いつ・どこで・何が＋リンク1つ） | 直し方 | 代償 | 手間 | Yesで許すこと |
|---|---|---|---|---|---|

- 気づき：推測ではなく事実だけを書く。PR・コミット・ログなど、確かめられる場所へのリンクを1つ添える。
- 直し方：頭に「減らす：」か「足す：」を付ける。減らす案を先に考える。
- 代償：その直しで何が増えるか、誰が待つことになるか。なければ「なし」。
- 手間：小＝1ファイル・数行、中＝数ファイル、大＝設定や仕組みの変更。
- Yesで許すこと：Yes で実行してよい範囲を、具体的に1つ書く。
- 行は1〜3行まで。

## 終わりの固定文（判断表と同じ）
Yesが許すのは、この表のこの行に書いた範囲だけです。表の提示、過去のYes、Next Queryの提示は許しではありません。No・未回答は何も動かしません。

## 答え方
- 判断表と同じ（All Yes／All Yes, 2 No／All No など）。
- タップで答えられるカードで出す。詳しくは [tap-to-answer.md](tap-to-answer.md)。

## 実験のルール
- 3回使ったら見直す。重い列や守られない決まりは削る。続かない形より、続く形を選ぶ。

## 例
| # | 気づき | 直し方 | 代償 | 手間 | Yesで許すこと |
|---|---|---|---|---|---|
| 1 | 2026-12-15、3か所が v004 の DESIGN-LAW.md を「v003」と引用していた（[PR #35](https://github.com/yusukefujiijp/ai-project/pull/35)） | 減らす：版数を消してリンクだけにする | なし | 小 | その3か所だけ直す PR を1本作る |

改訂 v001（2026-12-15）: 新規。改善表の標準を単独のファイルにした（実験版）。

EOF::ARK_IMPROVE_TABLE::v001
