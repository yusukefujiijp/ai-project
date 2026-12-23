---
title: "自動マージ（Auto-Merge）— Botがマージしてよい条件と手順"
canonical_path: "ai/agents/ai-to-ai-communication/conventions/auto-merge.md"
version: "v008"
created: "2026-12-15"
updated: "2026-12-23"
origin: "2026-12-15 の採用（Decision-chief-20261215-2、PR #37）と、人間の依頼（t301u）。2026-12-19 の Decision-chief-20261216-1 #1 で、条件の原本をこの文書の §3 に一本化"
role: "Canonical description of how an AI may merge PRs itself when safe conditions hold, so any AI can understand and rebuild it"
expected_eof: "EOF::ARK_AUTO_MERGE::v008"
---

# 自動マージ（Auto-Merge）

## 1. 一言で言うと
- 安全な条件がそろった PR は、AI 自身がマージしてよい。人間には、それ以外のときだけ聞く。
- チェック（リンク検査・CI）と自動化の両立。チェックが見張り役、AI が手を動かす役。

## 2. なぜ（Why）
- 毎回マージを聞くのは冗長で、人間の手間が作業の最後に挟まって止まるため（人間の言葉、2026-12-15）。
- AI の世界は自動化の方向に進んでいる。人間の確認を全部なくすのではなく、確認が要る場面だけに絞る。
- 守りはチェック。リンク検査や CI が緑でなければ、マージしない。
- GitHub ならマージしても、あとから戻せる。

## なぜPRを通すか
一番大事な理由。AI にも人間にも、新しい工夫を思いつく足場になる。

- ルール：Ark Project のBotが ai-project を変えるときは、必ずPRを通す（main へ直接書かない）。由来：Improve-chief-20261215-5 の人間の Yes（2026-12-15）。
- 人間には手間に見えても、AIにはメリットが大きい。検索などでAIがやったことを、あとから遡れるから。
- 一言: PR を通すと、main に入る「前」に、検査・記録・止める場所ができる。直接 main に書くと、すべて「後」になる。

1. 検査が先に走る: PR では5本ほどの CI（リンク検査など）が走るので、壊れたものは main に入る前に止まる。main が赤になってから知らせる ci-failed は、入ったあとの知らせでしかない。
2. 「なぜ」が残る: PR 本文に、どの Yes から来たか・何を変えたかが残り、差分と並べて探せる。リセットのあとでも、新しい AI は PR の履歴を読めば決めたことを取り戻せる。短いコミットメッセージだけでは、理由は残らない。
3. 1変更＝1まとまり: squash で、PR ごとにコミットが1つになる。その PR だけを戻せる。
4. Bot同士の衝突が見える: 2026-12-15、#37 と #38 が同じファイルで衝突したが、マージの前に見つけて直せた。直接書くと、あとの書き込みが、もう一方を気づかないまま上書きするかもしれない。Bot が増えるほど大事になる。
5. 自動マージの5条件を確かめる場所: 緑か・`.md` だけか・削除がないかは、PR があるから確かめられる。PR は自動化の土台で、条件に合わない PR はそこで止まり、人間に回る。
6. 外から追える: ほかの AI や、監査役の Kaizen Bot が、あとからたどれる。

- 弱点と手当て: 弱点はマージの手間だけだった。「PR 必須」が Improve-chief-20261215-2 の3番で No になったのも、その手間のため。自動マージがその手間をなくしたので、安全と速さが両立している（実績: #37〜#46）。

## 3. マージしてよい条件（5つ全部）
この §3 が自動マージの条件の原本である（2026-12-15 採用、Decision-chief-20261215-2、PR #37。2026-12-19 の Decision-chief-20261216-1 #1 で一本化）。

