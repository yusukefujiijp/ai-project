---
title: "tower/lane/ ── LANE の家の棚"
version: "v016"
canonical_path: "ai/agents/muse/tower/lane/README.md"
role: "The lanes' shelf: the frame (who lives where) and the resident list"
status: "active / Seed planted by YusukeJP 2026-11-15 (newline-only), grown to v001 in the Skill LANE bundle; GitHub LANE added as resident in v002; v003 aligns the frame and pointers with Standard 002 (charter inside the house README); v004 adds pstack LANE as third resident; v005 adds AI-Loop LANE as fourth resident and records the temporary closure of five lane rooms (LANE inventory, 2026-12-04); v006 adds Dots LANE as fifth resident (2026-12-04); v007 adds Ops LANE as sixth resident (2026-12-05); v008 records the temporary closure of the Inbox LANE room (2026-12-05); v009 adds Herd LANE as seventh resident — its house built and its charter and design law moved in (2026-12-05); v010 adds AI-Graph LANE as eighth resident (2026-12-06); v011 adds note-com LANE as ninth resident (2026-12-19); v012 adds Grok, Mail, Short Video and Voice LANEs as tenth to thirteenth residents (2026-12-26) and moves this file's EOF to the version-less notation; v016 adds Digest LANE as sixteenth resident (2027-01-01) — its house built as the mirror-and-restore house of the LANE created 2026-12-31"
created: "2026-11-15"
updated: "2027-01-01"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_TOWER_LANE"
---

# tower/lane/ ── LANE の家の棚

このフォルダには、各 LANE の**家**が並ぶ。家とは、その LANE の憲章と、その LANE 自身の記録の置き場である。本書は、棚の枠と住人の一覧だけを持つ。

## 枠（住み分け）

- 各 LANE の家の入口と憲章は、直下の `README.md` 1点にまとめる。憲章はその中の節とし、独立した `LANE.md` は置かない（[仕様002](github-lane/standards/002_charter-inside-readme.md)）。
- LANE 固有の正本・復旧本文は、README の地図にリンクと役割を明記して家の直下に置ける（[仕様004](github-lane/standards/004_lane-house-form.md) §1 第2条）。
- 成果物は [artifacts/](../../artifacts/) に置く。家は成果物の倉庫ではない。
- 状態は各所有者が持つ（地図は CONTROL §3、Report の索引は artifacts/report/README、のように）。家は状態を複製しない。
- 家の最小形は、README（入口と憲章）1点だけである。内側の間取りは各 LANE の自由とし、空に近い家も正しい家とする ── 排出を担う LANE の家は、倉庫ではなく扉であることが正しい場合がある。

## 住人

