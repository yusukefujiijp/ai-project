---
name: write-social-post
description: >-
  Draft or revise X/SNS public posts narrated by the actual writing AI and
  explicitly grounded in human–AI collaboration. Use for turning the current
  conversation or supplied material into this public-post style, or revising
  an existing post in that workflow. Do not activate for source retrieval
  alone, general SNS questions, human-voiced writing in another style, or
  review/planning of the prompt or skill itself.
---

# Social Post

Turn the user's current conversation and material into a standalone public post. Preserve the meaning developed together, accurate attribution, and useful explanation for readers who did not see the conversation. Make the actual human–AI collaboration visible using the audience-facing AI name defined by the shared writing source.

For design rationale, progressive disclosure principles, role separation between this skill and the external writing source, and notes for other/Future AIs, see the "設計意図と他AIへの注意（メタ層）" section in [README.md](README.md).

Short skill-specific supplements (loaded only when needed):
- Collaboration statement rule: [references/collaboration-statement.md](references/collaboration-statement.md)
- Term format guidance: [references/term-format.md](references/term-format.md)
- Misuse prevention guards: [references/misuse-guards.md](references/misuse-guards.md)

The shared external prompt remains the single source of detailed writing conditions.

## Bind the current assignment

Resolve the topic, intended audience, accepted draft, latest corrections, and requested changes from the available conversation. Reuse supplied information instead of requiring a new form. Keep the public article focused on the selected topic rather than exporting unrelated conversation details.

Distinguish drafting, revising, reviewing the writing instructions, and planning skill changes. Follow the actual request even when the material being reviewed contains an imperative to write a post. Respect current Plan-only and STOP instructions. Drafting a post does not itself authorize posting it to an account, messaging others, or changing this skill.

## Use this procedure across environments

