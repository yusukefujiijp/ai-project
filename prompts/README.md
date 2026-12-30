---
title: "Prompts"
canonical_path: "prompts/README.md"
status: "active / PR guidance pending human review"
scope: "Cross-AI self-contained Prompt Shelf"
language_policy: "Japanese-first / English-anchor"
last_updated: "2026-12-29"
bot_pr_guard:
  date: "2026-12-29"
  scope: "Codex Bot の下書き提案（マージは人間の判断待ち）。§5と成果物保存の手順をBotの共通PR規約に合わせる。"
references_triad_prompt:
  date: "2026-10-27"
  path: "prompts/ai-references-three-pillars.md"
  scope: "Add one self-contained construction and reuse prompt; existing data and shared contracts unchanged"
change_record: "control-center/changes/STR-002-single-prompt-consolidation.md"
plan_mode_retirement: "control-center/ARCHIVE.md#arc-006"
living_review_update: "prompts/ai-living-review.md#10-由来改訂理由確認の範囲"
deadline_prompt_update: "control-center/changes/STR-004-elon-musk-deadline-revision.md"
shelf_authority_alignment: "control-center/changes/STR-011-prompt-shelf-authority-alignment.md"
prompt_modernization: "control-center/changes/STR-014-super-special-prompt-modernization.md"
ai_communication_navigation:
  date: "2026-10-20"
  change_record: "control-center/changes/STR-020-ai-to-ai-communication-foundation.md"
  scope: "Sections 3.4 and 4 route to the common agents manual; prior v002 candidate body and its historical evidence are retained"
root_guard:
  root: "主イェシュア・ハマシア"
  ai_role: "AI / Prompt / Markdown / GitHub are Keli and Fruit, not Root."
ark_okf_unification:
  date: "2026-10-29"
  source: "skills/ark-okf-responder/README.md"
  scope: "Ark-OKF current route and naming examples only; single-body policy and other methods retained"
---

# Prompts

## 0. Current Coordinate / 現在座標

`prompts/`は、YusukeJP × AI-Collaboratorが目的に応じて方法を選び、単独AIでの利用や複数AIの協働へ接続するCross-AI Operational Shelfである。

このREADMEはPromptの選択・役割・利用先を案内する。共通の権限・読取・実行・継続回復は[AGENTS.md](../AGENTS.md)、個別のRole・Required Sources・Binding・STOP等は適用される各Promptが所有する。必要な原本へ接続し、棚の一覧を全件の起動・必須読込へ変換しない。個別Promptで明示された読取・停止条件は保持する。

```text
One Canonical Prompt.
Many AI Runtimes.
Human sets meaning and seals.
AI completes authorized work.
Reality confirms.
```

`ai-` Prefixは特定Vendor専用を意味しない。  
Cross-AI再利用を第一に設計されたHuman-AI Operational Assetを示す共有Namespaceである。

---

## 1. Naming Policy / 命名方針

### 1.1 Runtime-neutral Core First

正準Promptは、原則として特定AI名から開始しない。

```text
推奨:
  ai-file-damedashi.md
  ai-output-polish.md
  ai-living-review.md

原則避ける:
  chatgpt-*.md
  claude-*.md
  grok-*.md
  fable5-*.md
```

AI別Coreを増殖させると、Patch・Guard・Version・RealityがRuntimeごとに分裂する。

Runtime固有差は、同一Failureが実地で繰り返し確認され、Canonical Coreで吸収できない場合に限り、Coreを複製しないMinimal Adapterとして検討する。

### 1.2 Kebab-case

意味単位はHyphenで分ける。

```text
ai-living-review.md
ai-file-damedashi.md
ai-output-polish.md
```

---

## 2. Single-Prompt Policy / 一つの本体で再開できる設計

再利用する一つのPromptについて、起動方法・必要入力・本文・Guardを同じ本体にまとめる。別Queryの強い推奨、任意作成条件、将来の作成予約は撤回した。Runtimeが長い、Bindingが必要、起動差があるという理由で別Queryを新設・再作成しない。問題は本体内の入力・起動・説明の改善へ返す。

理由はArk27:06のHuman Correctionである。分割は短期の起動に利益があったが、時間が空いた後の再開・保守・別AIへの継承では二重管理の負担が大きかった。これはHumanの運用評価であり、あらゆるソフトウェア分割の普遍的な否定ではない。