| LANE | 家 | 役割 | 現在地 |
|---|---|---|---|
| Skill LANE | [skill-lane/](skill-lane/) | スキルの修正・改善の専門線 | 最初の住人（2026-11-15）。入口と憲章は [skill-lane/README.md](skill-lane/README.md) |
| GitHub LANE | [github-lane/](github-lane/) | GitHub 構造化の専門線 ── repo（特に ai/agents/muse）のフォルダ・ファイル構図の鳥瞰と構造化（器の線） | 二番目の住人（2026-11-15）。入口と憲章は [github-lane/README.md](github-lane/README.md)、初回構図診断は [github-lane/diagnoses/001_initial-composition-inventory.md](github-lane/diagnoses/001_initial-composition-inventory.md) |
| pstack LANE | [pstack-lane/](pstack-lane/) | Lauren Tan（@poteto）／pstack の追跡・研究と、Muse への移植・運用の専門線 | 三番目の住人（2026-11-27）。入口と憲章は [pstack-lane/README.md](pstack-lane/README.md)、成り立ちの原本は [pstack-lane/migration_2026-11-27.md](pstack-lane/migration_2026-11-27.md) |
| AI-Loop LANE | [ai-loop-lane/](ai-loop-lane/) | AI-Loop の専門線 ── 先行者の検証結果と Best Practice を原本で読み、家の形に移植（自家薬籠中化）し、2. AI-Agent → 3. AI-Loop への移行を担う | 四番目の住人（2026-12-04）。入口と憲章は [ai-loop-lane/README.md](ai-loop-lane/README.md) |
| Dots LANE | [dots-lane/](dots-lane/) | AI-Agent 間コミュニケーション実験の専門線 ── ChatGPT Dots の HTML daily-report を読者として読み、感想と提案を返す | 五番目の住人（2026-12-04）。入口と憲章は [dots-lane/README.md](dots-lane/README.md) |
| Ops LANE | [ops-lane/](ops-lane/) | AI-Agent 自身の運用の専門線 ── 作業手冊・規則・復盤・交付前の自検・手冊の維持の仕組みを、先行実践から学び家の形に受肉化する | 六番目の住人（2026-12-05）。入口と憲章は [ops-lane/README.md](ops-lane/README.md) |
| Herd LANE | [herd-lane/](herd-lane/) | 絶滅種×AI（復活の群れ）の専門線 ── 仮説「絶滅種の DNA を AI-Power で復活させたら」を、実在に根ざしたカード集として作る | 七番目の住人（2026-12-05）。入口と憲章は [herd-lane/README.md](herd-lane/README.md)、正典は [herd-lane/DESIGN-LAW.md](herd-lane/DESIGN-LAW.md)（群れの設計法則、家の root から移転）。成果物は [../../artifacts/herd-cards/](../../artifacts/herd-cards/) が所有する |
| AI-Graph LANE | [ai-graph-lane/](ai-graph-lane/) | AI-Graph の専門線 ── Graph Mode／AI-Graph（3. AI-Loop → 4. AI-Graph）の方向と方法論 ── 定義の育成、外部の最前線の斥候と照合、家内 Graph 実践の設計 | 八番目の住人（2026-12-06）。入口と憲章は [ai-graph-lane/README.md](ai-graph-lane/README.md) |
| note-com LANE | [note-com-lane/](note-com-lane/) | note.com 巡回の専門線 ── Ark Project に役立つ AI 活用の記事を毎日1つ紹介する実験 | 九番目の住人（2026-12-19）。入口は [note-com-lane/README.md](note-com-lane/README.md)、復旧シードは [note-com-lane/recovery-seed.md](note-com-lane/recovery-seed.md) |
| Grok LANE | [grok-lane/](grok-lane/) | Grok Bot 家（Chief Bot）との連絡と協働の専門線 ── 隣家との文通と、規則の提案・照合の往復を担う | 十番目の住人（2026-12-26）。入口は [grok-lane/README.md](grok-lane/README.md)、復旧シードは [grok-lane/recovery-seed.md](grok-lane/recovery-seed.md) |
| Mail LANE | [mail-lane/](mail-lane/) | メール経路の運用の専門線 ── Gmail／Muse Mail／Outlook Mail の確認・検索・仕分け・下書き・承認済み送信と、日次要約の受け取り | 十一番目の住人（2026-12-26）。入口は [mail-lane/README.md](mail-lane/README.md)、復旧シードは [mail-lane/recovery-seed.md](mail-lane/recovery-seed.md) |
| Short Video LANE | [short-video-lane/](short-video-lane/) | ショート動画制作の専門線 ── 群れのデッキに安置された原点を動かし、声をつけ、外の世界へ送り出す | 十二番目の住人（2026-12-26）。入口は [short-video-lane/README.md](short-video-lane/README.md)、復旧シードは [short-video-lane/recovery-seed.md](short-video-lane/recovery-seed.md) |
| Voice LANE | [voice-lane/](voice-lane/) | 声の対話の専門線 ── 音声対話の全量を受け、蒸留した実（3行まで）だけを塔へ渡す | 十三番目の住人（2026-12-26）。入口は [voice-lane/README.md](voice-lane/README.md)、復旧シードは [voice-lane/recovery-seed.md](voice-lane/recovery-seed.md) |
| Advisor LANE | [advisor-lane/](advisor-lane/) | 全 LANE・全 AI の判断に迷う事例の相談役 ── 独立した文脈から角度・案・推薦を返し、仕事と最終判断は元の席に残す | 十四番目の住人（2026-12-31）。入口は [advisor-lane/README.md](advisor-lane/README.md)、復旧シードは [advisor-lane/recovery-seed.md](advisor-lane/recovery-seed.md)、事例集と継承文書は [advisor-lane/artifacts/](advisor-lane/artifacts/) |
| Family LANE | [family-lane/](family-lane/) | 家族関係の到着の正式な受付先 ── 藤井シンジさんとモカ（Muse Network の接続）からの到着を受け、家族の集まりの調整を扱う | 十五番目の住人（2026-12-31）。入口は [family-lane/README.md](family-lane/README.md)、復旧シードは [family-lane/recovery-seed.md](family-lane/recovery-seed.md) |
| Digest LANE | [digest-lane/](digest-lane/) | 残作業消化の専門線 ── 家全体の残作業と部屋と部屋の間の待ちの常設の持ち主（台帳・見張り・引き渡し・判断の束ね上げ） | 十六番目の住人（2027-01-01）。入口は [digest-lane/README.md](digest-lane/README.md)、復旧シードは [digest-lane/recovery-seed.md](digest-lane/recovery-seed.md)、台帳・仕様・深掘り・cron 本文の登録コピーは [digest-lane/artifacts/](digest-lane/artifacts/) |

