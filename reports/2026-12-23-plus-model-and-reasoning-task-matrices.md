# ChatGPT Plus model and reasoning guide

**23 December 2026 · ChatGPT web and desktop · Standard speed**  
Desktop Codex is identified separately. This guide concerns the personal Plus subscription. It does not assume that an API model, an API effort level or another subscriber’s picker is available in every Plus conversation.

## A practical default

Choose **GPT-6 Luna High** for work where you can describe the result and quickly check it. Use Medium for a literal edit. Choose **GPT-6.1 Terra Medium** when reading a screen, chart or app state is the difficult part. Choose **GPT-6.2 Sol Medium** when the assistant must discover the right change or reconcile several sources. Use **GPT-6.3 Astra Medium** for an expensive decision where challenging assumptions or testing competing explanations could change the result. Keep **Sol Instant** for discussion, rewrites and simple lookups.

The most useful dividing line is whether you can write an acceptance test before starting. A five-file mechanical change can be an excellent Luna task. A one-line change to a metric definition can require senior review.

## Which controls exist?

| Surface | What is established | Consequence |
| --- | --- | --- |
| ChatGPT web and desktop, unified Plus Default | In slider order, Sol 6.2 Instant → Medium → High → Astra 6.3 Light → Medium | Moving right changes both the model and the time it can spend. There is no published guarantee of a monotonic quality increase. |
| Named model in ChatGPT | Open the name above the slider. Luna 6 and Terra 6.1 are supported Plus choices where shown. The levels can vary by project and client. | Select the model first. The default slider omits these lower-cost choices. |
| ChatGPT desktop app | Under Settings → General, look for Available reasoning levels if a level is missing. | Display preferences can hide settings. Enabling them cannot give a model an unsupported level. |
| Desktop Codex | A separate view for code and local projects. Open its own picker, then Advanced if a Power slider appears. OpenAI documents Astra 6.3 Max on Plus in Codex and Luna support through Max. | A Codex option is insufficient evidence of entitlement in web ChatGPT. Pro / Ultra is outside ordinary Plus. |
| Separate Chat and Work tabs if still present | Use Work for Luna 6, Terra 6.1 and Astra 6.3. The old Chat picker used different labels. | Check the version on an existing conversation before comparing runs. |

