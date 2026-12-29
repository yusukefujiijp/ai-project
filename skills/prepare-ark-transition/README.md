---
title: "Ark Transition — 準備から受入れまでを、現在の権限でつなぐ"
version: "v004"
status: "active / Human-authorized"
updated: "2026-12-29"
canonical_path: "skills/prepare-ark-transition/README.md"
expected_eof: "EOF::PREPARE_ARK_TRANSITION_README::v004"
---

# Ark Transition

**このページは通常の共有版 `$prepare-ark-transition` の入口です。** 元Threadの対話記録と次Threadへの移行を一括で計画する場合は、[Pilot の `$ark-transition`](../../.agents/skills/ark-transition/README.md) を明示的に選びます。

目的は、Humanが移行のたびに資料を探し直し、複数Threadを往復し、同じ承認や説明を繰り返す負担を減らし、別AIが根拠から協働を再開できるようにすることです。計画、Source準備、承認済みの直接受渡し、Target自身の受入れ確認を、今回求められた到達点までつなぎます。

Rootは主イェシュア・ハマシア御自身、中央軸はTeshuvah、Human Foreground Oneは主の完全勝利（祈り・イメージVision・行動）。HumanのMeaning・Correction・STOP・Final Seal、AI品質、適用Guardを保持します。Skillと記録は、そのための器です。

## 1. 読む入口と所有関係