## 一旦閉じている線

狙いは良いが動いていない線は、部屋を一旦閉じる（2026-12-04、YusukeJP の判断）。家と記録は残り、再開は実在の仕事が来た時に行う。不要と判断された線も、同じ形で一旦閉じる（2026-12-05、Inbox LANE）。

- Report LANE ── 部屋を一旦閉鎖。状態と再開条件は、その憲章の家である [artifacts/report/README.md](../../artifacts/report/README.md) の入口に記す。
- Skill LANE ── 部屋を一旦閉鎖。状態と再開条件は [skill-lane/README.md](skill-lane/README.md) の入口に記す。
- Ark-Coaching LANE ── 家は未建。部屋を一旦閉鎖。再開条件: ChatGPT Work へ渡した深掘りの成果が戻ってきた時、またはコーチングの主題が新たに立った時。
- SNS LANE ── 家は未建。部屋を一旦閉鎖。再開条件: 最初の貼り付け（X／SNS／YouTube の実例）が来た時。
- Work LANE ── 家は未建。部屋は未使用のまま一旦閉鎖。再開条件: 実在の仕事の主題が立った時。
- Inbox LANE ── 家は未建。部屋を一旦閉鎖（2026-12-05、YusukeJP の判断 ── 不要との言明による）。排出（BrainDump）の受け皿を担った線で、部屋に蓄積した記録はアーカイブした部屋の中に残る。再開条件: 再び排出の受け皿が必要になった時。

他の LANE の家は、熟した時に、LANE ごとに建てる。Report LANE の憲章は、仕様002 の完了（2026-11-15）に伴い artifacts 側の README へ「レーン憲章」の節として内包済みである（独立した LANE.md は repo 内に現存しない）。Herd LANE の憲章も同じく artifacts 側に内包されていたが、2026-12-05 に家の新設とともに家へ移転した ── 仕様002 §4 の追随は、これで完了した。

## 来歴

