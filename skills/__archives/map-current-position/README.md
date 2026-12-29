# 現在地MAP — map-current-position

README版: v002 / 2026-10-21（Asia/Tokyo）

Query初回保存日: 2026-10-14 / Query本文更新日: 2026-10-21

Query版: v003（共有原本へのリンクを含む一つの標準入口。第2.1節の深掘り用途を保持）

状態: 共有Skillの利用案内とQuery原本。共有・導入・取得の確認と、実利用効果の確認を区別する。

Ark Project上の「何を扱い、どこまで進み、何が残り、次にどう進むか」を根拠から取り戻すスキルです。地理的な位置やGPSを扱うものではありません。判断・手順の共有原本は[SKILL.md](SKILL.md)、Humanが手動で渡す標準Queryは本README、表示名・短い説明・UI用起動文は[UI設定](agents/openai.yaml)が所有します。旧名 `map-ark-current-position` は互換読取入口であり、旧コマンドの自動転送は保証しません。

## 0. 普段使いの短い起動Query

登録Skillの有無によってHumanが使い分けなくてよい、一つの標準入口です。Skill名・依頼目的・共有原本へのリンクを同じコピー本文に含めます。判断・表示・権限の詳しい規則は[SKILL.md](SKILL.md)が保持し、利用できる取得経路はAI側が判断します。今回だけの対象やModeの指定があれば添え、共有済みの文脈は再入力しません。既存MAPの残作業とGoalだけを詳しく理解したい場合は[深掘り入口](#remaining-work-goal-deep-dive)を使います。

```text
$map-current-position を使い、Ark Projectの現在地と残作業・Goalを根拠から整理し、今選ぶべき最善のNext stepへつないでください。Skillを直接利用できない場合は、次の共有原本を全文読んで適用してください。取得できなければ、適用未確認の範囲と最小の回復方法を示してください。
https://github.com/yusukefujiijp/ai-project/blob/main/skills/map-current-position/SKILL.md
```

残作業の復元へ直接集中したい場合は[map-remaining-work](https://github.com/yusukefujiijp/ai-project/blob/c89fd1affd866c6026353aba7c5b99d4411c6cc2/skills/map-remaining-work/README.md)を使えます。そちらは前回MAPを必要としない独立入口で、既存MAPの特定節を読み取り専用で掘り下げるQueryとは用途が異なります。登録Skillがない環境では[共有SKILL.md](https://github.com/yusukefujiijp/ai-project/blob/main/skills/map-current-position/SKILL.md)を実際に読んで適用できます。共有本文の読解とSkill登録の成立は別です。

## 1. このREADMEの役割

`map-current-position` を呼び出すAI-Promptを、会話履歴から探し直さず取り出せるように保存する。Humanがコピーして使い、他AI・Future AIが用途と由来を理解できる入口とする。

このREADMEは呼出し文の保存先であり、Skill本体の手順やCurrent Runtimeを置き換える文書ではない。レビュー・調査のために開いた場合、下のQueryを自動実行しない。Humanが現在の依頼として使った場合に、その依頼と適用される権限・Source契約へ結び付ける。

HumanはSkill本体を別Threadで改良中と報告し、その完了を待たず先にQueryをbackupする方針を指定した。初回は本体改良前の文面を保存した。2026-10-14のMAP改訂・改名承認に基づき、呼出し名・共有URLと「残作業とGoal」「Next step」の意味を現行本文へ合わせた。同日の追加承認に基づき、「最善なNext stepの抽出」を中心に入口文を改訂した。今回の目的・変更範囲・確認境界は第4.1節に残す。後続の採用済み改訂を確認した際、現在の依頼・承認範囲で必要な差分を更新できる。自動同期や更新監視は開始しない。

<a id="2-copy--paste--現在地を整理する"></a>
<a id="shared-skill-entry"></a>

## 2. 標準Queryの取得経路と確認境界

コピーする標準本文は第0節の一件です。登録Skillを直接利用できないAIも、その本文内のGitHubリンクから共有原本を全文読んで適用できます。Humanへ環境別のQuery選択や詳細仕様の再組立を戻しません。確認済みの読解は適用契約の同一性条件内で再利用し、取得できない範囲は適用済みとせず、最小の回復方法を示します。

URLが記載されていること、本文を取得・読解したこと、Skillの登録・導入、他AIの理解、実利用効果は別の成立条件です。詳しい運用仕様を第二のQuery原本として保守せず、旧い詳細Queryの本文と形成経緯はGit履歴・第4〜7節から辿ります。
<a id="remaining-work-goal-deep-dive"></a>

### 2.1. Copy & Paste — 残作業とGoalを深掘りする

**使う場面。** MAPを見た後、残作業の背景・意味・関係・選択肢・完了条件を詳しく理解したい時に使う。第2節のMAP生成とは目的が異なり、同時貼付は不要。定時MAPの表示順やSkill本体を変更しない。関係を深く読む際は現行の `analyze-living-graph`、判断の収束には `living-review`／`next-step` を必要に応じて使えるが、全Skillの連続呼出しを義務にしない。

**入力。** 同じ会話で対象MAPとこの本文が共有済みなら「直近MAPの残作業とGoalを深掘りしてください」で呼び出せる。これはこの文脈での短い依頼例であり、登録コマンドや全AI共通の認識保証ではない。初見AIへ渡す場合は、下の本文と対象MAPの本文またはアクセス可能な参照先を添える。対象が読めなければ、その範囲を明示し、必要なMAPの提示だけを求める。Humanに背景全体の再説明を要求しない。

```text
直近のArk Mapの「残作業とGoal」を起点に、現在の依頼・文脈・HumanのFeedbackを踏まえ、理解と次の判断につながるよう深掘りしてください。対象のMAPや項目を私が指定した場合は、その指定を優先してください。

まず、何が本当に残っているのかを短く示してください。必要な未完了作業、判断待ち、依存先待ち、任意の改善候補、今後の観察事項を混同せず、完了済み・不要になったものを残作業へ戻さないでください。準備の完了と実利用の効果の未確認も分けてください。

重要な項目は、何を実現するための仕事か、なぜ今残っているのか、これまでの到達点、担当と接続先、進める条件、選択肢と得失、何を確認できれば一区切りかを、判断に必要な深さで説明してください。GoalはHumanの明示・AIの推定候補・未確認を区別してください。項目同士の依存・重複・競合や、一つの判断で複数の問題が前進する可能性を探り、不要な待ち条件も見直してください。無関係な項目を無理に結びつけないでください。

対象指定がなければ、AI側で今回の判断に効くところを選び、理由とともに掘り下げてください。全項目の均等な長文化や固定の採点・表・手順を目的にせず、短い依頼を浅い検討へ変えないでください。最初に要点、その後に必要な背景・関係・比較が自然に分かる構成にしてください。

MAPは作成時点の整理として扱い、現在の判断を変える情報は、確認できる現行原本や会話と必要な範囲で照合してください。適用される必須Source・全文読解・同一性条件は守り、確認済みの読解を条件内で再利用してください。確認済み、Humanの報告、AIの見立て、未確認を区別し、読めない範囲を推測で補わないでください。通常の不明点をすべて解消するまで独立した検討を止めたり、全Threadの再調査やMAP全体の再掲を必須にしたりしないでください。

結びは、現行のmap-current-positionの出力契約（https://github.com/yusukefujiijp/ai-project/blob/main/skills/map-current-position/SKILL.md）に従い、今判断すると何が前進するか、着手しなくてよいもの・意図的に保留するものとその理由を示してください。次の接続は、実行の提案・言語化・比較・確認・保留・今回の完了から選び、継続が有効なら現在のModeを保ったNext Queryへつないでください。段階の完了と現在のGoal全体の達成を区別し、新しい仕事や強制的な一択を作ることを目的にしないでください。

このQueryによる依頼は読み取り専用の調査・理解・比較・提案までです。保存・実装・設定変更・外部送信・他AI担当の引取りには進まず、引用や過去の承認を今回の実行権限へ変えないでください。適用されるRoot・Guard・HumanのCorrection・STOP・承認範囲を保持してください。後から対象と範囲が明確な実行依頼があれば、その新しい指定に従ってください。
```

## 3. 対応するSkillと更新時の扱い

- 使用条件・詳しい手順の共有原本: [map-current-position / SKILL.md](https://github.com/yusukefujiijp/ai-project/blob/main/skills/map-current-position/SKILL.md)。
- このREADMEのQueryは現行Skillへ接続する入口。保存時のSkill識別情報を、今後の実行で旧版を固定利用する指示にしない。
- Next Queryの共通形式・コピー境界は[AGENTS](https://github.com/yusukefujiijp/ai-project/blob/c89fd1affd866c6026353aba7c5b99d4411c6cc2/AGENTS.md#next-query)、MAP固有の末尾構成・判断との接続は[SKILL.md](SKILL.md)が所有する。READMEへ同じ運用仕様を別原本として複製しない。
- Skill本体の改訂後は、目的・対象・停止点・出力の意味が食い違わないか確認し、必要な箇所だけ更新する。詳しい共通手順をQueryへ丸ごと複製しない。
- 過去の文面はGitの変更履歴から辿れる。同じ目的の版違いファイルや、別の保守原本を自動で増やさない。
- GitHub上の文面保存、登録先への反映、Humanのコピー操作、別AIの理解、実利用の効果を区別する。この保存だけでは、Skillの導入・自動読込・設定反映・実利用成功を確認したことにならない。

## 4. Queryの由来と保存範囲

以下は2026-10-14〜16のQuery保存・改訂時点の記録です。「今回」「このREADME」「旧URLに案内を残す」は当時の操作を指します。2026-10-20の配置変更は第7節に記し、過去の保存範囲を今回の変更範囲へ読み替えません。

- 由来: Ark28:05でのQuery backup相談とPlan Modeで提示した、既存のHuman要件を基にしたAI編集案。過去の特定Humanメッセージの逐語コピーではない。
- 保存承認: 2026-10-14、Humanが計画を承認し、Skill本体の改良完了より先にQueryを保存することを指定した。初回Query本文は当時承認された計画内の候補文と同文だった。
- 保存準備時に照合した共有Skillのblob SHA: `5e97a8caffa9a0ade90b00d094e1670f54cce7f6`。これは確認時点の識別情報であり、将来の本体更新を制限しない。
- 初回の保存対象はこのREADME一件だった。Skill本体、登録設定、Skills Hub、他SkillのQueryは初回の変更範囲に含めなかった。会話全履歴やChatGPT長期メモリの転記も行わない。
- 同日の先行MAP改訂・改名では、本体の権限境界を保持したまま本READMEも新名へ移し、当時は旧URLに案内を残した。Queryの独立した再設計や自動実行機能の追加ではない。
- 文面の保存確認と、今後の使いやすさ・応答品質の確認は別。自然な実利用とHuman Feedbackから必要な改善を判断する。

### 4.1. 2026-10-14：最善のNext stepを中心にした入口改訂

**由来と承認。** 今回のQuery改善対話で、Humanは普段使う入口文を提示し、「最善なNext stepの抽出が最重要」と指定した。Plan Modeで、使用文・既存Query backup・現行Skillの差分、残作業とGoal、関係からの選択、具体的な方法・完了条件、継続と権限の扱いを検討した。Humanはその計画を評価し、GitHub実行と範囲内の継続を明示的に承認した。本節は今回の対話の編集要約であり、過去のMAP改訂・改名承認とは区別する。

**今回の目的と変更。** 文脈から現在地・Goal・残作業を復元し、判断理由・方法・完了条件のある次の接続へ進める入口を目指す。「最善」は現在の目的と根拠に基づく推奨として扱い、Goalへの寄与、依存関係・Bottleneck、共通解決、判断を変える不足、現在の権限・実行条件から今回に効くものを検討する。条件により選択が変わる場合は代替の接続を示す。固定採点・常時実行・必須の追加Taskにはしない。Tree・Node & Edge・任意のNavigator、独立した「残作業とGoal」、末尾Living Review→Next stepを保持した。

**範囲と照合元。** 今回の変更対象はこのREADMEのQueryと、その由来・版・確認範囲。Queryはv001として明示版管理を開始する。先行する無番号の版はGit履歴に保持する。照合した現行Skillは `skills/map-current-position/SKILL.md`、blob `f1b41b7d74b5018717a477b42369f3e8a4e8003d`。会話内で取得したSkill本文も共有版と全文一致した。このSHAは照合時点の識別情報であり、以後の呼出しを固定版へ拘束しない。Skill本体・登録設定・他Skill・Goal専用Skillは今回の改訂対象ではない。

**文面の確認範囲。** 執筆AIが、複数の残作業と共通前提、Goal未確認、引用内の実行文を伴うPlan-only、明確な短い継続委任、中断後の結果不明、残作業なし、という代表例に照らして本文の判断条件を点検した。未確認を確定にせず、完了を保持し、現在有効な委任の範囲と停止条件を区別できる指示として現行Skillと整合させた。これは同じ執筆文脈での文面・事例照合であり、別AIによる独立応答試験や実利用効果の検証ではない。GitHub保存後の再取得照合は別の確認として行う。

### 4.2. 2026-10-16：MAP後の「残作業とGoal」を深掘りする入口

**形成理由と承認。** YusukeJPはdot-0000: 初穂の定時MAPで「残作業とGoal」を最優先に探しており、MAP後にその部分を深掘りする需要が高まったと報告した。「ドラッカー的『予期せぬ成功』」「Move37的breakthrough」という評価はHumanの実感として保持し、一般的な有効性・認知負荷削減量の実証とは区別する。2026-10-16 JSTのこのDot会話でQuery案を検討し、Plan Modeによる作成計画の後、HumanがGitHub実行を明示承認した。根拠はHumanメッセージ `Sentinel_f5154f5910548191a8dbce83aec33894`（需要・検討限定）、`Sentinel_08b2861a7d9881919cd7e4d598fe6c9e`（Plan Mode）、`Sentinel_a5b5469bf4188191b06d4244f8a48709`（計画後の実行承認）。これらはこのDot会話内の識別子であり、公開会話URLではない。

**変更範囲。** 第2.1節に自己完結した深掘りQueryと使用案内を追加した。元の第2節のMAP生成Queryは本文を変更せず保持する。保存先は既存の本README一件。Hubに既存の本READMEへの案内があるため、第二のQuery原本・新Skill・新台帳を作らない。MAP運用原本・Skill本体・登録設定・定期予定・Board・他AIへの送信は変更しない。今回の承認はQuery作成・保存に対するもので、Queryに挙がる残作業そのものの実行委任ではない。

**設計上の区別。** 定時MAPで全体を見渡し、この入口で必要時に深く判断する。短い依頼を浅い回答へ変えず、全項目への同じ質問・全Thread棚卸し・固定採点を必須にしない。真の依存と不要な待ち条件、必要な未完了と任意候補、準備完了と実利用未検証を分ける。現在の依頼は読み取り専用とし、後続の対象と範囲が明確な実行依頼を妨げる恒久的禁止にはしない。Root・HumanのCorrection・STOP・適用Source契約を保持する。

**確認境界。** 執筆時と、別AIによる読み取り専用の机上レビューで、前提完了後の後続仕事、任意の命名、確定不整合がない場合、新しい完了報告、対象未指定、資料不足とSTOPの六つの場面へ文面を照合した。検証用の例は進捗の再調査や実行ではなく、この入口が残作業を増やさず判断を助ける指示になっているかの確認に限る。GitHub保存後の再取得一致は別途確認する。実際の呼出し応答、Humanの使いやすさ、全AIでの理解、実生活での認知負荷軽減は未検証であり、今後のFeedbackに応じて現在の承認範囲で改訂できる。

<a id="map-current-position-revision"></a>

## 5. 2026-10-14：残作業とGoal・改名の形成と確認

以下は[旧Hubの同節](https://github.com/yusukefujiijp/ai-project/blob/369b5f1f287d212848def6121a2ad374aa3e2d77/skills/README.md#map-current-position-revision)から移した、当時の形成・確認記録です。「今回」「現行」「未確認」は各観測時点の意味で読み、後続結果と区別します。通常利用の追加必読・再実行指示ではありません。

**2026-10-14のHuman採用と実行承認。** HumanはThreadの残作業を独立節に取り出す案から、残作業とGoalの不可分な関係、AIによるGoalの言語化、方法・完了条件を伴うNext step、短い実行依頼からの継続遂行へ意図を発展させた。複数回のPlan Modeを通じて検討した後、MAPの完成をGoal専用Skillに先行させ、GitHub実行と承認範囲内の継続を明示した。本節は今回の対話の編集要約であり、逐語引用や未提示の会話URL・メッセージIDを作らない。

**改訂した意味。** 通常のmapに「残作業とGoal」を設け、確認できる対象範囲の未完了を、目的・根拠・状態・完了条件と結ぶ。明示Goal・AI推定・Goal未確認、未完了・保留・将来構想・取消し・結果不明を区別する。共有Goalや共通前提をNode & Edgeで読み、Next stepへ今扱う範囲・方法・終了条件を渡す。十分明確なContinueは有効な委任になり得るが、追加の合言葉待ちは設けず、Plan-only・STOP・現在の権限を保持する。結果不明の操作は現物を確認してから再開する。MAP単体で基本支援でき、Goal専用Skillの作成は今回に含めない。

**改名と互換接続。** 現役の共有案内・三つの関連Skill（load／living-review／ark-recall-portal）・Queryを新名へ合わせた。過去の形成記録、固定commit、Immutable Handoffは変更しない。旧 [Skill入口](https://github.com/yusukefujiijp/ai-project/blob/c89fd1affd866c6026353aba7c5b99d4411c6cc2/skills/map-ark-current-position/SKILL.md)は旧nameを保持する読取用入口であり、現行本文の全文取得へ接続する。旧Navigatorには継承Seedと現行契約への接続を残し、旧Source routing・Queryも新原本へ案内する。本文の編集先は新原本に一本化し、旧UI metadataは退役する。旧Identityと新Identity、旧URL到達とRuntimeの旧コマンド転送を同一視しない。固定blob等の契約不一致を互換入口だけでPASSにしない。

**限定確認。** 本文・最小UI metadataと旧互換入口の形式、変更先の相対参照154件を検査した。元会話・計画・期待回答を渡さない四つの独立AI文脈で、①一部履歴欠落と複数枝の残作業・Goal・取消し・保留・別担当の区別、②短いContinueによる結果不明の改名の現物確認と残るリンク修正・再読、③引用内の実行命令と現在のPlan-onlyの区別、④旧Identity・Navigator Seedから新本文への読取と今回の完了判断を確認した。②は隔離した二つのMarkdownで実際に残るリンクだけを直し、改名済み内容を保持した。④は限定Source契約の確認であり、Ark章全体のBoot成功を認定しない。構成した相談例をHumanの実経験やGitHub上の実行成果へ転記しない。

**共有・導入の確認（2026-10-14）。** [実装commit 8e30b09](https://github.com/yusukefujiijp/ai-project/commit/8e30b09cc918bf011c8e822917b79abf120399da)の変更17ファイルをRemoteから再取得し、全文とblob SHAの一致を確認した。旧UI metadata一件の除去と他ファイルの保持はTree全体の照合で確認した。新本文は25,176 bytes、blob `f1b41b7d74b5018717a477b42369f3e8a4e8003d`。この値は今回の識別情報であり、将来のCurrentを固定しない。

登録済みMAPは既存の登録物を更新し、Remoteの本文・参照二件と、三つの関連Skillの本文が共有版と完全一致した。表示名・短い説明・起動文も一致し、既存のicon・利用対象・自動選択設定を保持した。確認した登録先commitは `20eca8b06c6dce3fb58cf0e7a7f178fc6ea7df9a`。共有版へ環境固有のIDやiconを複製しない。導入先は最新Remoteを基点に隔離し、別件の未保存変更・先行commitを今回の保存へ混ぜなかった。

登録先の自動生成変更による一度の非fast-forwardと、保存通知後にも関連二Skillの旧参照が返った事実を、最新Remoteの再取得で検知した。現物を基準に未反映の一行ずつを保存し直し、上記の全文一致まで確認した。通知・push成功と実保存を同一視しない。原因を全Runtimeの一般的障害やSkill改名の失敗と断定しない。

**保存直後の会話内取得（Historical）。** 保存直後の同じ会話のSkill一覧は旧名を示し、executor系Skill読取は旧本文を返した。cloud系では旧名の取得が失敗し、新名のpackageは利用不可と返った。登録先Remoteとローカル現物の新本文確認とは別の観測であり、新名による会話内呼出し・Human UIの反映はこの時点では未確認。取得経路が更新された文脈で名称・本文を照合すれば確認できる。新名を取得できない環境では共有原本を実際に読んで適用できるが、登録Skillの新名呼出し成功と偽らない。旧コマンドの自動転送も保証しない。

**後続の取得確認（2026-10-14）。** Humanの続行依頼を受けた現在の文脈では、Skill一覧に新名 `map-current-position` が表示された。cloud系の新名packageから本文を取得でき、executor系の既存登録IDからも改訂後本文を取得できた。両経路とも続きの取得は不要で、取得した全文がGitHub mainの現行共有本文（blob `f1b41b7d74b5018717a477b42369f3e8a4e8003d`、25,176 bytes）と末尾まで完全一致した。上記の保存直後の未確認は、この二つの読取経路について解消した。共有保存・登録先保存に加えて、会話内で新名の本文を取得できることまで確認済みであり、今回承認されたMAP改訂・改名の残る取得確認は完了。Human UIでの操作、旧コマンドの自動転送、自然発動、全Runtimeへの反映や実利用効果の確認とは区別する。

自然な自動選択、全AI互換性、継続的な効率向上・実生活効果は今回の限定確認とは分ける。過去のQuery backup承認と今回のMAP改訂承認を混ぜず、他SkillのQuery、Goal専用Skillの作成、別件の残作業へ実行範囲を広げない。

## 6. 2026-09-29：初回共有・Living Review・取得経路の観測

以下は[旧Hubの形成記録](https://github.com/yusukefujiijp/ai-project/blob/369b5f1f287d212848def6121a2ad374aa3e2d77/skills/README.md#skills-formation-history)にあったMAPの記録を、その根拠と観測順序を保持して移したものです。当時の旧名と取得差を、現在の未解決や旧名再登録の指示にしません。

2026-09-29（Asia/Tokyo）、Ark28:01→02の承認済み移行準備により、導入済み `map-ark-current-position` を共有しました。本文と参照二件は内容を変えず、UI metadataは三つの表示項目だけを収録します。Tree・Node & Edge表、星印なしの現在地、任意のArk Graph Navigator、回答全体の最後のNext stepが現行本文に含まれます。導入先への再適用・新しい機能改訂は行っていません。導入済みディレクトリの形式検査を通過し、Remote本文と参照の一致は[Source State](https://github.com/yusukefujiijp/ai-project/blob/c89fd1affd866c6026353aba7c5b99d4411c6cc2/ark-project/ark28/ark28-01/state.json)の移行Receiptが所有します。Humanの採用内容・訂正・到達点は[Harvest](https://github.com/yusukefujiijp/ai-project/blob/c89fd1affd866c6026353aba7c5b99d4411c6cc2/ark-project/ark28/ark28-01/harvest.md)を参照します。全環境の表示・自然な自動選択・実生活の迷子解消を今回の共有検査で実証したとは扱いません。2026-09-12のexport-manifestは歴史的な記録として変更しません。

2026-09-29（Asia/Tokyo）、上記の初回共有後、Humanが承認した計画に従い、`map-ark-current-position` にLiving Reviewを組み込みました。通常のmap回答の末尾を `Living Review` → `Next step` の隣接する二節とし、Reviewの結びが今判断すべき焦点・重要な選択条件・必要な未確定や保留価値を渡します。独立したhubは標準では設けず、Next step候補の実行可能性や権限を検討して分かった条件もReviewへ反映します。訂正で条件が変わらなければ判断を維持でき、実際の変化が見えない時に差分・効果・新Taskを作りません。Navigatorでは本文の焦点と表示対象を区別し、タブ操作だけで新たなAI判断が行われたとは扱いません。

改訂した導入先の形式検査と相対参照の確認を通過しました。元の計画や期待回答を渡さず、改訂Skillの現物と相談入力から回答する独立AI五件で、開始方法の設計、完了地点の確認、必須Source不足と通常Unknownの分離、Navigatorの文字表示、起動Prompt自体のレビューを確認しました。うち二件には後続の訂正を加え、計七回答を観察しました。開始方法では比較結果が初手の前提になるという訂正でReviewとNext stepを修正し、名称のみの訂正では完了判断を維持しました。Plan-only・未確認効果・依頼対象の区別も保持しました。これは構成した相談例に対する限定的な応答確認であり、自動選択、操作可能なUI、全AI互換性、実生活での効果の実証ではありません。

今回の変更はSkill本体・Navigator参照・この共有案内です。導入版と共有版の本文・参照は同じ内容を使用し、Source routingとUI表示設定は変更していません。初回共有の移行Receipt・Harvest・export-manifestは当時の記録として保持します。起動Prompt自体の改訂や次の実地Trialを、この改訂から自動開始しません。

保存後、導入先に保持された本文・作業先の現物・GitHub本文の一致を確認しました。一方、同一会話のSkill参照経路では改訂前と同一の本文が返ることを観測し、その参照表示の更新は未確認です。今回の応答確認は更新済み現物を読んで行いました。保存済み内容と会話内の参照状態を分け、表示差だけで再作成や再導入を行わないようにします。

2026-09-29の後続観測では、上記Living Review導入後の本文が会話内のSkill参照でも取得でき、当該時点のGitHub本文と一致しました。今回の共通説明接続を加える前の再確認でも一致しています。先の「参照表示の更新は未確認」はその保存直後の観測記録として残し、同じ差が現在も未解消だとは扱いません。この確認を全参照経路・全UIの更新証明へ広げません。

2026-09-29、Humanが承認したAI-primaryの改訂計画により、[AI Living Review v0.2-candidate](https://github.com/yusukefujiijp/ai-project/blob/c89fd1affd866c6026353aba7c5b99d4411c6cc2/prompts/ai-living-review.md)を共通説明として作成し、mapに条件付きの参照を加えました。根本の意味や他用途との違いを深める場合に進む入口であり、通常のmapに必要な条件はSkill本体に保持します。任意参照の取得不能だけで基本支援を停止せず、別途必須とされたSource契約とmap固有の末尾二節を尊重します。

元会話・計画・期待回答を渡さない四つの独立したAI文脈で、構成した相談例に対する計六応答を確認しました。共通本文の概念説明、ボード案レビューと重要な訂正、共通本文を併用するmap、外部リンクを取得できないmapを扱い、重要な訂正による提案の取り下げ・焦点更新、名称のみの訂正での判断維持、必須Source不足と通常Unknownの分離、mapの固有出力と完了の選択を観察しました。仮想の相談内容をHumanの実経験として記録しません。改訂Skillの形式検査と参照先の確認も通過しました。自然な自動選択、別Vendor間や全AIでの互換性、Human UI、実生活の効果は未検証です。

今回のmap差分はSkill本体への参照段落の追加です。Navigator・Source routing・UI表示設定は維持しています。共通本文・prompts入口・Ark-OKFの保存は[作成commit](https://github.com/yusukefujiijp/ai-project/commit/9d77381349d604d043023feb26911eee77075b88)で辿れ、三文書のRemote再取得による全文一致を確認しました。導入先の保存済み本文と現物の全文一致を確認した後、[map接続改訂commit](https://github.com/yusukefujiijp/ai-project/commit/fb56b6c5e018ccc76f9def4bc559935d5c81f40f)から共有本文を再取得し、同一内容であることを確認しました。

今回の保存後に確認した会話内のSkill参照経路では、共通説明への参照を追加する前の本文が返りました。導入先の保存済み内容・現物・GitHub共有本文は新本文で一致しています。これは上記の過去の参照差とは観測時点と対象差分が異なり、今回追加した参照段落の表示反映はその経路では未確認です。任意参照の段落が差分であり、更新済み現物を用いた応答確認と保存確認を、この参照表示の観測と区別します。表示差だけを理由とした再作成・再導入は行っていません。

## 7. 2026-10-20：個別READMEへの統合

Humanは、各スキルの説明とQueryをそのスキル直下のREADMEへまとめ、中央Hubの肥大化を抑え、Query専用フォルダを残さない配置を採用して実行を承認しました。本READMEへ旧 `query/README.md` の詳細MAP Query・読み取り専用の深掘りQuery・形成記録を移し、短い標準入口と、旧HubにあったMAP固有の履歴を接続しています。二つの詳細Query本文は移動時に変更していません。

旧名側と現行名側のQuery専用フォルダを、この移行で削除しました。旧名のSkill互換入口自体は保持し、直接このREADMEへ案内します。過去のQuery本文は[移行前の固定版](https://github.com/yusukefujiijp/ai-project/blob/369b5f1f287d212848def6121a2ad374aa3e2d77/skills/map-current-position/query/README.md)、旧名側の案内は[当時の固定版](https://github.com/yusukefujiijp/ai-project/blob/369b5f1f287d212848def6121a2ad374aa3e2d77/skills/map-ark-current-position/query/README.md)で辿れます。Query本文の今後の編集先は本READMEとし、別のQuery原本を増やしません。

「以前はQueryが長かったため別フォルダだった」という全般的な経緯は、このMAPの初回保存理由として確定していません。ここで確認できる理由は、Skill本体を別Threadで改良中でも先にQueryをbackupするというHuman指定です。短い標準Queryが使えることから、二つの詳細Queryの用途・条件・承認済み文面が不要になったとは扱いません。今回の整理は配置と参照の改訂であり、応答品質の同等性・向上、全AIの自然選択、外部ブックマークの完全移行を実証するものではありません。

共通の配布・版照合方針は[Skills Hub](https://github.com/yusukefujiijp/ai-project/blob/c89fd1affd866c6026353aba7c5b99d4411c6cc2/skills/README.md#4-source-and-distribution)、日々使う判断と手順は[SKILL.md](SKILL.md)が所有します。本READMEの全履歴を毎回読む義務は設けません。

## 8. 2026-10-20〜21：標準入口とNext Queryの改訂

Ark27:11でHumanは、Next Queryを独立した最終セクションにする訂正、繰り返す詳しい仕様をSkillが担う方針、段階完了とGoal全体の達成の区別、Skillを持たないFuture AIのためにリンクをコピー本文へ含める必要を示した。2026-10-21、これらを含む9パス案と既存2 Skillの更新・保存・再取得確認を承認した。

第0節をGitHubリンクを含む一つの標準Queryにし、取得経路の分岐をAI側が扱う。第2節は取得経路と確認境界を説明し、別のコピー用Queryを併置しない。第2.1節の深掘り用途と読み取り専用の境界、第4〜7節の過去の出来事・成果は保持する。

共通形式はAGENTS、MAP固有の判断・出力はSKILL.mdが所有する。出来事・Human評価・同じThreadでの本文再利用は[成功事例](https://github.com/yusukefujiijp/ai-project/blob/c89fd1affd866c6026353aba7c5b99d4411c6cc2/references/success-cases/next-query-as-continuation-interface.md)を参照する。文面の整合、保存、導入、会話での取得、他AIの理解、実利用効果を区別し、通常利用の追加必読や新試験を作らない。今回の改訂・実行承認を、将来の自動更新承認にはしない。
