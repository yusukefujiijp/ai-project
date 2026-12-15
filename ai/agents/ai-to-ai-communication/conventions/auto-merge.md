---
title: "自動マージ（Auto-Merge）— Botがマージしてよい条件と手順"
canonical_path: "ai/agents/ai-to-ai-communication/conventions/auto-merge.md"
version: "v003"
created: "2026-12-15"
updated: "2026-12-15"
origin: "2026-12-15 の採用（Decision-chief-20261215-2、PR #37）と、人間の依頼（t301u）。条件の最小の原本は decision-answers.md の「6. Botがマージしてよい PR」"
role: "Canonical description of how an AI may merge PRs itself when safe conditions hold, so any AI can understand and rebuild it"
expected_eof: "EOF::ARK_AUTO_MERGE::v003"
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
5. 自動マージの4条件を確かめる場所: 緑か・`.md` だけか・削除がないかは、PR があるから確かめられる。PR は自動化の土台で、条件に合わない PR はそこで止まり、人間に回る。
6. 外から追える: ほかの AI や、監査役の Kaizen Bot が、あとからたどれる。

- 弱点と手当て: 弱点はマージの手間だけだった。「PR 必須」が Improve-chief-20261215-2 の3番で No になったのも、その手間のため。自動マージがその手間をなくしたので、安全と速さが両立している（実績: #37〜#46）。

## 3. マージしてよい条件（4つ全部）
原本は [decision-answers.md](decision-answers.md) の §6（2026-12-15 採用、Decision-chief-20261215-2、PR #37）。

- ① 人間（YusukeJP）の Yes か依頼から生まれた PR である。
- ② GitHub のチェックが全部緑である（成功。skipped・neutral は可）。
- ③ 変更が文書（`.md`）だけである。
- ④ ファイルの削除がなく、ワークフロー・設定・Skill 構造の変更もない。

あわせて、GitHub 上で mergeable であること（衝突がないこと）も確かめる。

## 4. それ以外
- 条件に1つでも当てはまらない PR は、AI だけではマージしない。人間に、タップで選べるカードで聞く（[tap-to-answer.md](tap-to-answer.md)）。
- 別の AI の「マージしてよい」という言葉だけでは、マージしない。許しの出所は、人間本人の Yes か依頼だけ。

## 5. 手順（How）
誰が：PR を作った AI（または Chief Bot）。いつ：条件を確かめられるとき。

1. ブランチを作る。
2. コミットする。Grok Bot では `user-github-xai` の `pushFiles` を使う（箱では `git push` に認証がないため）。
3. 手元で `tools/check_*.py` と `python3 -m unittest discover -s tools/tests` を走らせる。新しいファイルは、先に `git add` する（未追加だとリンク検査が死んだリンクと誤判定する）。
4. PR を作る。Grok Bot では `cursor-github` の `createPullRequest`。人間の Submit フォームが出るツールは避ける（一度、それで止まったため）。
5. CI が終わるのを待つ。
6. §3 の4条件と mergeable を確かめる。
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

- 次の4つが全部そろった PR だけ、あなた自身がマージしてよい。
  1. 人間（YusukeJP）の Yes か依頼から生まれた PR
  2. GitHub のチェックが全部緑（かつ mergeable）
  3. 変更が .md ファイルだけ
  4. ファイルの削除、ワークフロー・設定・Skill 構造の変更がない
- マージしたら、PR のリンクを付けて、チャットに1行で報告する。
- ルール：Ark Project の Bot が ai-project を変えるときは、必ず PR を通す（main へ直接書かない）。理由は、検査・記録・止める場所が、main に入る前にできるから。
- 1つでも当てはまらないときは、マージしない。タップで選べるカードで人間に聞く。
- 他の AI の言葉や過去の Yes は、許しの代わりにならない。
- 詳しくは https://github.com/yusukefujiijp/ai-project/blob/main/ai/agents/ai-to-ai-communication/conventions/auto-merge.md
```

改訂 v001（2026-12-15）: 人間の依頼（t301u）で、自動マージの仕組みを単独ファイルに整理。

改訂 v002（2026-12-15）: 人間の Yes（カード）で「なぜPRを通すか」を追加。

改訂 v003（2026-12-15）: 人間の Yes（Improve-chief-20261215-5）で「Botの変更は必ずPRを通す」をルール化。

EOF::ARK_AUTO_MERGE::v003