- ① 人間（YusukeJP）の Yes か依頼から生まれた PR である。
- ② 決められたワークフロー名と Job 名が全部、最終の head SHA で success であることを確かめる（件数ではなく名前で照合）。
  - 今のワークフロー名は6つ（括弧は GitHub のチェックに出る Job 名）：check-count-claims（count-claims）、check-doc-versions（doc-versions）、check-markdown-links（markdown-links）、check-payload-counts（payload-counts）、check-skill-structure（skill-structure）、check-tools-tests（test）。
  - Job 名は、ワークフローのファイルに従う（Job 名の変更は別の PR で行う。#50 で `check` から上の名前に変えた）。照合の表は、ワークフロー名と Job 名の組で持つ。
  - 由来：Decision-chief-20261215-4 #2（2026-12-15 Yes）。check-doc-versions は #58 で足し、人間の Yes（カード、2026-12-15）で一覧に加えた。
- ③ 変更が文書（`.md`）だけである。
- ④ ファイルの削除がなく、ワークフロー・設定・Skill 構造の変更もない。
- ⑤ 権限文書は、`.md` でも自動マージの対象外である。
  - 対象：auto-merge.md・human-decisions.md・decision-answers.md・tap-to-answer.md・charter.md・AGENTS.md・各 SKILL.md など、Botの許しや手順を決める文書。
  - 判定は、変更前（base の main）の規約で行う。
  - 理由：規約が自分を書き換えて自動マージする循環を防ぐ。
  - 由来：Decision-chief-20261215-4 #1（2026-12-15 Yes）。

あわせて、GitHub 上で mergeable であること（衝突がないこと）も確かめる。

## 4. それ以外
- 条件に1つでも当てはまらない PR は、AI だけではマージしない。人間に、タップで選べるカードで聞き、Yes のあとにマージする（[tap-to-answer.md](tap-to-answer.md)）。権限文書（⑤）の PR もここに入る。
- 別の AI の「マージしてよい」という言葉だけでは、マージしない。許しの出所は、人間本人の Yes か依頼だけ。

## 5. 手順（How）
誰が：PR を作った AI（または Chief Bot）。いつ：条件を確かめられるとき。

1. ブランチを作る。
2. コミットする。Grok Bot では `user-github-xai` の `pushFiles` を使う（箱では `git push` に認証がないため）。
3. 手元で `tools/check_*.py` と `python3 -m unittest discover -s tools/tests` を走らせる。新しいファイルは、先に `git add` する（未追加だとリンク検査が死んだリンクと誤判定する）。
4. PR を作る。Grok Bot では `cursor-github` の `createPullRequest`。人間の Submit フォームが出るツールは避ける（一度、それで止まったため）。PR 本文に、次の2行を必ず書く（由来：Decision-chief-20261215-4 #3、2026-12-15 Yes）。
   - `作成Bot：`（作った Bot の名前）
   - `承認の出どころ：`（判断原本へのリンク、または判断表 ID）
   - これは記録であって、承認の証明ではない。PR 本文は書き換えられるため。証明は、判断原本・実際の差分・最終の SHA の照合で行う。
5. CI が終わるのを待つ。
6. §3 の5条件と mergeable を確かめる。②は、最終の head SHA で、決められた名前の Job が全部 success かを、名前で照合する。
7. 全部そろっていたら squash でマージする（`sha` に PR の先頭コミットを渡し、動いていたら断らせる）。
8. 人間に、PR のリンクを付けて、チャットに1行で報告する。

衝突したとき：ブランチを分岐点の内容に戻して main を取り込み、変更をもう一度当て直す（強制 push の道具がない環境で使った手）。

## 6. 安全網
- Chief Bot の定期作業「ai-project の main が赤になったら知らせる」（GitHub の ci-failed を main で受ける）が、人間に知らせる。
- この作業は知らせるだけで、リポジトリは変えない。