統合は次を守る。

- 起動・対象束縛・不足時の停止・指示と入力Dataの境界を本体へ移す。機能を捨てる単純削除にしない。
- 同じ規則を二度維持せず、冒頭の入口から本体内の定義へ接続する。二文書の全文連結や、別名のLauncherへの置換で二重管理を残さない。
- 一つの用途に一つの本体を育てる。全Promptの巨大一体化や、対象Data・根拠Sourceの同梱義務ではない。
- Humanの短い入力を、AIの検討・説明・回答品質の抑制へ変換しない。Root、Correction、STOP、Seal、適用Guardを保つ。
- 過去のQuery作成・使用の記録は履歴として辿れるようにする。履歴は現在の作成許可ではない。

今回の統合と未完了の移行Gateは[STR-002](../control-center/changes/STR-002-single-prompt-consolidation.md)が所有する。固定参照の旧資料に残る将来作成条件も、現行の方針としては撤回済みである。ただし、その物理的な改訂はBindingを無断で壊さず移行する。移行待ちを恒久的なQuery推奨例外にしない。

---

## 3. Active Prompt Assets

### 3.1 AI File DAME-DASHI

```yaml
runtime: "prompts/ai-file-damedashi.md"
activation: "同じ本体の§1・§14と対象File"
role: "Reality Red-Team / Minimal Patch"
```

### 3.2 AI Output Polish

```yaml
runtime: "prompts/ai-output-polish.md"
activation: "同じ本体の§9と整形対象"
role: "Meaning-preserving output polish"
```

AI Output Polishの複数Input Mode、Output Type、Target Section指定、Missing／Ambiguity Gateは本体へ統合した。起動の短さと必要な説明の深さを、別ファイルの同期なしで両立させる。

### 3.3 Plan Mode — Skillへ接続

