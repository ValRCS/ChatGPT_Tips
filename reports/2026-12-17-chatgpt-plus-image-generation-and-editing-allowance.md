# ChatGPT Plus: Image Generation and Editing Allowance

**Research date:** 2026-12-17 (Europe/Riga)  
**Scope:** ChatGPT Plus after the shared-usage rollout, particularly landscape educational hero images and small iterative edits in the web interface. Codex evidence is identified separately.  
**Status:** Dated documentary research; no controlled account benchmark performed.

## 1. Executive summary

- On Plus accounts migrated to shared usage, generating images draws from the same five-hour and weekly allowances as higher-reasoning ChatGPT and Codex. Both windows matter; refreshing one does not replenish the other. [1–3]
- Instant text conversation (including brainstorming and discussing uploaded files) remains unmetered against these allowances, subject to other safeguards and limits. Invoking image generation while in Instant is **not** exempt. [1–3]
- New generations and generative edits are metered. There is no documented fixed image count per five hours or week, nor a documented discount for trivial corrections. Actual usage varies with reference images, output size and quality. [2–3]
- OpenAI Support acknowledged unusually high consumption and unexpected allowance drops on December 16; a fix was being worked on. No verified resolution was found on the research date. [5]
- This change couples illustration production with coding and research capacity. Even a modest number of images with revisions can reduce the resources available for unrelated work.

## 2. Official evidence and rollout caveat

The December 14 release notes describe combined Chat and Work and shared usage. The shared-usage FAQ explicitly includes images and says percentages cannot be mapped to a fixed number of images, messages or reports. The rate card distinguishes migrated Plus accounts from those with separate limits; older documentation describes the pre-migration model. The current Images help page explicitly explains that image creation counts even in Instant. [1–4]

| Operation | Shared usage on a migrated Plus account |
| --- | --- |
| Brainstorm composition, draft prompts, review an uploaded image in Instant | Not metered as ordinary Instant conversation, unless escalated |
| Generate a hero image | Metered |
| Generatively remove an object, correct a word, or adjust the background | Metered |
| Generate with higher reasoning | Metered; additional reasoning can increase overall consumption |
| Conventional local crop, resize, text overlay, or format conversion | No ChatGPT usage when done locally without ChatGPT |

There is no established cost per edit, fixed public image quota, or confirmed rule that unsuccessful generations are free. The smallness of an instruction is not evidence that the underlying edit is inexpensive. Check Settings → Usage and any applicable feature-limit notices.

## 3. Community measurements (not controlled benchmarks)

| Date | Reported activity | Five-hour consumption | Weekly consumption | Source |
| --- | --- | ---: | ---: | --- |
| Dec 15 | 8 images | ~70% | Not reported | [6] |
| Dec 15 | A couple of corrections and one Sol High request | Remaining fell to 72%; starting balance unspecified | Not reported | [5] |
| Dec 16 | 24 images, Astra 6.2 Medium | 107% cumulative | 28% | [7] |
| Dec 16 | Several images/edits | ~8% of an unspecified allowance | Not distinguishable | [8] |
| Dec 16 | Another commenter reported ~40 images | ~2% of unspecified displayed allowance | Not distinguishable | [6] |

The two reports with explicit generation counts yield the following illustrative arithmetic:

| Metric | 8-image report | 24-image report |
| --- | ---: | ---: |
| Five-hour percentage points per image | 8.75 | 4.46 |
| Weekly percentage points per image | Unknown | 1.17 |
| Extrapolated operations from 100% five-hour allowance | ~11 | ~22 |
| Extrapolated operations from 100% weekly allowance | Unknown | ~86 |

**Do not interpret 11–22 images per five hours or 86 images per week as official quotas or a representative estimate.** These extrapolations assume linear and equal costs in a particular session. Model reasoning, context, reset boundaries, rollout status, and potentially delayed or defective accounting confound the reports. The 107% figure is the user's reported cumulative consumption, not a claim that the meter permits a negative balance. The contrasting ~40-image report illustrates the uncertainty. The report of remaining usage falling to 72% does not establish a 28-point decrease without a known starting balance.

## 4. Official relative and token-based costs

ChatGPT Learn's Codex image-generation documentation reports that built-in generation typically consumes included usage 3–5 times faster than comparable non-image turns, depending on size and quality. This is explicitly **Codex-specific**, not a verified web-chat hero-image multiplier. [9]

Standard credit rates listed in the December 17 rate card [2]:

| Model/token type | Input credits per 1M | Cached input per 1M | Output credits per 1M |
| --- | ---: | ---: | ---: |
| GPT-6.2 Sol | 50 | 2.5 | 250 |
| GPT-6.3 Astra | 200 | 10 | 1,000 |
| GPT-Image-2 image | 200 | 50 | 750 |
| GPT-Image-2 text | 125 | 31.25 | 250 |

The image rate includes reference and generated image tokens; the text rate covers prompt and text output. The current consumer Images product is described as ChatGPT Images 2.6. Do not assume that its exact internal configuration or accounting is identical to Codex's GPT-Image-2 configuration. Credit rates are not a known conversion to included percentage or a promise of per-image prices.

## 5. Support acknowledgment and temporary mitigation