Sources — [Plus slider](https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt), [model picker](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt), [desktop controls](https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt), [December rollout](https://help.openai.com/en/articles/6825453-chatgpt-release-notes), [OpenAI Support reply on 22 December](https://community.openai.com/t/removal-of-6-2-max-from-regular-chat-and-usage/1434014).

### Access by reasoning level

**D** = documented Plus Default. **V** = observed in a Plus workflow. **P** = a model-specific option to check in the picker before relying on it. **C** = specifically check desktop Codex. **—** = no verified ordinary Plus pairing in the sources reviewed. P and C are conditional. This is a public-documentation snapshot, with no live inspection of an individual account.

| Effort | GPT-6 Luna | GPT-6.1 Terra | GPT-6.2 Sol | GPT-6.3 Astra |
| --- | --- | --- | --- | --- |
| Instant | — | — | D | — |
| Light / Low | P | P | P, especially Sol Work or Codex | D |
| Medium | V | P | D | D |
| High | V | P | D | P, check Codex |
| Extra High | P | P | P | P, check Codex |
| Max | C, model supports it | P, no universal Plus confirmation | P, no universal Plus confirmation | C, documented on Plus |

A [Plus user comparing Windows and web](https://community.openai.com/t/chatgpt-plus-gpt-6-3-astra-work-limited-to-medium-reasoning-on-web/1434896) found Astra **6.3** limited to Medium on web and Astra **6.2** available through Max on desktop. The model versions were different. This cannot establish a platform-wide rule.

## Matrix 1 · What OpenAI recommends

This table separates exact pairings from general advice. “General” means OpenAI describes a model or effort but gives no dedicated task for that exact combination in the cited guides. Availability follows the table above. Light is the UI label for Low where applicable. Light and Instant are distinct.

| Effort | GPT-6 Luna | GPT-6.1 Terra | GPT-6.2 Sol | GPT-6.3 Astra |
| --- | --- | --- | --- | --- |
| Instant | — | — | Quick questions, simple comparisons and searches | — |
| Light | Small, predictable edits and extraction | General · quick writing or visual interpretation | General · short, specific tasks | First pass from a precise brief, following an existing style |
| Medium | Minor file edits in the selection guide’s example | App navigation, records and testable local fixes | Features, bug fixes and drafts for review | Bring an app closer to a design while preserving behavior |
| High | OpenAI’s starting level for Luna. Focused code, transformation and classification | General · multistep visual work | Compare alternatives with interacting constraints | General · complex projects needing deeper checks |
| Extra High | Prioritize updates across apps and solve well-defined constraint problems | General · more difficult multistep work | Iterate through implementation, testing and revision | Reconcile conflicting research and test sensitivity to assumptions |
| Max | General · one demanding problem with extra thinking time | General · difficult single task if offered | General · difficult single task if offered | General · hardest single problems where time and usage are secondary |

Sources — [OpenAI model selection examples](https://learn.chatgpt.com/docs/model-selection), [models and recommended effort](https://learn.chatgpt.com/docs/models), [Plus comparison examples](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt). OpenAI’s general starting point for ChatGPT and Codex is Sol 6.2. The same guidance gives a specific role to Luna for small, frequent jobs. Medium or higher is the documented route to cloud file editing and browser actions in unified ChatGPT. A Light recommendation describes task fit and does not guarantee tool availability.

## Matrix 2 · What recent users report and what to try

**U** marks a use or limitation described by a user at that effort, sometimes across a range of efforts. **V** marks the reported observations. **T** marks a suggested trial without enough direct evidence for that cell. Many coding examples come from Codex sessions. Reports are self-selected and differ in tool access, test coverage, plan and prior context. They are unsuitable for estimating pass rates.

| Effort | GPT-6 Luna | GPT-6.1 Terra | GPT-6.2 Sol | GPT-6.3 Astra |
| --- | --- | --- | --- | --- |
| Instant | — | — | U/V · discussion and rewriting. Check citations for current claims | — |
| Light | T · extract IDs or draft a commit subject | U · quick scoped edits. T · read one screenshot | U · fix a localized failure left by Luna | U · quick second opinion on a difficult issue. Usage comparisons with Sol High vary |
| Medium | V · update known files and commit a reviewed change | U · implement one specified phase or check an app. T · chart review | U · routine coding with less supervision. T · reconcile multiple current sources | U · implement or review a feature. Inspect coupling and duplicated code |
| High | V/U · implement a precise plan, check the diff and run tests | U · recover from a failed local edit or check compatibility across specifications | U · plan and coordinate changes. T · diagnose competing explanations | U · ambitious builds and planning, with maintainability review |
| Extra High | U · reports of slow runs and missed edges. T · time-box one well-specified puzzle | T · reproduce a difficult interface sequence | U · plan a larger task. T · debug with repeated tests | T · challenge the assumptions behind a research result |
| Max | U · some success with slow, supervised coding. T · one isolated hard subproblem | U · an individual code-review recommendation | T · difficult diagnosis with a reproducible test case | T · exceptional investigations where several hypotheses can be tested |

### Evidence behind the second matrix

| Evidence | What it contributes | Limitation |
| --- | --- | --- |
| [16–20 Dec, OpenAI community on Instant searches](https://community.openai.com/t/after-the-chat-work-merge-are-explicit-web-search-prompts-less-reliable-in-instant/1432973) and [contrasting ChatGPT reports](https://www.reddit.com/r/ChatGPT/comments/1yn2n6y/how_bad_is_62_sol_instant/) | One Plus user reported inconsistent source checking on Windows and web. Others found Instant adequate for ordinary conversation. | Speed and a missing source button cannot prove whether retrieval occurred. Check the actual claim against its source. |
| [17 Dec, single-account Plus experiment](https://community.openai.com/t/chatgpt-plus-shared-usage-limits-a-real-world-comparative-benchmark-of-gpt-6-2-sol-gpt-6-and-gpt-5-6/1437366) | One Greek research prompt on Android moved the displayed five-hour and weekly meters by 2 and 1 percentage points on Sol 6.2 Medium and 0 and 0 on Instant. | One run per setting, rounded meters and duplicated response records. This illustrates usage variation only. |
| [26 Nov, Windows Codex log analysis](https://github.com/openai/codex/issues/64131) | A developer analyzed around 4,000 calls. Luna was economical in long sessions and stalled more often on multistep implementation. | Team plan, cache-heavy sessions, predates shared Plus usage. The Sol comparison used 6.1. No conversion to Plus percentages is warranted. |
| [December Codex reports on Luna and Terra](https://www.reddit.com/r/codex/comments/1yez8n9/anybody_using_6_luna_high_and_61_terra_mediumhigh/) and [Plus coding discussion](https://www.reddit.com/r/codex/comments/1ygxmaq/is_anybody_on_the_20_plan_using_sol/) | A precise plan helped Luna. Some users preferred Sol when they had to supervise Luna too closely. One reported Terra used enough additional tokens to offset its lower rate. | Some used multiple agents. No common test suite or consistent effort setting. |
| [Terra experiences](https://www.reddit.com/r/codex/comments/1ybra0v/about_terra/) and [ChatGPT model discussion](https://www.reddit.com/r/ChatGPT/comments/1ynp568/new_models_are_coming_out_so_fast_that_im/) | Reports cover app testing, one implementation phase at a time, and visual or technical planning. Others report missed UI requirements. | Anecdotal and more convincing for narrow workflows than general superiority. |
| [Astra Light vs Sol High](https://www.reddit.com/r/OpenAI/comments/1yo3wcp/63_astra_light_in_chat_above_62_sol_high/), [Plus usage reports](https://www.reddit.com/r/codex/comments/1yimnfu/for_those_who_have_tried_it_how_is_63_astra_usage/), [Astra code quality](https://www.reddit.com/r/codex/comments/1yqoxow/63_astra_is_able_to_reach_the_final_goal_but_the/) | Some users found Astra Light economical. Others saw more usage on Astra. A developer reported working features with redundant validation and unnecessary dependencies. | Different tasks and histories. Functional success and maintainability require separate checks. |

I excluded [a December simulation](https://community.openai.com/t/how-far-does-the-chatgpt-plus-5-hour-allowance-go/1444342) from the measured evidence. Its percentages were projected from published ranges. I found no controlled comparison of Luna High against Sol 6.2 Instant on the same current Plus GitHub tasks.

### What controlled evaluations add

OpenAI reported a 5.4 percentage point increase over the prior Luna at High on AutomationBench and 58% lower task cost. It also reported that Terra 6.1 Medium beat the previous Terra’s best OSWorld 2.1 score. These are comparisons with earlier versions, each on a specific evaluation. They support testing the smaller models for automation and app work. Neither evaluation compares Luna High with Sol 6.2 Instant, and evaluated costs cannot be converted into a Plus meter change.

Sources — [Luna launch evaluation](https://openai.com/index/introducing-gpt-6-sol-and-luna/) and [Terra launch evaluation](https://openai.com/index/introducing-gpt-6-1-terra/).

## What the usage figures mean

At Standard speed, three different quantities matter. Instant text is exempt from shared usage, included Plus usage has two time windows, and purchased credits have a published token rate. The table keeps these separate. The message ranges are for local Codex work per five hours. Cloud work can consume more.

| Model | Estimated local messages / 5 h | Credits per million fresh / cached / output tokens | Credits for 10k fresh + 1k output | Use in a Plus workflow |
| --- | ---: | ---: | ---: | --- |
| GPT-6 Luna | 350–3,000 | 2.5 / 0.25 / 12.5 | 0.0375 | Frequent, testable work |
| GPT-6.1 Terra | 35–285 | 25 / 1.25 / 125 | 0.375 | Visual tasks and local changes |
| GPT-6.2 Sol | 17–180 | 50 / 2.5 / 250 | 0.75 | Diagnosis, synthesis and implementation |
| GPT-6.3 Astra | 18–150 | 200 / 10 / 1,000 | 3.00 | Demanding decisions and cross-system review |
| GPT-6.2 Astra | 6–50 | 200 / 10 / 1,000 | 3.00 | Older comparison baseline if still offered |
| GPT-6 Astra | 5–45 | 250 / 25 / 1,250 | 3.75 | Reproduce an earlier result |
| GPT-6.1 Sol | 15–160 | 50 / 2.5 / 250 | 0.75 | Reproduce or investigate a regression |
| GPT-6 Sol | 15–150 | 50 / 5 / 250 | 0.75 | Older baseline, check the picker |
| GPT-5.6 Luna | No estimate in current table | 5 / 0.5 / 30 | 0.08 | Legacy Work/Codex comparison |

Sources — [OpenAI local usage estimates and speed table](https://learn.chatgpt.com/docs/pricing), [purchased-credit rates](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business), [Astra 6.3 included usage](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt). The calculation uses (fresh × fresh rate + cached × cached rate + output × output rate) / 1,000,000. The example assumes zero cached input and identical billable output. It is an illustration of rate differences, with no attempt to predict a specific job.

- **Luna has substantial room for extra work.** For equal fresh input and output, Sol costs 20 times as many purchased credits as Luna. For cached input alone the factor is 10. Token composition, retries, tool calls and verification time change the practical comparison.
- **Terra has a smaller margin.** Every listed Terra rate is half the corresponding Sol 6.2 rate. Two identical Terra runs cost as much as one Sol run in purchased credits. If one failed attempt already shows a conceptual problem, switch.
- **Astra 6.3 has two different comparisons.** OpenAI gives roughly three times the included Standard usage of Astra 6.2. Both have the same purchased-credit rate, four times Sol 6.2 at equal token counts. The overlapping local message ranges for Sol and Astra 6.3 cannot establish a fixed exchange rate.
- **Use Standard speed.** When Fast is available on Plus, included usage is multiplied by 2.5 for Luna and Terra and 2 for supported Sol 6.2 and Astra 6.3. Regular unified Sol 6.2 is Standard only. The optional older Sol 6.2 Work variant supports Fast and has the same Standard credit rates. [Speed controls](https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt)
- **Check the active level after a tool call.** Instant text can include search, uploaded-file questions or Python without using the shared allowance. An automatic move to higher reasoning does count and may persist. Settings → General → Higher Intelligence can disable automatic switches where available. Settings → Usage shows the five-hour and weekly resets. Both need remaining allowance.
- **Today’s transition.** OpenAI targeted 23 December at 10:00 Pacific time (20:00 Riga) to begin ordinary GPT-5.6 Sol and Terra retirement in the relevant products. GPT-5.6 Luna remains in Work and Codex. The replacement models for affected Codex threads are Sol 6.2 and Terra 6.1. [Retirement notice](https://help.openai.com/en/articles/9624314-model-release-notes) · [Codex changes](https://learn.chatgpt.com/docs/changelog)

## Task guide for teaching, research and development

These are proposed starting points. For each task, the last column describes what would justify a different choice.

| Task | Start with | What to verify or when to escalate |
| --- | --- | --- |
| Rewrite an email or generate a chat title | Sol Instant | Check names, dates and intended tone. |
| Find one current fact on an official page | Sol Instant | Require a dated link to the exact claim. Move to Sol Medium for conflicting versions or missing support. |
| Draft a summary of supplied research notes | Luna Medium | Ensure every assertion is traceable to those notes. |
| Append approved findings to a known Markdown file and commit | Luna Medium | Compare the diff with the supplied text and confirm the target branch and commit. |
| Locate the right documentation page, avoid duplication, update index and commit | Luna High | Verify links, diff and commit. Use Sol Medium if existing policy conflicts with the findings. |
| Convert CSV or JSONL, generate schema checks, or normalize bibliography fields | Luna High | Count records, validate required fields and preserve diacritics. Investigate ambiguous mappings separately. |
| Add C++ unit tests, Python fixtures or a small PowerShell helper | Luna High | Run the tests and include a failure case. Move to Sol if expected behavior is unclear. |
| Create exercises from a specified syllabus and answer key | Luna High | Execute solutions and review ambiguous wording. Use Sol for new assessment design. |
| Produce Latvian course material from a supplied outline | Terra Medium | Review terminology, examples and register. Compare against Luna High on a short sample. |
| Interpret dashboard screenshots or a chart | Terra Medium | Check labels and units and compare values with source data. Use Terra High if a sequence of screens matters. |
| Compare exact hardware models or software editions | Terra Medium for extraction, Sol Medium for judgment | Bind every specification to the exact SKU or version. Keep unknown fields blank. |
| Triage GitHub issues or classify corpus samples | Luna High | Use a fixed taxonomy, allow abstention and audit a stratified sample. |
| Summarize tagging errors from an existing evaluation | Luna High | Verify denominators and error categories in code. Move to Sol High for suspected leakage or invalid labels. |
| Investigate current software behavior across release notes and user reports | Sol Medium | Separate platform, plan, version and date. Move to High when explanations conflict. |
| Diagnose an unknown integration failure | Sol Medium | Produce a reproducer and a failing regression test. Use High when several components can explain the same symptom. |
| Interpret a high F1 score or design an ablation | Sol High | Check split independence, baselines, leakage, uncertainty and counterexamples. Seek an Astra critique if the claim depends on a contested assumption. |
| Explain a timing-dependent failure across a queue, database and UI | Astra Medium if Sol cannot isolate it | Demand competing causal models and a test that would distinguish them. |
| Review a thesis argument or proposed architecture | Sol High, then Astra Medium for unresolved decisions | Request one strongest objection, supporting evidence and a test that could reverse the conclusion. |
| Correlate a sound with a change on screen | Astra 6.3 where audio/video tools are enabled | Verify timestamps against the recording. Availability varies by client. [Media support](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) |

### GitHub example

The standard [ChatGPT GitHub app](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt) is documented as read-only. Direct remote changes require a write-capable tool or an authorized Codex/Git environment. The distinction matters when comparing models. Verify the resulting remote commit independently of the model’s success message.

> In the specified repository, add the supplied findings to the existing relevant Markdown page. Preserve its structure, check for duplicates and update the index only if needed. Keep unrelated files untouched. Run the relevant checks and inspect the diff. If authorized to commit and push, report the branch, changed files, checks and remote commit link. If only a local commit exists, say so. If sources disagree, identify the conflict before changing the claim.

### Evidence that would change the recommendation

For five naturally occurring tasks of each recurring kind, record model, displayed effort, speed, client, comparable context size, five-hour and weekly meter changes, retries, human correction minutes and whether the result passed. Compare like with like. Use a disposable branch or a dry run for repeated coding tests. Count failed attempts in the numerator. Do not mix resets or simultaneous usage into a measurement.

**Displayed allowance spent per accepted task** = total percentage-point drop for the group / number of verified completions. Compute this separately for each meter. If nothing passes, report zero completions and the total spent. Record a flat rounded meter as “no visible movement” for metered work.

For a first comparison, test Luna Medium vs High on documentation, Luna High vs Terra Medium on bounded code, Terra Medium vs Sol Medium on visual tasks, and Sol High vs Astra Medium on one genuinely difficult review. Prefer the least costly setting that meets the quality threshold and keeps human review time acceptable. No benchmark calls were run to create this guide.