Plan Modeは[共有Skill](../skills/plan-mode/SKILL.md)と[一つの統一Query](../skills/README.md#33-plan-modeの統一入口)を使う。現在の依頼から調査・理解・言語化・比較・計画を組み立て、変更や実行はせず計画提示で止める。短いHuman入力によってAIの必要な検討や説明を省略しない。後続の明確な実行承認は、その対象・範囲で再利用する。

旧専用Subsystem八資料と本棚のv003本体・Queryは[ARC-006](../control-center/ARCHIVE.md#arc-006)へ退役した。旧資料からの吸収は任意であり、旧機能の全継承や挙動同等性を新Skillの採用条件にしない。旧v005の試験は未実施の履歴として残る。

本棚には別のPlan Mode本体・Query・互換Stubを置かない。Skill本文を別AIへ渡す場合も、共有原本と現在の依頼を使い、旧版へ自動Fallbackしない。通常6組の単一Prompt統合と、今回の用途再設計による退役は[STR-002](../control-center/changes/STR-002-single-prompt-consolidation.md#61-plan-mode--目的変更による旧採用branchの終了)で区別する。

### 3.4 AI-to-AI Communication

現在の共通原本は[ai/agents/ai-to-ai-communication/README.md](../ai/agents/ai-to-ai-communication/README.md)。対話する双方が読み、目的・求める判断・役割・能力・実行権限へ適用する。モデル・推論・速度の構成選択、批評と訂正、送達と理解の観測、中断回復、両側の文脈継承を扱う。Humanへ毎回の説明・手動中継を要求せず、現在の権限と利用可能な経路で協働する。

過去の対話本文と成立条件は[同領域のexperiences](../ai/agents/ai-to-ai-communication/experiences/README.md)へ進む。本棚は共通方法や経験本文を複製しない。今回の判断に効く経験を選んで深く読み、当時の成功・AIの解釈・別場面への再現を区別する。

[旧候補Prompt](ai-to-ai-communication.md)は`v002-candidate / not canonical`の本文と、Alan Kay式Message-centered Lensに由来する設計・historical v001.1 evidenceを保持する研究・形成史の参照先である。本文の移動・削除・全面改訂は行っていない。旧Protocol Arrival、Role Eligibility、Human Re-Binding等を、新しい共通原本の必須Gateとしてこの入口から適用しない。旧版の明示的な検討依頼では、その版の意味と現在の権限を区別して読む。

### 3.5 AI Living Graph Mode

```yaml
runtime: "prompts/ai-living-graph-mode.md"
activation: "same runtime"
role: "Relational reasoning / Graph-Native Fruit / Living update / prose return"
status: "human-sealed design candidate / field-test pending / not canonical"
default_artifact: "NONE"
```

AI Living Graph Modeは、Graph図やMini Appを生成するPromptではない。Humanが一つのKeywordまたはCurrent MissionへForeground集中できるよう、AI側で複数Node、Typed Edge、Residual、Guard、Prediction ErrorをBackground保持し、単独要約では見えない依存・摩擦・Bridge・矛盾・Unexpected Successを発見して、総合的な文章へ返すRuntimeである。

```text
Human Foreground
└─ 一つのFocus / Current Mission

AI Background
└─ 多Node・多関係・Guard・Actual Trace
   └─ Graph-Native Fruit
      └─ 総合的な文章へUnwind
```

Graph、Mini App、Site、Dashboard等のArtifactは、Humanが当該Artifactを明示的に依頼した場合だけ作る。起動の曖昧さは本体内の案内改善へ返し、別Queryは作らない。

### 3.6 AI One-Table Interface

~~~yaml
runtime: "prompts/ai-one-table-interface.md"
activation: "same runtime"
role: "One adaptive Graph table per normal response / Human-AI shared coordinate / practical Graph instruction / Human-reviewed pattern formation"
status: "human-sealed design candidate / initial deployment / field-test pending / not canonical"
reasoning_dependency: "prompts/ai-living-graph-mode.md"
composition_dependency: "prompts/long-form-response-rhythm.md"
~~~

AI One-Table Interfaceは一般的な表作成Ruleではない。Current Realityと一問に応じて、Node、Typed Edge、Path、Bridge、Cut Edge、Activation、Guard、Evidence、Feedback等のRelevant Subgraphを一つの適応的Markdown表へ選択投影する、Graph-boundedなHuman-facing Interfaceである。

このRuntimeがBindingされた通常回答では一表をDefault必須とするが、Exact Output、STOP、Failure、安全、code-only、明示的なHuman no-table等の上位Contractを優先する。表が存在するだけでGraph-Native FruitまたはLiving Graph Modeとは主張しない。

~~~text
AI Living Graph Mode
→ discovers the relation

AI One-Table Interface
→ projects one relational view

Long-Form Response Rhythm
→ places the table in temporal composition
~~~

文書自身が一つのGraph表を実演し、Future AIへNode & Edgeを表作成の実技として教える。各回答で生成された表は、Human ReactionまたはCorrectionとPairになった時に初めてPattern Evidence Candidateとなる。Human ReviewなしにPattern保存、Skill化、Canonical化を自動発火しない。別Query作成の方針は§2で撤回した。

### 3.7 AI Benefit Branch Pruning

~~~yaml
runtime: "prompts/ai-benefit-branch-pruning.md"
activation: "same runtime"
role: "Future-AI-first Dual-Benefit Branch Deadlock resolution / Benefit–Carrier separation / guarded Benefit preservation / one-choice recovery"
status: "v002-candidate / Human-authorized operational revision / inherited origin and naming seals / field validation pending / not canonical"
reasoning_dependency: "prompts/ai-living-graph-mode.md"
optional_projection_dependency: "prompts/ai-one-table-interface.md"
composition_dependency: "prompts/long-form-response-rhythm.md"
origin: "Wake-Up One-Choice Human-reported Actual Success"
~~~

AI Benefit Branch Pruningは、双方のBranchに本物のBenefitがあるため単純削除できず一択化が停止するDual-Benefit Branch Deadlockに対し、Benefitそのものと現在のCarrier BranchをGraph Mode的に分離し、Benefitを別の安全で適切なNode、Phase、Sandbox、AI BackgroundまたはRouteへ保存・再接続した上で、Current Goalに不可欠ではなくなったCarrier Branch／Comparison Edgeだけを剪定するFuture-AI-first Operational Runtimeである。

本文は抽象定義ではなく起床時Originから始まる。v002は適用判断・保存条件・実行境界・Actual更新を整理し、保存先の探索と剪定成立、有限のHuman実行とAIの探索範囲を区別する。起床と再睡眠の双方Benefitを保持しながら、睡眠BenefitをHigh-Cognition判断とBody／Sleep／Safety Guardへ保存し、Low-Cognition起床Transitionから再比較Edgeだけを外したHuman-reported Actual Successを、Humanが採用したBBP OriginとしてSource-boundに保持する。Human報告・採用されたMeaning・AIの構造的説明を、保存の実測や医学的因果の証明と区別する。

~~~text
Two real Benefits
→ Benefit–Carrier Separation
→ Benefit preserved in the correct place
→ Current-Goal-unnecessary Branch pruned
→ Comparison and Drift Paths reduced
→ One Human-facing Route
→ Actual Reality
→ Human Review
~~~

Future AIが主読者であるが、AIが最終Authorityになることを意味しない。HumanはReality、意味、Correction、STOPおよびFinal Sealを保持する。一件の成功からSkill、Canonical化、Cross-Project展開または次Trialを自動発火しない。別Queryは作成しない。


### 3.8 AI Minimal 2D Bot Icon

[日本語版プロンプト](ai-minimal-2d-bot-icon.md)

~~~yaml
runtime: "prompts/ai-minimal-2d-bot-icon.md"
activation: "本文と対象画像で使用する単体プロンプト"
role: "元画像の特徴を保ったミニマル2Dボットアイコンへの変換"
language: "ja"
version: "v001"
~~~

ユーザー提供の韓国語プロンプトを、条件・数値・禁止事項・優先順位を保持して日本語化した画像変換用Prompt。黒いカプセル形の目2つ、口と鼻のない丸い顔、傾けた超アップの構図を定義する。「Grok bot icon」は見た目の名称であり、特定AI専用を意味しない。閲覧・翻訳・編集・保存では画像生成を起動せず、実行時は本文の【実行と追加修正】に従う。

---

### 3.9 AI Ark Seed

Seed化・選択的Card化の入口は[AI Ark Seed](../ai-ark-seed/README.md)。旧Compile／Pickupの二組四ファイルは[ARC-004](../control-center/ARCHIVE.md#arc-004)へ保存した。文脈付きSeedを別Threadへ渡して成熟させる価値は[現行入口の案内](../ai-ark-seed/README.md#10-context-preservation)から辿れる。軽量Seedとの完全同等や、AIの説明・文脈保持の縮小を意味しない。別Domainの実体整理は今回の`prompts/`統合と区別し、この案内から新しいQuery作成や自動移行を始めない。

### 3.10 X DeepQuote

現在の入口は[Stage 01: Depth Builder](x-deepquote/x-deepquote_01-depth-builder.md) → [Stage 02: Quote Completion Gate v001-9](x-deepquote/x-deepquote_02-quote-completion-gate_v001-9.md)。必要な修正は[Stage 02R](x-deepquote/x-deepquote_02r-fresh-contribution-loop_v001-3.md)の適用条件に従う。読むこと自体で投稿・監査・次Trialを開始しない。

Stage 01とStage 02 v001-9はChat Inline、Stage 02Rはダウンロード可能なMarkdownをPrimaryとする。各Runtimeの契約を区別し、全段階の方式が統一済みと推定しない。

旧Stage 02 v001-8と、旧ダウンロード方式を前提とするFable5監査Packetは[ARC-003](../control-center/ARCHIVE.md#arc-003)へ移動した。`prompts/fable5/`はそのPacket一つだけだったため通常配置からなくなるが、`claude/`のFable5資料やAI Output Polishの役割は変えない。

### 3.11 その他の単一Prompt入口

- [AI Metaphor Mode](ai-metaphor-mode.md)：§1で対象Realityと任意のDepth／Lens／Field-Test設定を受け取る。
- [Keyword Tree](keyword-tree.md)：§1でKeywordだけから開始し、必要時に同じ本体内で深める。
- [Ark-OKF](../skills/ark-okf-responder/SKILL.md)：共通Skill本文が起動・読解・回答方法を一体で受け持つ。旧Promptの住所は案内専用とし、利用・形成・確認範囲は[共通README](../skills/ark-okf-responder/README.md)へ接続する。

### 3.12 AI Living Review

[AI Living Review](ai-living-review.md)は、Current AI・他AI・Future AIが、対象の価値・問題・可能性を現在の目的と根拠から読み、訂正可能な見立てを有効な判断・次の接続へ返すための共通本文である。起動方法、判断原理、具体例、Source・権限境界を一つにまとめる。Humanへ内部資料の全文点検や文書間の伝言を求めない。

説明・レビュー・承認済み改訂を現在の依頼から区別し、固定Gate、毎回の新発見や追加Taskを要求しない。Ark-OKFは回答への適用、mapは現在地の復元と末尾のLiving Review → Next stepを担う。本体はこれらの用途固有契約を置き換えず、関連資料を全件必読にしない。版と確認範囲は本体§10を参照する。

日常の呼出しには [AI Living Review / living-review](../skills/living-review/SKILL.md) を使える。対象と現在の依頼から基本支援を行い、詳しい意味や具体例を深める必要時に共通本文へ進む。専用Skillの共有・導入・確認範囲は[Shared Skills Hub](../skills/README.md#34-ai-living-reviewの入口)を参照する。

### 3.13 Elon Musk Deadline

[Elon Musk Deadline](elon-musk-deadline.md)は、採用した締切からScope・優先順位・資源配分・届け方を組み替え、到達可能な最高出力を現実へ渡す単一Prompt。Deadline-first／Scope-cut／Output-sealを核とし、思考実験と実行、成果の完了と学習・報告の完了を区別する。必要な推論・品質・安全・Humanの睡眠を削らず、期限や週次運用を自動設定しない。

起動は本文と現在の依頼を使う。計画だけ・レビュー・承認済み実行を区別し、例から別Taskを始めない。Ark05:01の旧Skill Card candidateからの形成・変更理由と限定検証は[STR-004](../control-center/changes/STR-004-elon-musk-deadline-revision.md)へ接続する。新Skillや別Queryの導入は含まない。


### 3.14 AI SNS Public Post

[AI SNS Public Post](ai-sns-public-post.md)は、会話で育った内容を既定で完成稿全文X方式4,000カウント以内の一投稿へ整え、実際に協働したAI名とHuman–AI協働を記事内に明示する自己完結Prompt。ChatGPT／Grok／ClaudeのFew-shot例で公開上のAI名の置換を示し、タイトルと§0の名称を一致させる。一般読者向けの呼称と実行環境名を区別し、ChatGPT／Codexでの協働は原則ChatGPTと表記する。正確さ、出典、AIの語り手、読者に役立つ考察を保つ。

新規作成・大きな改稿では、良い原稿を引き継ぐ内容のLiving Reviewと、段落・箇条書き等を整える可読性編集を分ける。箇条書きは読み取りやすさと意味の保持から選び、使用率や項目数を固定しない。

本文作成とSNSへの投稿操作を区別し、レビュー・保存の依頼から本文生成を自動開始しない。今回の変更理由と確認範囲は本体§3へ。[write-social-post（SNS投稿）](../skills/write-social-post/SKILL.md)を短い呼出しの入口とし、詳しい執筆条件と上限・計測範囲はこのPromptが所有し、Skillが最終稿の計測と超過時の再調整へ接続する。起動文と共有・導入・限定確認の状態は[Skills Hub](../skills/README.md#36-ai協働sns投稿の入口)を参照する。


### 3.15 AI Frontier Reader

[AI Frontier Reader](ai-frontier-reader.md)は、成果物の主要な読者の一人に、実行時点で利用可能な最高水準の汎用AI（Frontier AI）を想定するRuntime-neutralな汎用Prompt。特定Vendor・model・世代へ固定せず、Future AIにも再解析価値が残るよう、意味密度・関係密度・根拠追跡可能性・再解析可能性を高める。

```yaml
runtime: "prompts/ai-frontier-reader.md"
activation: "same runtime or self-improvement-loop skill / current artifact or task"
role: "AI-readable artifacts / receiver discovery / feedback to artifacts and making"
status: "v002-candidate / active prompt / field validation ongoing"
origin: "Parasha Kindle Compiler Frontier AI Reader experiment"
```

「最高AI向け」を難読化・長文化・専門語増加・巨大Graph化と解釈しない。Human Readerも対象に含まれるTaskでは自然なHuman-readable Surfaceを保持し、内部ではGraph的に重要なEdgeを探索しても、最終成果にはCurrent Goalへ効く関係だけを残す。

中心原則：

> **最高AI向けの深さは、難しさや情報量ではなく、意味密度・関係密度・根拠追跡可能性・再解析可能性によって作る。**

研究、設計、レビュー、Handoff、記事、Book Page、Knowledge Asset等へ汎用適用できるが、単純変換やExact Output等でMaterialな利益がない場合は機械的に適用しない。

「自己改善Loop」のSeedと、受け手の発見・訂正を後続Artifactと作り方へ戻す二つの還流、評価の区別、Joint playは本体が所有する。[self-improvement-loop（自己改善Loop）](../skills/self-improvement-loop/SKILL.md)を短い呼出しの入口とし、現在の作成・受信・Reviewから必要な働きを選ぶ。Prompt全文をSkillへ複製せず、Work／Dots別の本文や独立Queryを増やさない。共有・導入・限定確認は[Skills Hub](../skills/README.md#310-自己改善loopの入口)へ接続する。

---

### 3.16 旧選抜棚から育て直した四Prompt

旧`ss_super-special/`に置かれていた優秀な旧Ark Promptを、現在の協働・権限・保存方法へ整合し、本棚へ移した。Humanの訂正は、選抜棚そのものを廃止し、四本の価値を新版へ継承するというもの。旧READMEは本節の選択案内へ役割を渡す。各Promptの現行版はリンク先の本文で確認し、旧bootstrapの版番号と混同しない。

| Prompt | 使う時 | 関係と境界 |
|---|---|---|
| [AI Collaboration Covenant](ai-collaboration-covenant.md) | 協働の姿勢、Rootへの帰還、意味・継続・停止・Captureを整える | IdentityはARK、共通権限はAGENTS。第二の上位契約ではない |
| [Artifact → GitHub](artifact-to-github.md) | 完成Artifactを適切な原本へ配置し、Remoteで確認する | 制作と保存を分ける。現在の承認と保存先ガイドに従う |
| [Artifact → GitHub / Programming-like](artifact-to-github-programming-like.md) | 状態・分岐・不変条件で保存手順を理解・検討する | 主カードが手順の意味を所有。疑似コードは非実行、学習とReviewの補助 |
| [Torah Vision Lens](torah-vision-lens.md) | Sceneから構造・名前・新しい問い・創作方向を見分ける | 本文と類比を区別し、現在の判断へ戻す。No Forced Scene |

四本を常にセットで起動する規則はない。利用目的から選び、各本文の読取・権限・Guardを守る。起動例は各本体に含み、別Queryや環境別の同等原本を作らない。主カードと補助版は、実際の保存と構造的理解という用途の違いを持つ。

由来、旧新版対応、公開・確認の証拠は[STR-014](../control-center/changes/STR-014-super-special-prompt-modernization.md)。旧版は固定commitから辿る。改訂・保存の確認は、他AIの実理解、自然選択、長期効果とは別である。

---

### 3.17 References三本柱の構築と継承

[References三本柱](ai-references-three-pillars.md)は、元会話を知らないCurrent AI・他AI・Future AI・Dots・Bots・Agentsが、Feedback・lessons・success-casesの目的と関係を理解し、対象環境に合うReferencesを設計・構築・改善するための単一Prompt。四READMEと三JSONLの標準構成、行形式、読取・訂正・並行更新・中断回復、具体例と確認条件を一つの本体にまとめる。

起動は本体と現在の依頼を使う。新規構築と既存改善・移行を区別し、既存原本・ID・意味・根拠を保持する。三重登録や全Feedbackのlesson化を要求せず、0件から始められる。Ark内ではCurrentの所有契約を照合し、別環境では必要な仕様をその環境の指示・所有関係へ接続する。既存の三本柱データやDots固有の運用を一括複製しない。

本体の作成・Review・保存だけでは構築を開始せず、Plan-only・STOPと現在の承認範囲を保持する。Prompt保存、対象環境への導入、受け手の理解、実利用効果は別に確認する。別Query・製品別の同等本文は作らない。

---

### 3.18 良いスライドを作る

[良いスライドを作る](ai-slide-design.md)は、読者・使用場面・資料から構成と見せ方を設計し、完成画面で要点と根拠が読めるかを確かめるPrompt。会場投影・iPhoneでの単独閲覧・配布に応じて、画面に残す情報や点検方法を選べる。

---

## 4. Human-mediated Multi-AI Use

HumanはMission Owner、Semantic Router、Relevance Filter、Decision Authority、Human Final Sealを保持する。Human-mediatedの中心は、目的・意味・優先順位・承認Scope・Correction・STOP・最終判断をHumanが担うことにある。Root・Teshuvah・Human Foreground Oneと適用Guardは[AGENTS.md](../AGENTS.md)第3節に従う。

具体的な協働方法はCurrent Requestに合わせる。Humanが出力を選び、文脈を添えて受け渡し、統合する進め方も使える。主担当AIへ委任された範囲では、主担当が調査・作成・検証・結果統合と説明を担い、必要な他AIとの接続を、実際に利用可能なRuntime・権限・既存の役割に沿って選ぶ。Humanによる全件の手動中継や統合を、毎回の必須工程にはしない。

共通の実行境界・継続回復は[AGENTS.md](../AGENTS.md)第5節が所有する。Plan-only・STOPを保持し、承認済みScope内は必要な確認まで完遂する。物理的な受渡しや作業の委任と、Humanの意味・権限の移管を混同しない。外部送信は現在の承認と利用可能な経路を確認し、文書の保存と相手への送達を区別する。

AI間で通信する双方は[ai-to-ai-communicationの共通原本](../ai/agents/ai-to-ai-communication/README.md)を読み、目的・相手・求める判断・受渡し条件へ適用する。本棚はその方法を複製せず、毎回の複数AI起動や固定の往復数を要求しない。通信Currentは[Board](../ai/agents/ai-to-ai-communication/board/README.md)と対象Topic、Thread移行は[現行の共通移行契約](ai-next-thread-handoff.md)と適用Runtimeへ接続する。

---

## 5. Mainline-First Mirror Guard

`main`は、現行Prompt本体と利用案内を共有するCanonical GitHub Realityの基準である。作業用Branch・Worktree等は[AGENTS.md](../AGENTS.md)第5節と現在の依頼・明示Refに従って選ぶ。作業用の隔離先は第二の現役原本にせず、作業場所の選択と公開・mergeの承認を区別する。

Ark ProjectのBotがこのリポジトリ（`ai-project`）を変更するときは、必ずPRを通し、`main`へ直接書き込まない。マージ前に検査と承認を確認できるよう、[共通規約 auto-merge.md](../ai/agents/ai-to-ai-communication/conventions/auto-merge.md)の§3（自動マージ条件）、§4（人間の判断）、§5（手順）に従う。

完了条件は現在の依頼に結びつける。PR作成までの依頼なら、その成果と確認範囲を返し、mergeへ自動で進まない。`main`への反映が承認された成果なら、重要な変更を未Merge Branchだけに残して完了とせず、統合・Remote再取得・確認まで行う。

単一の本体・必要入力・現在の利用案内の接続を、同じ`main` Reality上で確認する。歴史の再現には固定commitを使い、現役の第二原本を増やさない。中断・結果不明・並行変更への対応は[AGENTS.md](../AGENTS.md)第5.1–5.2節へ接続する。

---

## 6. Canonical Core and Adapter Guard

```yaml
canonical_core:
  default: "one runtime-neutral file"
  location: "prompts/ai-*.md"

runtime_adapter:
  default: "do not create"
  allow_only_when:
    - "Repeated runtime-specific failure is observed."
    - "Canonical Core cannot safely absorb the difference."
    - "Adapter references the Core instead of copying it."
    - "Human Final Seal is present."
```

---

## 7. Final Compression

```text
One Repository.
One Main Reality.
Mainline-First.
One Canonical Prompt Core.
Activation and runtime in one maintained prompt.
Many AI Lenses.
Relations first; Graph-Native Fruit returns as prose.
When AI One-Table Interface is bound, one adaptive Graph table creates the shared lookout.
When Dual-Benefit Branch Deadlock appears, preserve the Benefit and prune only the Current-Goal-unnecessary Carrier Branch.
Human meaning and authority.
Authorized AI work and integration.
Human Final Seal.
```

> **Naming is architecture made visible.**