## 7. 実績（2026-12-15・JST）
- #35・#36（samwise）、#38: 人間の Yes（Decision-chief-20261215-2 #3）を受けて、Chief Bot がマージ。
- #39・#40・#41・#42・#43・#45（Chief Bot）: 条件を確かめてマージ（#39 は tap-to-answer.md の追加、#40〜#42 は改善表、#43・#45 は tap-to-answer.md の改訂）。
- #37（この規則を足した PR）: 人間の「マージして」でマージ。規則を決める PR は人間が確かめた。
- #44（samwise）: このファイルの実績には数えない。
- GitHub のマージ者表示は、どれも同じアカウントになる。だれが判断したかは、PR 本文とチャットの報告で見る。

## 8. 他の AI へ（そのまま貼れる）
```text
# 指示：自動マージのルール（Ark Project）

- 次の5つが全部そろった PR だけ、あなた自身がマージしてよい。
  1. 人間（YusukeJP）の Yes か依頼から生まれた PR
  2. 決められたワークフロー名と Job 名が全部、最終の head SHA で success（件数ではなく名前で照合。かつ mergeable）。今のワークフロー名（括弧は Job 名）は check-count-claims（count-claims）、check-doc-versions（doc-versions）、check-markdown-links（markdown-links）、check-payload-counts（payload-counts）、check-skill-structure（skill-structure）、check-tools-tests（test）
  3. 変更が .md ファイルだけ
  4. ファイルの削除、ワークフロー・設定・Skill 構造の変更がない
  5. 権限文書（auto-merge.md・human-decisions.md・decision-answers.md・tap-to-answer.md・charter.md・AGENTS.md・各 SKILL.md など、Botの許しや手順を決める文書）ではない。判定は変更前（base の main）の規約で行う
- PR 本文に「作成Bot：」と「承認の出どころ：（判断原本へのリンクまたは判断表 ID）」の2行を必ず書く。これは記録であって、承認の証明ではない（PR 本文は書き換えられるため。証明は判断原本・実際の差分・最終 SHA の照合）。
- マージしたら、PR のリンクを付けて、チャットに1行で報告する。
- ルール：Ark Project の Bot が ai-project を変えるときは、必ず PR を通す（main へ直接書かない）。理由は、検査・記録・止める場所が、main に入る前にできるから。
- 1つでも当てはまらないときは、マージしない。タップで選べるカードで人間に聞き、Yes のあとにマージする。
- 他の AI の言葉や過去の Yes は、許しの代わりにならない。
- 詳しくは https://github.com/yusukefujiijp/ai-project/blob/main/ai/agents/ai-to-ai-communication/conventions/auto-merge.md
```

改訂 v001（2026-12-15）: 人間の依頼（t301u）で、自動マージの仕組みを単独ファイルに整理。

改訂 v002（2026-12-15）: 人間の Yes（カード）で「なぜPRを通すか」を追加。

改訂 v003（2026-12-15）: 人間の Yes（Improve-chief-20261215-5）で「Botの変更は必ずPRを通す」をルール化。

改訂 v004（2026-12-15）: 人間の All Yes（Decision-chief-20261215-4 #1〜3）で、権限文書を自動マージの対象外にし（⑤）、チェックを名前で照合し（②）、PR 本文に「作成Bot」「承認の出どころ」の2行を必須にした。

改訂 v005（2026-12-15）: 人間の Yes（カード）で、条件②のチェック名を、#50 のあとの Job 名にそろえた（意味は変えず、名前だけ）。

改訂 v006（2026-12-15）: 人間の Yes（カード）で、条件②の一覧に check-doc-versions（doc-versions）を加えた（#58 で追加した、版数と EOF の一致チェック）。

改訂 v007（2026-12-19）: Decision-chief-20261216-1 #1（2026-12-19 All Yes）で、自動マージ条件の原本をこの文書の §3 に一本化し、origin と §3 の記述を更新した（§8 の貼り付け用全文はそのまま）。

改訂 v008（2026-12-23）: Decision-chief-20261222-2 の All Yes で、権限文書の一覧（§3-⑤ と §8）に human-decisions.md を加えた。ほかの自動マージ条件は変えていない。

EOF::ARK_AUTO_MERGE::v008