On December 16, an OpenAI Support account in the Developer Community acknowledged reports of disproportionate consumption from a few image generations or edits and unexplained usage drops, and said a fix was in progress. The suggested mitigation was to add all comments in the image editor before submitting them together. [5]

This acknowledges an accounting/consumption issue; it does not promise that the shared policy will be reversed or when a fix will ship. No verification of resolution was found as of December 17.

## 6. Hero image planning scenarios

A single finished illustration may require one initial generation plus several edits. For planning only, let H = finished images, E = generative edits per image, and N = H × (1 + E). Assuming constant illustrative consumption rates F and W (percentage points per operation), estimated totals are N × F and N × W respectively.

For three finished images with two revisions each (nine operations):

| Assumed five-hour cost per operation | Cumulative five-hour equivalent |
| ---: | ---: |
| 1% | 9% |
| 3% | 27% |
| 5% | 45% |
| 9% | 81% |

At assumed weekly rates of 0.25%, 0.5%, 1% and 1.2%, nine operations yield 2.25%, 4.5%, 9% and 10.8% respectively. These are **hypothetical scenarios**, not measured per-image costs. A reliable estimate requires actual account measurements.

## 7. Resource-efficient hero image workflow

1. Use Instant to develop composition, foreground elements, aspect ratio, style, text and exact spelling before any generation.
2. Generate one visually useful base image, with sufficient space for educational content.
3. Review all visual defects before making an edit; batch corrections in the editor in one request where practical.
4. Use HTML/CSS or SVG for titles, labels and diagrams that need precise modification; consider Pillow or ImageMagick for local raster text overlays, crops and resizing.
5. Reuse an artistic panorama or background across related teaching pages where appropriate; keep foreground concept diagrams editable.
6. Reserve generative editing for actual artistic transformations rather than routine format conversion, crop, brightness adjustments or spelling changes.
7. Monitor both balances; avoid unnecessary repeated generations when substantial reasoning/coding work is needed. A separate API workflow may be an option, but incurs separate API billing.

## 8. Proposed controlled account benchmark

Perform the measurements with the next genuinely needed hero image rather than spending allowance on disposable tests.

- Record date/time, account plan, rollout status, interface, model/reasoning effort, prompt, reference count, requested/output dimensions and quality settings if exposed.
- Record both remaining balances and reset timestamps at [Settings → Usage](https://chatgpt.com/settings/usage).
- Start in a fresh Instant conversation, avoid other metered tasks during the test, and record any automatic escalation.
- Measure a text planning turn, an original image generation, a minor generative edit, and optionally a single bundled edit.
- Capture immediate and refreshed readings to detect accounting delay. Exclude reset-crossing measurements from simple subtraction; repeat after any announced fix.
- Report percentage-point deltas rather than treating an integer percentage display as precise token accounting.

| Operation | 5h before | 5h after | Weekly before | Weekly after | Notes |
| --- | --- | --- | --- | --- | --- |
| Instant prompt preparation | | | | | |
| Original landscape hero generation | | | | | |
| One minor generative edit | | | | | |
| One combined edit, if needed | | | | | |

No test images were generated during this documentary research. A future benchmark should be dated and filed under experiments.

## 9. Related research

- [Shared usage, model selection and subagent control](2026-12-17-chatgpt-plus-shared-usage-and-subagent-control.md)
- [Interpreting message estimates](2026-12-17-plus-message-estimates-astra-6-3-vs-sol-6-2.md)
- [Instant-first and approval-based escalation](2026-12-17-instant-first-approval-based-escalation.md)
- [Agentic image processing and binary publishing](../experiments/2026-12-03-agentic-image-processing-and-binary-publishing.md)

## Sources (accessed 2026-12-17)

Official documentation:

1. [Understanding shared ChatGPT and Codex usage](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits)
2. [ChatGPT rate card for Plus, Pro and Business](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business)
3. [Images in ChatGPT](https://help.openai.com/en/articles/11084440-images-in-chatgpt)
4. [ChatGPT release notes (December 14, 2026 entry)](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)

Community evidence:

5. [OpenAI Developer Community: shared limits and image generation; Dec 16 support acknowledgment in post 9](https://community.openai.com/t/new-shared-usage-limits-are-making-image-generation-unusable-for-plus-users/1431918/9)
6. [Reddit: eight images consumed 70% of five-hour usage](https://www.reddit.com/r/ChatGPT/comments/1yl5y27/generating_8_images_consumed_70_of_my_5hour_usage/)
7. [Reddit: 24-image report with Astra 6.2 Medium](https://www.reddit.com/r/ChatGPT/comments/1ymngdz/new_update_made_chatgpt_plus_unusable/)
8. [OpenAI Developer Community: merger and shared usage concerns](https://community.openai.com/t/the-merger-of-chat-and-work-usage-limits-is-undermining-what-made-chatgpt-so-valuable-to-me/1432177)

Additional official documentation:

9. [ChatGPT Learn: Codex image generation](https://learn.chatgpt.com/docs/image-generation)

**Bottom line:** Image creation and editing are now competing with research and code execution on migrated Plus accounts. The exact practical capacity of ordinary hero-image workflows remains unmeasured; conservative planning and batching are advisable until the accounting issue is resolved and personal measurements are available.
