---
title: "Slack × Codex Cloud — #ark-codex のセットアップと読み取り試験"
canonical_path: "ai/agents/grok-bot/slack/codex-setup.md"
version: "v002"
created: "2026-12-30"
updated: "2026-12-31"
role: "Slack Bot の依頼から Chief Bot への結果中継までを試す手順"
expected_eof: "EOF::ARK_GROK_BOT_SLACK_CODEX_SETUP"
---

# Slack × Codex Cloud のセットアップ

**目標**　arkprojecttalk の `#ark-codex` に Slack Bot が読み取り依頼を1回投稿し、同じスレッドに返った Codex Cloud の結果を Chief Bot が Slack Bot から1行で受け取る。

2026-12-30 10:46 JST の依頼元報告では、チャンネルと Slack Bot は用意済みで、連携アプリは未導入。導入と試験は未実施。公式手順はメンバーによる依頼を説明している。**Slack Bot が投稿したときに誰の権限でタスクが始まるかは未確認**。本人の権限を引き継ぐと仮定しない。

## T1　必要なもの

出典は Crew Bot が 2026-12-30 JST に取得した [A 関連付けと実行](https://developers.openai.com/codex/integrations/slack/)、[B 管理者向け設定](https://help.openai.com/en/articles/20001538-setting-up-and-managing-chatgpt-in-slack-and-microsoft-teams)、[C 利用者向け説明](https://help.openai.com/en/articles/20001537-using-chatgpt-in-slack-and-microsoft-teams)。表は公式の条件で、対象ワークスペースでの充足状況は要確認。

| 項目 | 確認すること | 出典 |
|---|---|---|
| プランと利用枠 | @ChatGPT の対象は Business・Edu・Enterprise。ワークスペースのクレジットが必要。Slack からの Cloud 委任が使えるかも別に確認する。 | [B](https://help.openai.com/en/articles/20001538-setting-up-and-managing-chatgpt-in-slack-and-microsoft-teams)・[A](https://developers.openai.com/codex/integrations/slack/) |
| 管理権限 | ChatGPT ワークスペースの所有者または管理者が接続とエージェント設定を行う。Slack 側のアプリポリシーに従い、必要なら所有者か承認権限者が承認する。 | [B](https://help.openai.com/en/articles/20001538-setting-up-and-managing-chatgpt-in-slack-and-microsoft-teams) |
| アプリと投稿先 | 新規依頼は ChatGPT アプリの `@ChatGPT` 宛て。旧 `@Codex` から切り替える。有効な組織内チャンネルに追加する。Slack Connect と Slack ゲストは対象外。 | [A](https://developers.openai.com/codex/integrations/slack/)・[C](https://help.openai.com/en/articles/20001537-using-chatgpt-in-slack-and-microsoft-teams) |
| Codex Cloud | 管理者が Slack での委任を有効化する。役割ベースのアクセス制御（RBAC）を使う場合は、エージェントのサービスアカウントと依頼メンバーの両方に Cloud 利用権限が必要。 | [B](https://help.openai.com/en/articles/20001538-setting-up-and-managing-chatgpt-in-slack-and-microsoft-teams) |
| クラウド環境 | 対象リポジトリを扱える公開版をワークスペースに共有し、依頼メンバーが使えることを確認する。個人環境は対象外。共有前に環境の設定値と準備済みファイルの公開範囲を確認する。 | [A](https://developers.openai.com/codex/integrations/slack/) |
| GitHub 連携 | サービスアカウントによる環境検索に専用の GitHub 接続は不要。タスクは依頼メンバーとして動くため、認証が必要なリポジトリには本人のアクセス権が必要。環境共有で権限は付かない。GitHub の具体的な接続画面は未確認。 | [B](https://help.openai.com/en/articles/20001538-setting-up-and-managing-chatgpt-in-slack-and-microsoft-teams)・[A](https://developers.openai.com/codex/integrations/slack/) |
| 本人の接続と承認 | 組織の設定とは別に、求められたら同じワークスペースで本人が接続する。承認カードは非公開でも返信はチャンネル参加者に見える。 | [A](https://developers.openai.com/codex/integrations/slack/)・[C](https://help.openai.com/en/articles/20001537-using-chatgpt-in-slack-and-microsoft-teams) |

## T2　本人と管理者のチェックリスト

端末は作業の推奨。A〜C に iPhone・パソコン別の対応表はなく、各操作の対応可否は未確認。本人に管理権限がなければ該当の管理者が担当する。初回は試験先だけに限定する案で示す。

1. [ ] 【パソコン・ChatGPT 管理者】対象プランとクレジットを確認し、OpenAI 管理画面の Agents → @ChatGPT agents → Add → Slack で arkprojecttalk を選び、要求権限を確認して接続する。
2. [ ] 【パソコン・Slack 管理者】承認が必要なら、ワークスペース所有者かアプリ承認権限者が ChatGPT アプリを承認する。
3. [ ] 【パソコン・ChatGPT 管理者】New agent で接続先と名前を指定して Create agent を押し、Selected channels only で #ark-codex を選んで Save channel restrictions を押す。
4. [ ] 【パソコン・Slack 管理者】組織内の #ark-codex に @ChatGPT を追加し、有効になっていることを確認する。
5. [ ] 【パソコン・管理者と利用者】Slack で Codex Cloud を有効にし、環境を公開・共有して利用者の環境・GitHub 権限を確認する。RBAC 使用時はサービスアカウントと利用者の両方に Cloud 権限を付ける。
6. [ ] 【パソコン・本人】試験中に接続や承認を求められた場合だけ、実行者・対象・読み取り範囲を確認し、必要な接続は arkprojecttalk で行い、許せる範囲だけ承認する。

手順1の接続先

```text
arkprojecttalk
```

手順3・4のチャンネル

```text
#ark-codex
```

手順4で選ぶアプリ

```text
@ChatGPT
```

手順5で照合するリポジトリ

```text
yusukefujiijp/ai-project
```

接続後の再メンションが必要な場合は、元のスレッドに戻る（A・C）。今回の試験は1回に限るため、自動で再投稿しない。実行者や承認先を確認できなければ承認を保留する。

## T3　Slack Bot に渡す依頼の型

依頼文の受け渡し仕様に従い、`SLACK-POST｜カードID｜投稿先｜本文` の1行にする。Slack に載せるのは本文だけ。山括弧を置き換え、書き込みの可否は一方を選ぶ。

```text
SLACK-POST｜〈カードID〉｜#ark-codex｜@ChatGPT Codex Cloud で作業してください。リポジトリとブランチ：yusukefujiijp/ai-project の main。目的：〈目的と対象〉。完了条件：〈確認できる結果〉。書き込み：〈なし／下書きPRのみ〉。main への直接書き込みとマージは禁止。元スレッドに1行の要約と、作成した場合は下書き PR のリンクを返してください。作成しなければ「PR なし」と明記してください。
```

「なし」では変更も PR 作成もしない。「下書きPRのみ」は別途承認された作業用。書き込み前に [AGENTS.md §5.1](../../../../AGENTS.md) と [PR 規約](../../ai-to-ai-communication/conventions/auto-merge.md) を確認し、開いている PR と対象が重なれば作業を止めて報告する。依頼文や返信に個人情報・秘密情報を含めない。

## T4　読み取り試験を1回だけ行う

カードID「未定」は承認を表さない。実施時は承認と投稿先を確認し、試験文の「未定」を承認済みのカードIDに置き換える。Slack Bot が新しいスレッドを始める。

```text
SLACK-POST｜未定｜#ark-codex｜@ChatGPT yusukefujiijp/ai-project の main を Codex Cloud で読み取り専用で調べてください。目的は連携の確認です。ai/agents/grok-bot/bots/ 直下の全 .md について、ファイル名と冒頭の version だけを名前順の表にし、版がなければ「記載なし」としてください。本文や秘密情報は出さず、書き込みなし。変更・コミット・PR 作成は禁止です。元スレッドに参照した main の短縮 SHA・件数・変更なし・PR なしを1行で要約し、続けて表を返せば完了です。実行できなければ理由だけを1行で返してください。
```

返答書式の正本は [Slack Bot の名刺6番「返すもの」](../bots/slack.md)。試験では次の項目を照合する。

- 投稿の控え `SLACK-POSTED` では、カードIDが依頼と一致し、投稿のリンクが今回の元投稿を指すことを確認する。控えだけでは試験完了にしない。
- 失敗報告 `SLACK-FAIL` では、カードIDで依頼を特定し、「止まった所」を T5 の切り分けに使う。
- 結果中継 `SLACK-IN` では、Chief Bot が受け取ったスレッドのリンクと Codex の結果（1行）を元投稿とその返信に照らし合わせる。判断が必要なら `要判断：あり`、不要なら `要判断：なし` と記されていることを確認する。

| 判定 | 観測すること |
|---|---|
| 成功 | Slack Bot の投稿が1回で、`SLACK-POSTED` と `SLACK-IN` が上記の照合に通った。Codex Cloud の実行を確認でき、元スレッドの一覧・件数・版が参照 SHA の内容と一致し、変更も PR もない。 |
| 失敗 | 投稿エラー、Cloud タスクの不成立、結果の誤り、変更の発生、起動済みの Slack Bot の中継エラーなど。どの段階で止まったかを確認し、T5 で切り分ける。 |
| Slack Bot が起きなかった | 依頼を渡しても Slack Bot が投稿処理を始めなかった、または正しい返信があるのに中継処理を始めなかったと確認できた。投稿・返信の有無と時刻を照合する。 |

Bot の投稿で Codex Cloud が起動するか、返信で Slack Bot が起動して中継できるかは実機で未確認。公式の応答期限も未確認のため、無応答だけで未起動と断定しない。実行中・承認待ち・観測不足の間は判定を保留する。

## T5　失敗時の切り分け

| 症状 | 原因の候補 | 次の一手 |
|---|---|---|
| アプリが見えない | 接続先違い、承認待ち、エージェント未作成・停止、チャンネル未追加 | 管理者が arkprojecttalk の承認、Agents での作成・有効化、利用者割り当て、#ark-codex への追加を順に確認する（B・C）。 |
| 権限が足りない | RBAC の片方が未許可、本人の接続先違い、環境や GitHub の権限不足 | 検索できなければサービスアカウント、環境が見えても開始できなければ依頼メンバーの Cloud・環境・リポジトリ権限を確認する（A・B）。 |
| 環境がない | 個人環境だけ、未公開、未共有、対象リポジトリに非対応 | 管理者が公開版の共有先とリポジトリを照合し、依頼メンバーがその環境を使えることを確認する（A・B）。 |
| 返事が来ない | メンション不成立、チャンネル制限、接続・承認待ち、Bot 投稿の扱いが不明 | 元投稿の @ChatGPT、チャンネル、承認表示、利用できれば Follow along で進捗を確認する。未解決なら管理者に投稿リンクと時刻を伝える（A・C）。返信済みなら Slack Bot の中継状況を確認する。 |

## 未確認の点と本人が選ぶこと

推薦度は対応案の比較で、動作する確率を示すものではない。

**環境と端末**　契約・残高、管理権限、共有環境、GitHub へのアクセスの現状と、iPhone・パソコン別の対応範囲は未確認。本人が選ぶ確認方法は次のとおり。

1. パソコンで管理者と T1 を確認する（おすすめ）｜推薦度: 85%　管理画面と権限をまとめて確認できる。
2. iPhone で表示できる範囲から確認する｜推薦度: 15%　手元で始められるが、操作できない項目はパソコンでの再確認が残る。

**利用範囲**　#ark-codex のアプリ許可状況は未確認。本人が選ぶ初回の公開範囲は次のとおり。

1. #ark-codex だけに限定する（おすすめ）｜推薦度: 95%　依頼を始められるチャンネルを試験先だけに絞れる。
2. ほかの承認済みチャンネルも含める｜推薦度: 5%　再設定の手間は減るが、初回試験には不要で利用者の範囲が広がる。

**Bot 投稿の扱い**　Bot のメンションでの起動、実行者と承認先、返信による Slack Bot の起動・中継は未確認。本人が選ぶのは、Bot 経由で完了しなかった場合の対応。

1. 元の投稿とタスクの状態を確認し、再投稿せず止める（おすすめ）｜推薦度: 90%　二重実行を防ぎ、どこで止まったかを残せる。
2. 未起動を確認後、別途本人が手動で切り分ける｜推薦度: 10%　メンバーの権限は確かめられるが、追加の投稿が必要で Bot 経由の成功には数えられない。

改訂 v002（2026-12-31）: Codex Bot の下書き提案（マージは人間の判断待ち）。T4 から返答書式の正本である Slack Bot の名刺6番へリンクし、投稿の控え・失敗報告・結果中継の照合項目と、実際の連携で未確認の点を分けた。

EOF::ARK_GROK_BOT_SLACK_CODEX_SETUP