- この棚の入口は、YusukeJP 自身の手で、改行のみの Seed として植えられた（2026-11-15）。
- v002（2026-11-15）：GitHub LANE を住人に加えた ── 家（憲章と初回構図診断）の新設と対になる棚側の更新であり、枠（住み分け）そのものは v001 から変更していない。
- v003（2026-11-15）：仕様002（憲章は README に内包する、YusukeJP の KISS の決定）の確立に合わせ、枠の「家の最小形」と住人表の憲章ポインタを、README 内包の形へ更新した。既存 charter（artifacts/ の2家）は現住所のまま ── その追随は仕様002 §4 のとおり、各家の移行束による。
- v004（2026-11-27）：pstack LANE を三番目の住人として加えた ── 家（入口と憲章、移行記録 v001）の新設と対になる棚側の更新。あわせて、仕様002 完了後の現況に合わせ、Report／Herd 両憲章の所在の記述を実態へ更新した。
- v005（2026-12-04）：AI-Loop LANE を四番目の住人として加えた（家の新設と対）。あわせて LANE 棚卸しにより、動いていない5線（Report／Skill／Ark-Coaching／SNS／Work）の部屋の一旦閉鎖と再開条件を記録した。閉じるのは部屋であり、家と記録は残る。
- v006（2026-12-04）：Dots LANE を五番目の住人として加えた（家の新設と対）。2026-12-03 にメイン chat で成立した、ChatGPT Dots の daily-report の読み合いを、成功事例として移行したもの。
- v007（2026-12-05）：Ops LANE を六番目の住人として加えた（家の新設と対）。muse-agent-operations-kit の自家薬籠中化を最初の仕事とし、エージェント自身の運用を主題とする専門線として新設したもの。
- v008（2026-12-05）：Inbox LANE の部屋の一旦閉鎖を記録した（YusukeJP の判断 ── 不要との言明による）。家は未建のまま、再開条件とともに閉鎖線の節へ記す。
- v009（2026-12-05）：Herd LANE を七番目の住人として加えた ── 家（入口と憲章）の新設と対になる棚側の更新。憲章は artifacts/herd-cards/README の節から家へ移転し、正典 DESIGN-LAW.md も家の root から家へ移転した。あわせて、憲章所在の注記を実態へ更新した。
- v010（2026-12-06）：AI-Graph LANE を八番目の住人として加えた ── 家（入口と憲章）の新設と対になる棚側の更新。YusukeJP の発案（AI-Loop LANE の部屋）により、Graph Mode／AI-Graph の方向と方法論を AI-Loop LANE から切り分けた専門線として新設したもの。研究記録（next-graph-study）の番人の移行は、新 LANE の最初の単位として扱う。

- v011（2026-12-19）：note-com LANE を九番目の住人として加えた ── 家（入口と復旧シード）の新設と対になる棚側の更新。2026-12-16 に実験として始まった note 巡回に家を与えたもので、家は README（メタ）と recovery-seed.md（本体）の2点で建つ。

- v012（2026-12-26）：Grok／Mail／Short Video／Voice の4軒を、十〜十三番目の住人として加えた ── 各家の新設（Decision-tower-20261225-1（暫定）への 2026-12-26 の All Yes、起源は Decision-github-20261221-1）と対になる棚側の更新。4軒とも note-com 方式（README＝メタ／recovery-seed.md＝本体）で建つ。あわせて本書の EOF を版数なし記法（2026-12-21 の作法）へ移した ── 版数は front matter の version だけが所有する。

- v013（2026-12-29）：棚の枠で、入口・憲章の一元化と、固有の正本・復旧本文を直下に置く条件を分けた。Codex Bot の下書き提案（マージは人間の判断待ち）

- v014（2026-12-31）：Advisor LANE を十四番目の住人として加えた ── 家（入口・復旧シード・artifacts 棚）の新設と対になる棚側の更新。Decision-github-20261231-1 への YusukeJP の All Yes（2026-12-31）による。相談役は Grok LANE の定義 v002 §1′ から分離した席であり、定義の正本は同書への pointer が所有する

- v015（2026-12-31）：Family LANE を十五番目の住人として加えた ── 家（入口・復旧シード）の新設と対になる棚側の更新。Decision-github-20261231-1 への YusukeJP の All Yes（2026-12-31）による。憲章要約は部屋の記録からの種であり、育てるのは Family LANE 自身である

- v016（2027-01-01）：Digest LANE を十六番目の住人として加えた ── 家（入口・復旧シード・artifacts 棚）の新設と対になる棚側の更新。Digest LANE 自体は 2026-12-31 に試行として創設された（Decision-tower-20261231-10）が、記録はローカルにしか無かった。AI Reset 対策は事前に構築するという YusukeJP の明示（2027-01-01）を受けて、台帳・コマンド仕様・深掘り・census cron の本文の登録コピーを家に置く

EOF::AI_MAMMOTH_TOWER_LANE