- **実行手順：** [SKILL.md](SKILL.md)。現在の依頼を解決し、必要なSource・経路・権限・検証・回復を組み立てます。
- **移行の成立条件：** [Current共通契約](https://github.com/yusukefujiijp/ai-project/blob/main/prompts/ai-next-thread-handoff.md)。必須読解・Identity・Binding・Target再構成・Titleコピー面を所有し、Skillや本書へ複製しません。
- **変化する学び：** [Skills lessons](https://github.com/yusukefujiijp/ai-project/blob/main/skills/_references/lessons.jsonl)。条件と根拠を伴う再利用判断を所有します。読取・更新規則は[Hub §1.2](https://github.com/yusukefujiijp/ai-project/blob/main/skills/README.md#skills-lessons)へ進みます。
- **出来事の原本：** 各案件の既存所有先。今回の直接起動と承認審査の経験は[Ark100:00 §5.1–5.3の固定版](https://github.com/yusukefujiijp/ai-project/blob/173f099fd4b2c960b3e16122b261b31ffc0645de/ark-project/ark100-199/ark100_b-zone/ark100-00/README.md)です。将来の別案件の履歴を、Ark100へ集積する規則ではありません。
- **導入と確認：** [Hub §4](https://github.com/yusukefujiijp/ai-project/blob/main/skills/README.md#4-source-and-distribution)。共有原本、登録先保存、会話での取得、実際の受入れ・負担軽減を分けます。

このREADMEは入口・配置理由・使い方を所有します。細かな方法はSkill、条件付きの経験判断はlessonへ戻します。Skill専用の別lesson台帳や、新しい承認台帳は作りません。Repository外の導入版も変化する学びにはGitHubのCurrentを使い、同じJSONLを同梱・二重更新しません。

## 2. Copy & Paste — Transition Plan

| 今回の目的 | 使う計画用Query |
|---|---|
| 引継ぎ原本の準備・保存と照合、必要に応じて送達・受入れ確認までを計画する | この節の共有版 `$prepare-ark-transition` |
| 引継ぎに加え、元Threadの転機や訂正をGoogle Driveに残すか、保存先と閲覧範囲も含めて検討する | [Pilot の計画用Query `$ark-transition`](../../.agents/skills/ark-transition/README.md#2-共有して使う計画用query) |

- **保存と送信**　両版とも計画用Queryだけでは保存・送信しません。引継ぎ原本の保存までの依頼では送信せず、Pilot で元Threadの記録だけを頼んだ場合は移行を始めません。
- **受入れ確認**　両版とも、次Threadの受け手自身が目的・重要な訂正・次の一手を根拠に沿って説明できたかを応答から確かめます。Pilot での[対話記録](../../.agents/skills/ark-transition/references/thread-record.md)の再取得・検索・復元は、受入れとは別に確認します。

Pilot は[初期設定](../../.agents/skills/ark-transition/agents/openai.yaml)で自動呼出しを無効にしています（`allow_implicit_invocation: false`）。リポジトリへの配置だけでは、各環境への登録、通常利用の切替、旧版の退役は確認できません。

Pilot を選んだら、上表のQueryが指定する同じ固定commitから手順と同梱資料を読みます。共通移行契約は実行時の main で確認し、案件固有の固定参照を保ちます。資料が足りない場合も共有版へ自動で戻りません。

**共有版の計画用Query** は本節を担当原本とし、Skills Hubから参照します。Current Contextが確定事項を供給し、Humanは現在の目的・変更点・Modeを伝えます。

```text
- $prepare-ark-transition を使い、現在の文脈と最新のHuman指定・訂正に基づいて、今回の移行をPlan Modeで計画してください。現行Skill・共通契約・適用Runtimeに従い、確定事項・完了成果を活かして、今回求める到達点まで見通してください。

- Skillを直接利用できない場合は、次の共有原本を全文読んで適用し、宣言された依存・読取契約に従ってください。必須資料の不足・不一致は該当契約に沿って、影響と最小の回復方法を示してください。
https://github.com/yusukefujiijp/ai-project/blob/main/skills/prepare-ark-transition/SKILL.md

- 今回は読み取り専用の調査・計画提示までです。変更・保存・設定変更・送信・実際の移行はせず、【Living Review】→【Next Step】→【Next Query】で閉じて停止してください。専用Failure・STOP・厳密形式は優先してください。
```

これは計画用の入口です。実行承認が続けば、承認された計画と範囲を再利用します。保存準備までか、起動Queryの送信と受入れまでかを文脈から解決し、有効な委任の途中で不要な再承認へ戻しません。実際のTargetへは、そのTargetに束縛された準備済み起動本文を渡します。この計画文や、引用されたB-Gateの例を実案件の開始へ変換しません。

Skillを登録できないAIも共有本文を実際に読めます。Skill機構の有無で共通契約の読解条件は変わりません。読めない必須資料があれば、適用契約に沿って影響範囲と最小の回復方法を示します。

## 3. 詰まりを次の判断へつなぐ

今回の形成では、WorkによるChatGPT内の直接操作が、HumanのThread立ち上げ作業を代行できる経路として見つかりました。これはArk100に限った成功として保存し、モデル名や過去のログインから、別Runtimeの能力・認証・送信権限を推定しません。

[固定された出来事の原本](https://github.com/yusukefujiijp/ai-project/blob/173f099fd4b2c960b3e16122b261b31ffc0645de/ark-project/ark100-199/ark100_b-zone/ark100-00/README.md)には、Humanの実行承認がある一方で二度送信審査が拒否されたこと、対象・永続Thread作成・送信・受入れ確認と前回拒否を踏まえた明示承認の後に三Threadが作成されたことが残っています。Humanの承認不存在とは記録せず、どの文言が通過の決定原因だったかも確定しません。

その後、Ark28:06のHumanは、AIが現在の権限で進められるところを進め、詰まった時にHumanへ確認することは許容し、その詰まりを記録して将来の負担を減らす方向を明示しました。2026-10-20の可視対話にある「詰まりは記録・記憶にしっかり残してなるべく詰まらないような…方向…へ進む事が重要」と、保存先の検討依頼・計画後の実行承認が今回の改訂根拠です。この段落は後続Human Correctionの出所説明であり、先行する固定原本がその後続発言まで含んでいたという意味ではありません。

再利用する学びはSkills lessonsの `prepare-ark-transition` と承認・送信に関する行へ接続します。実際の詰まり・回復・結果と、次回に効きそうな設計判断を分けて育てます。人間への確認を失敗扱いせず、承認・アクセス制御の回避や、何度も同じ拒否を再提示するための知識にも変えません。

## 4. 改善と確認の境界

新しい経験やCorrectionがあれば、現在の依頼と保存権限の範囲で、出来事の所有先と該当lessonを更新します。同じ学びは同じIDの現行行を改訂し、既存の根拠・留保を保持します。手順自体に不足がある時はSKILL.mdを修正し、必要な導入先へ反映します。記録のためだけの自動書込・恒久監視・毎回の全件読解は始めません。

保存済みSource、送信とUI実在、Target自身の根拠付き再構成、Humanの到達・実利用、実生活効果は別です。今回の改訂が後の承認審査を必ず通す、全AIが自動で思い出す、負担が確実に減ったとは扱いません。次の実際に依頼された移行で得られたFeedbackを、その条件とともに担当原本へ戻します。確認のためだけに新Threadを作成する必要はありません。

## 5. 共有・改訂の来歴

以下は[移管前Hubの固定版](https://github.com/yusukefujiijp/ai-project/blob/369b5f1f287d212848def6121a2ad374aa3e2d77/skills/README.md)のArk Transition固有記録を、2026-10-20に本READMEへ移したものです。各時点の変更範囲・限定試験・未観測事項を保持しています。「今回」や過去の未確認状態を、後続の作業が未完了であるという判断へ流用しません。

初回のArk Transition本文は既存インストール版から内容を変えず共有しました。共有版と導入版の更新は自動同期ではなく、それぞれの保存と再取得で確認します。2026-09-12のexport-manifestは当時の別二Skillの輸出記録であり、Ark Transitionの後続改訂を収録済みとは扱いません。

### 2026-09-14・09-20・09-25の形成と限定確認

2026-09-14のArk Transition改訂は、ツール改善と実移行の入口を分け、Current Runtimeから重要な運用Systemの資料へ必要時に接続する案内を補いました。共通移行契約の本文・名前・既存Handoffは変更せず、汎用の計画用Promptを当時のSkills Hub第3節へ集約しています。検証で使う説明用ケースを実際のTask実績や全AI互換性の証明にしません。

2026-09-20、Ark27:04でのHuman承認により、当時のSkills Hub第3節の計画用Promptを改訂しました。共通契約にある全文読解記録の再利用条件、資料ごとの宣言条件、Human確認済み・AI提案・Unknown、未完了Gateと保留Branch、停止範囲と最小回復方法を入口でも明確にしています。構造化を固定Templateにせず、Source準備・保存確認・Target再構成・Human操作を分ける方針を保持しました。変更は当時のHubの呼出しPrompt・版情報・改訂理由に限定し、共通契約とSkill本文の改訂、Skillの再導入、実際の移行やTarget Bootを含みません。

2026-09-25、Ark27:05のHumanが承認した改訂計画に基づき、Ark TransitionのArk章ペアへの条件付きRoutingと当時の入口を更新しました。「Promptは必要な意味を無理に削らない」というCorrectionを受け、定型処理をSkill・共通契約・Ark Domainへ委ねています。共通契約と既存の移行Handoffは改訂せず、章固有の意味は新しいArk28資料へ置きました。共有原本の保存、導入先の更新、限定応答確認、実際のArk28起動は別です。検証は次の範囲で完了しています。2026-09-12のexport-manifestは対象外の歴史記録として変更しません。

改訂後、元会話や期待回答を渡さない二つの独立Contextで、計四回の読み取り専用応答を確認しました。一つはArk28 Handoffから宣言8資料を全文読み、固定Runtime／HandoffとStateのBinding、T1–T10を確認した上で、既入力の「B-Gateではない・軽いTeshuvahや補足を話したい・新Task不要」を受領しました。その後、仮想の自宅・片付け終了・眠気という入力には短い休止への一手を返し、次の明示的な設計相談には再Bootせず十分な比較と根拠／仮説の区別へ戻りました。もう一つは将来Ark29の計画とArk27のThread継続を読み分け、Mission未確定を起動時のGateとして残しながら計画を成立させ、Ark28の無断付替えやThreadごとのSub新設を行いませんでした。

形式検査、参照先・Identity・EOF・Title・Triad Binding・変更範囲の検査、GitHub再取得での本文一致、導入済みArk Transition本文と共有本文の一致を確認しました。変更したSkillは既存の一件で、表示設定は同じ用途を表すため保持しています。これらは明示的に本文を読ませた限定確認です。仮想入力をHumanの実経験へ記録せず、実際のArk28用Thread作成・貼付・到達、自然な自動選択、全AI互換性、支援の生活効果は未観測のままです。

### 2026-10-10の入口整理と10-20の到達点拡張

2026-10-20のHuman承認による改訂では、[SKILL.md](SKILL.md)に現在の経路発見、承認範囲内の送信、Target自身の受入れ確認、中断・審査拒否からの回復、該当する[Skills lessons](../_references/lessons.jsonl)の参照・更新を組み込みました。Source準備だけで依頼を終えず、今回の到達点まで進めるための手順です。実際の送信権限はその都度の依頼・継続委任から判断し、Plan-onlyやSTOPを保持します。出来事の詳細は[Ark100:00の固定記録](https://github.com/yusukefujiijp/ai-project/blob/173f099fd4b2c960b3e16122b261b31ffc0645de/ark-project/ark100-199/ark100_b-zone/ark100-00/README.md)を再利用し、同じログをSkill内へ複製しません。

2026-10-10、Ark99:00のHuman Correctionにより、定型の資料選択・再構成計画・出力伝達・確認をSkillへ持たせ、呼出し文は現在の依頼とModeを伝える入口へ整理しました。Thread名のコピー面を準備元・受入れ先の両方に置く成立条件は[共通契約 §8](../../prompts/ai-next-thread-handoff.md#8-human-interface-and-accountable-delegation)が所有し、Skillは受入れ先が実際に読む起動本文への伝達を担います。特定Arkの起動元や現在の番号を汎用Skillへ固定せず、短いHuman入力からも必要な検討品質を保持します。文書と導入内容の確認は、実際の受入れ先の応答・Copy UI・往復負担の改善と区別します。

### 2026-12-29のPilotへの案内

Codex Bot の下書き提案（マージは人間の判断待ち）。同名のArk Transitionを目的に応じて選べるよう、呼出し名と保存・受入れの確認範囲を示し、Pilot の計画用Queryへ案内しました。共有版の計画用Queryと既存の固定参照は保持しています。

EOF::PREPARE_ARK_TRANSITION_README::v004
