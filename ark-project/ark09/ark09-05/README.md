---
title: "❤️Ark09:05_2026/12/12; 続きから調査"
canonical_path: "ark-project/ark09/ark09-05/README.md"
project_id: "Ark09"
thread_id: "Ark09:05"
version: "v001"
created: "2026-12-13"
updated: "2026-12-13"
date_basis: "Asia/Tokyo"
role: "05の中断復旧・実測・限定修復・保存判断の時点記録"
status: "active-at-capture"
repair_commit: "91637d69e44bb9d927d12a270d600145c208c84c"
expected_eof: "EOF::ARK09_THREAD_05::v001"
---

# Ark09:05｜続きから調査

[Ark09の入口](../README.md) ／ [04の判断と中断点](../ark09-04/README.md#retirement)

**旧三入口を復活させず、現行のリンク1件と、事実に合わなくなった案内3件を直した。** 過去の記録に残る参照切れ11件と、全環境の実利用確認は別に扱う。2026年12月13日 JST の保存時点で05は活動中。

判断・承認・評価は05でのYusukeJPの発言と応答、件数・差分・時刻は当時の調査記録およびGitHubの固定版に基づく。再調査の条件は、この例をもとにしたAIの提案である。

<a id="recovery"></a>

## 1. 中断後に何を信頼したか

YusukeJPから前の会話が途中で止まったとの連絡を受けた。04の最終依頼は調査と設計まで。そこで、実行の有無を回答の途切れ方から推測せず、削除前のツリー、削除の履歴、直近の本文、Actionsを突き合わせた。以下の日付は2026年12月12日、時刻はJST。

| 時点 | GitHubで確かめられる出来事 |
|---|---|
| [削除前 4f3f3dd](https://github.com/yusukefujiijp/ai-project/tree/4f3f3dd5fcd40ee9c7b7be5a088c4fd696e4c5d9) | 旧住所の移転案内と移転先の原本が並存。 |
| 21:17:04 [agents](https://github.com/yusukefujiijp/ai-project/commit/66523b1d5c0c665bfa62c6be2aec67c7d32d849f) | 17ファイル削除。[リンク検査は成功](https://github.com/yusukefujiijp/ai-project/actions/runs/48973184131)。 |
| 21:17:28 [grok](https://github.com/yusukefujiijp/ai-project/commit/c2212380a4301891669d55c1a2c0f93bc0a3e41f) | 3ファイル削除。[リンク検査は成功](https://github.com/yusukefujiijp/ai-project/actions/runs/48973222518)。 |
| 21:18:26 [board](https://github.com/yusukefujiijp/ai-project/commit/bad544e133b6d3ce3a37de063f1bd8ec33456c9c) | 1ファイル削除。[リンク検査が失敗](https://github.com/yusukefujiijp/ai-project/actions/runs/48973310304)。 |
| [04の確認点 588bffa](https://github.com/yusukefujiijp/ai-project/commit/588bffa68d47041bdafa2dee216765d098eb892b) → [05の再照合 00afc94](https://github.com/yusukefujiijp/ai-project/commit/00afc947dad9966a67aeeaca23692e61f6e4a7db) | 判断表の並行変更を含む。後者でも[STR-006のリンクで失敗](https://github.com/yusukefujiijp/ai-project/actions/runs/48975138205/job/150634759788)し、同ジョブの後続テストはスキップされた。 |
| 22:14:32 [日報 adce6ac](https://github.com/yusukefujiijp/ai-project/commit/adce6ac3ea55675c0234eba60d6bd779eeea7b24) | 新Board配下に日報が追加された。これが修復の直接の親Commit。 |
| 22:39:40 [修復 91637d6](https://github.com/yusukefujiijp/ai-project/commit/91637d69e44bb9d927d12a270d600145c208c84c) | 4ファイルの各1行だけを変更。 |

<a id="impact"></a>

## 2. 消えた21件と、残った21件

削除されたのは旧住所の案内。削除前の案内から対応を取り、**移転先の削除前後**でパス、Git blob SHA、モードを比較した。案内と原本の内容が同じという意味ではない。

| 旧Rootの範囲 | 当時の移転先 | 件数 |
|---|---|---:|
| `agents/` | `ai/agents/` 以下の同じ相対位置 | 17 |
| `grok/` | `ai/platforms/grok/` 以下の同じ相対位置 | 3 |
| `board/README.md` | `ai/agents/ai-to-ai-communication/board/README.md` | 1 |

削除直後、05の再照合時、修復の親の各時点で、移転先21件すべてが削除前と一致した。修復後も全件が存在し、19件は同一。2件は下記のGrok入口と共通マニュアルの訂正で本文が変わった。

### 参照切れ12件から、なぜ修復が4箇所になったか

05で行った調査では、`00afc94` のMarkdown 945件を対象に、リンク先を参照元から相対的に解決し、削除前には存在したのに消えた宛先を抽出した。既存検査の走査範囲629件、`ark-project/` 248件、`__archives/` 68件を分けた。古くから切れていた別のTopicへの参照は今回の増分に数えない。

| 検出の仕方 | 結果 | 扱い |
|---|---|---|
| 既存のリンク検査 | STR-006から旧Boardへの1件 | 検査を止める参照を除き、当時の住所は文字列で残す。 |
| 対象外も含む相対リンク照合 | 過去のArk文書10本に11件 | 歴史的な読取順や固定Bindingを変えない。今回の訂正外。 |
| 案内文とGitツリーの意味照合 | 消えた移転案内が残ると説明した3箇所 | 相対リンク12件とは別の文章。現行案内だけを訂正する。 |

[当時の検査器](https://github.com/yusukefujiijp/ai-project/blob/00afc947dad9966a67aeeaca23692e61f6e4a7db/tools/check_markdown_links.py) は `ark-project/` と `__archives/` を除外する。通常の文章の真偽も調べない。したがって検査が通っても、歴史的な参照先や全利用経路まで確認されたことにはならない。

**11件の再調査用の所在**（[当時のArkツリー](https://github.com/yusukefujiijp/ai-project/tree/00afc947dad9966a67aeeaca23692e61f6e4a7db/ark-project)基準）

- 旧Board向け8件。Ark27:09・10・11の各 `handoff.md` と11の `README.md`、Ark28:03の `harvest.md` と04・05・06の各 `handoff.md`。
- 旧agents向け3件。Ark28:07の `handoff.md` から共通マニュアルとDotsへ、Ark29:01の `handoff.md` から共通マニュアルへ。現在も必須の読取経路として使われる証拠が出れば、その契約単位で再検討する。

<a id="repair"></a>

## 3. 何を許され、どこまで直したか

比較案を出した後、YusukeJPが「旧Root三入口の退役後・最小修復を実行する」v001を直接入力した。限定承認の対象は次の4箇所。**共通マニュアルは今回の住所の事実訂正に限って他家への通知を伴わずに変更できた。** 恒常的な通知規定や権限は保持し、通知済みとして扱っていない。

| 修復時の固定版 | 訂正と理由 |
|---|---|
| [STR-006 118行目](https://github.com/yusukefujiijp/ai-project/blob/91637d69e44bb9d927d12a270d600145c208c84c/control-center/changes/STR-006-board-communication-foundation.md#L118-L132) | 「Board入口（当時の `board/README.md`）」と記述。132行目に [Board v002を含む実装Commit](https://github.com/yusukefujiijp/ai-project/commit/203230ebcf2d9c4b82ccac59fd806fdd6cc0d0b9) がある。固定リンクを重ねる必要はなく、現行Boardへの付け替えでは当時の住所が読み取れなくなる。 |
| [Grokの入口](https://github.com/yusukefujiijp/ai-project/blob/91637d69e44bb9d927d12a270d600145c208c84c/ai/platforms/grok/README.md#L38) | 現在も辿れる案内として `skills/_grok/` だけを残した。 |
| [Grokの関係説明](https://github.com/yusukefujiijp/ai-project/blob/91637d69e44bb9d927d12a270d600145c208c84c/ai/platforms/grok/meta/RELATION.md#L3) | 移転案内がある場所から旧 `grok/` を外した。 |
| [AI間通信の共通マニュアル](https://github.com/yusukefujiijp/ai-project/blob/91637d69e44bb9d927d12a270d600145c208c84c/ai/agents/ai-to-ai-communication/README.md#L36) | Boardの行から「。旧住所には移転案内が残る」だけを除いた。移転の事実と運用の担当は残した。 |

### 実装と確認

- [実装Commit](https://github.com/yusukefujiijp/ai-project/commit/91637d69e44bb9d927d12a270d600145c208c84c) は `91637d69e44bb9d927d12a270d600145c208c84c`。保存後にRemoteの4本文を照合。親との差は4行追加・4行削除で、版・Identity・既存EOF・固定Bindingは保持した。親の残る1,249ファイルに変更はない。判断表の追補と日報も保持し、旧三入口の復活はない。
- [check-markdown-links](https://github.com/yusukefujiijp/ai-project/actions/runs/48980955037) とその後の単体テスト17件が成功。[件数](https://github.com/yusukefujiijp/ai-project/actions/runs/48980955042)、[Skill構造](https://github.com/yusukefujiijp/ai-project/actions/runs/48980955097)、[payload文字数](https://github.com/yusukefujiijp/ai-project/actions/runs/48980955099)の各検査も成功した。同じテストの再実行を別々の試験数に加算していない。
- YusukeJPは05で「最高です！(101/100: It's the best!)」と評価し、前ThreadをArk09:04、現ThreadをArk09:05と命名したと伝えた。これはHumanの評価と識別である。全AIでの動作確認は別に残る。

<a id="resume"></a>

## 4. どこまで実際に使えたか。何が起きたら調べ直すか

削除後かつ修復前に、初穂の日報が `ai/agents/ai-to-ai-communication/board/report/daily-report/` へ届いた。上の履歴で確認できるのは、当日のHTML一件が新住所へ保存された事実。すべての予定の自動実行、他AIの取得・理解、四つの訂正による効果までは示さない。

| 次に観測したこと | そのときに確かめること |
|---|---|
| 現役の処理が旧住所を要求した | 呼出元・対象版・実際の失敗箇所を特定し、現行の読取先を訂正できるか確認する。移転先の原本が欠けた場合は削除前の固定版と比較する。 |
| 過去の必須Sourceで読み進めない | そのHandoffの指定版、Identity、Binding、EOFを照合し、必要な契約だけを判断に戻す。黙って最新版に置換しない。 |
| 修復自体に誤りが見つかった | 当時の親と現行の差を確認する。承認があれば `git revert 91637d69e44bb9d927d12a270d600145c208c84c` で修復だけを打ち消せる。旧三入口は戻らず、リンク切れと古い案内が再発し得る。 |
| 04のアイコンの問題を再開する | [登録更新時のSTOP](../ark09-04/README.md#registration)を参照。GitHubの修復を戻しても製品側の表示は戻らない。 |

### この例から試せる判断基準

移転先と復元元が特定でき、実在する依存を調べ、失敗を検出して戻せるなら、未知のブックマークを無期限に保護する負担を見直せる。04の付属情報の差は許可を越えたので停止し、05のリンクと文章は限定承認内で検証まで続けた。失敗を検出した後に、影響先と権限を照合することが両者の共通点である。これは今回の条件から得た候補で、削除を先行する恒常規則ではない。

<a id="home"></a>

## 5. なぜSTR-032案からArk09へ変えたか

当初、AIは構造変更一件を二章にして `control-center/changes/` のSTR-032に残す案を提示した。YusukeJPは [改行だけのREADMEを作成](https://github.com/yusukefujiijp/ai-project/commit/c54cabef22608db2564528f54b4115491842d33e)し、ここを保存先にしてはどうかと提案した。04にはKindleの発見や再構築案への訂正があり、05は今後も続く。一件の修復を越えて判断の経緯を追えることが、場所を変えた理由だ。

Humanが保存依頼v002で `ark-project/ark09/` を正式な保存先に採用した。[Projectの入口](../README.md)に時系列と問いの二通りの案内を置き、各Threadに判断の原本を置く。Gitの差分、担当領域の規則、日付から探す記録にはそれぞれの役割を残す。STR-032の新設やThreadの移行は含めない。

次に独立した読み手が、04で止めた理由、05で続けた理由、未確認の経路をこの入口から説明できれば、保存設計の実利用を評価できる。保存担当の自己点検と、その読み手による確認は別の証拠である。

EOF::ARK09_THREAD_05::v001