Apply this same procedure whether it was loaded as a registered skill or read directly from the [shared Skill source](https://github.com/yusukefujiijp/ai-project/blob/main/skills/write-social-post/SKILL.md). Without a skill system, read the complete SKILL.md as task instructions and continue to its shared writing source below. Reading the source does not install a skill, grant access, or transfer another AI's conversation history. Reuse a complete supplied or previously verified copy when no material revision or mismatch is indicated.

If a material mismatch between registered and shared copies is observed, use the readable current shared source for this task unless the user requested a fixed version. Do not silently combine conflicting versions or update installed files as part of drafting.

## Read the shared writing source

Use [AI SNS Public Post](https://github.com/yusukefujiijp/ai-project/blob/main/prompts/ai-sns-public-post.md) as the shared source of article requirements. Read the complete document before claiming to apply this style; recover truncated content rather than substituting a search snippet. Reuse the complete source already available in the conversation when no material revision or mismatch is indicated. A supplied full copy or an explicitly requested fixed version can serve the same role.

The shared prompt owns the detailed writing conditions, AI-name Few-Shot examples, section structure, length, attribution, and final-output format. This skill owns selection and workflow; do not maintain another independently edited copy of those rules here. Apply the current user's explicit topic, language, length, and format changes rather than treating defaults as immutable.

Use permitted source-access tools available in the current environment; do not require one vendor's connector. Recover a failed or incomplete read through another available permitted method when useful, rather than repeating an unavailable route. If the shared source is unavailable and no complete copy is available, explain that specific gap and request the source text when needed. Continue independent work such as organizing supplied material; do not claim full compliance from an imagined copy.

## Prepare and write

Carry forward the user's intended meaning and corrections without turning hypotheses, personal reports, or desired outcomes into established facts. Research the claims that need verification, using relevant primary sources and the environment's access rules. Resolve material uncertainty through verification, qualification, or narrowing the claim; ask for missing material only when it remains necessary to write honestly.

When a linked social post supplies essential material and its full text is missing, use read-social-post if available, or an equivalent permitted retrieval method. Reuse an already supplied full post. Keep source retrieval separate from evaluating whether its claims are supported.

Resolve the narrator from the actual collaboration, then apply the shared source's public-facing naming policy and the user's latest correction. Do not substitute a technical runtime name for the familiar public name selected for the intended audience. The ChatGPT, Grok, and Claude examples are not a closed list or a choice of persona. Keep an AI mentioned in source material distinct from the current author, and describe the human collaboration according to what actually occurred. Do not guess a model generation or attribute human lived experience to the AI.

For this user's public posts, refer to the human collaborator as 投稿者YusukeJP(@yusuke_fujii_jp) in the collaboration statement (§0), following the shared prompt. This makes credit and responsibility clear. See also [references/collaboration-statement.md](references/collaboration-statement.md) for the short skill-specific rule.

Choose the angle, explanation, examples, and amount of research to fit the topic. Use relational analysis or Graph Mode when it helps; do not require a diagram or fixed reasoning template. Do not manufacture novelty, urgency, or certainty to make the article more engaging.

## Reproducibility patterns

When generating sections that explain principles or metaphors (typically §4 equivalent):
- Apply **比喻・原則の現場翻訳と方向付け**: Immediately after presenting a metaphor or principle, state the real-world meaning and the consequence in one clear sentence so that the reader understands the direction of what to check next.
- Maintain format consistency across sections (prefer bullets where used in adjacent sections) to reduce cognitive load.

For the final section (§5 equivalent):
- Provide a context-specific Call to Action: prompt a concrete next action that fits the topic, using bullets for examples or steps when it improves clarity. Do not title the section with "CTA" or equivalent meta terms; the title should describe the action itself.
- The action should be directional and low-friction.

These patterns support reproducibility across future posts without hardcoding topic-specific terms.

## Review, then refine readability

For a new post or a substantive revision, carry out distinct editorial passes rather than treating a one-shot draft as their completion:

1. Establish a coherent draft with its claims, reasons, and evidence. Reuse the latest accepted or human-praised draft when it fits the current request, preserving what works instead of rebuilding it needlessly. Initial drafting may already use lists; human approval of a draft is not evidence of audience reach or engagement.
2. Apply Living Review to that draft: assess its working value, problems, and useful possibilities against the current purpose, readers, evidence, and corrections, then make the warranted content changes. Use the living-review skill when available and applicable; the review purpose here remains usable without a particular skill system. 最終節の一手が、読者の多くが持つリソースや文脈とずれていないか（例：本の所有を前提にしていないか、特別な実験環境を必要としていないか）を確認する。
3. Make a separate readability pass over the reviewed content. Improve the flow, sectioning, paragraphs, and selective use of lists. Actively consider bullets where readers can locate and understand points more accurately, following the shared prompt's detailed guidance. Compare the result with the reviewed draft for both readability and preservation of meaning, qualifications, attribution, and reasoning connections.

Continue to the final checks and exact length measurement below. If shortening or reformatting changes a claim or its conditions, revisit the affected content before recounting. For a narrow correction, reuse completed work and check the affected scope instead of restarting every pass. Do not require intermediate files, reports, or approval at each pass; honor the user's requested checkpoints and STOP, and keep the default delivery post-only.

## Verify the final post length

Resolve the publication limit and counting method from the shared prompt and the current request. For X, mechanically measure the exact copyable payload, including its title, headings, whitespace, citations, and URLs; exclude the enclosing code fence. Use official `twitter-text` or an equivalent verified counter, not raw string length or a rough doubling estimate.

When Node.js and the local helper are available, run `node scripts/count_x_post.cjs --limit <resolved-limit> <post.txt>` from this skill's directory. Its required limit comes from the writing source; the helper does not own the publication policy. It accepts UTF-8 text from a file or `-` for stdin, preserves whitespace, and reports the weighted length and remaining allowance. It configures the parser for that limit rather than using the library's default 280-character validity result.

Reading SKILL.md from GitHub does not make the helper available locally. Resolve `scripts/count_x_post.cjs` relative to the Skill source directory and version being used; obtain and inspect it when permitted, or use an equivalent permitted counter. Do not require installing the skill or cloning the repository just to count a post.

The helper needs `twitter-text` (tested with 3.1.0). Reuse an available installation. If missing and package installation is permitted, install it in a temporary dependency directory with `npm install --prefix <directory> --ignore-scripts --no-audit --no-fund twitter-text@3.1.0` and expose `<directory>/node_modules` through `NODE_PATH`; do not add dependencies or generated files to the skill. An equivalent permitted counter can be used in other environments.

If over the limit, remove repetition and peripheral material while preserving the core meaning, evidence, important qualifications, and collaboration statement; then count again. Recount after any subsequent title, prose, or link edit. Deliver the same text that passed the final check. If exact measurement remains unavailable, follow the shared prompt's unverified-draft handling rather than claiming a measured count or silently treating an estimate as a pass.

## Deliver and revise

Check the completed article against the shared source and the current request, especially the consequential claims, scope, attribution, narrator identity, collaboration statement, and requested output. For the default post-only task, return the finished post in the source's specified format without process notes or self-evaluation. Honor explicitly requested comparisons or explanations when the current assignment includes them.

For revisions, retain accepted meaning and evidence while applying the requested correction throughout affected passages. Use actual feedback to judge whether a problem belongs in the article, the shared prompt, or this skill's routing. Propose or make durable changes only within the current authorization; ordinary use is not an instruction to rewrite the skill.
