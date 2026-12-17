# ChatGPT Plus: Interpreting Message Estimates and Astra 6.3 vs Sol 6.2

**Date:** 2026-12-17 (Europe/Riga)  
**Scope:** ChatGPT Plus with shared usage and local Codex at Standard speed.  
**Status:** Documentation analysis and proposed experimental protocol, not a completed benchmark.

Follow-up to [ChatGPT Plus: Shared Usage, Model Selection and Subagent Control](2026-12-17-chatgpt-plus-shared-usage-and-subagent-control.md). This report refines the earlier recommendation to use Astra only sparingly: its nominal purchased-credit price is not a reliable predictor of its included subscription consumption.

## 1. Official local message estimates

OpenAI's pricing guide [1] lists these estimated local Codex interactions per five-hour period for Plus:

| Model | Estimated local messages / 5h |
| --- | ---: |
| GPT-6.3 Astra | 18–150 |
| GPT-6.2 Astra | 6–50 |
| GPT-6 Astra | 5–45 |
| GPT-6.2 Sol | 17–180 |
| GPT-6.1 Sol | 15–160 |
| GPT-6 Sol | 15–150 |
| GPT-6.1 Terra | 35–285 |
| GPT-6 Luna | 350–3,000 |

These are workload-dependent estimates, not fixed limits, minimum guarantees, or a calibration of identical prompts. The published guide does not specify a standardized reference workload, distribution of reasoning levels, context lengths or number of model calls for these ranges. Cloud tasks may consume more than local interactions. Both five-hour and weekly quotas must have capacity.

## 2. What is a message?

A useful operational interpretation of a local message is one submitted user interaction in Codex. It must not be equated with a fixed token quantity or a single inference call. The exact counting semantics (for example follow-up input during a run) are not specified by the cited documentation.

One instruction may lead to repeated context reads, extended reasoning, tool execution, retrieval, generation, testing, revision and possibly subagents. A one-line rename and a full research draft therefore have very different resource costs even when each is initiated by one prompt. Prompt length alone does not predict consumption.

A simplified workload:

```mermaid
flowchart TD
    A[One submitted instruction] --> B[Read context and retrieve evidence]
    B --> C[Reason and synthesize]
    C --> D[Generate and verify]
    D --> E{More work needed?}
    E -->|Yes| B
    E -->|No| F[Deliver result]
```

OpenAI identifies model choice, context, reasoning, tool usage, retrieval and caching as usage factors [1–3]. A five-hour allowance is an accounting window, not five hours of inference time. A task may exhaust the allowance well before five hours elapse. Both windows count the same metered activity, while their reset schedules differ [2, 4].

### Illustrative heavy-task scenario

A complex research-drafting task at Astra Extra High can plausibly consume a complete five-hour allocation and more than a tenth of a weekly allocation. This is a generalized scenario motivated by user experience, not a controlled benchmark or a publication of account-specific balances. Actual consumption depends on starting capacity, other activity, model, speed, context and effort.

If an isolated task consumes 12 percentage points of a full weekly allowance and 100 percentage points of a full five-hour allowance, at most eight comparable complete tasks fit within that weekly budget, and one fits within a fully replenished five-hour budget, assuming constant consumption, no other metered work and sufficient resets. A five-hour reset alone does not replenish the week. A task using more than 10% of a full weekly allocation leaves room for fewer than ten equivalent tasks in total under the same assumptions.

## 3. Astra 6.3 vs Sol 6.2: included usage and purchased credits

| Metric | GPT-6.2 Sol | GPT-6.2 Astra | GPT-6.3 Astra |
| --- | ---: | ---: | ---: |
| Estimated local messages, 5h | 17–180 | 6–50 | 18–150 |
| Purchased credits / 1M input tokens | 50 | 200 | 200 |
| Purchased credits / 1M cached input tokens | 2.5 | 10 | 10 |
| Purchased credits / 1M output tokens | 250 | 1,000 | 1,000 |

Rates are Standard-speed purchased credits (not USD, API prices or conversion factors for subscription percentages) [1, 5]. Identical quantities of each token class cost Astra four times as many purchased credits as Sol. That does not establish a fourfold difference in included consumption.

The Astra 6.3 and Sol 6.2 published ranges overlap substantially. Comparing the upper endpoints gives 150/180 ≈ 83.3%; comparing the lower endpoints gives 18/17 ≈ 105.9%. These are descriptive endpoint ratios only; they do not represent measured matched-task cost or expected throughput.

**Confirmed:** OpenAI states that Astra 6.3 offers approximately three times the included usage of Astra 6.2 on the same eligible Plus, Pro and Business plans at Standard speed, while their purchased-credit token prices remain unchanged [3, 6]. This is consistent with the estimated ranges changing from 6–50 to 18–150.

**Not confirmed:** equal per-token internal allowance weights, equivalent consumption between Sol 6.2 and Astra 6.3, the exact accounting algorithm, or the absolute five-hour/weekly budgets. There may also be model-specific restrictions. The two models use a shared allowance rather than necessarily having independently spendable quotas.

### Plausible explanations (hypotheses)

1. Improved computational/task efficiency: fewer reasoning tokens, retries or tool calls may complete a comparable task. An independent AdamBench evaluation reported approximately twice the token efficiency of Astra 6.3 versus Astra 6.2 at High reasoning on its test [7]. This is benchmark-specific, not evidence of equivalent Sol consumption or direct subscription accounting.
2. Product-specific allowance policies: OpenAI can choose included-usage weights independently of the purchased-credit rate card. The threefold Astra-generation improvement shows that identical credit prices do not imply identical included usage, but the reason is not disclosed.
3. Reasoning effort and workload shape: a stronger model at Medium may complete a task at lower total cost than another model at Extra High. This is a testable hypothesis, not a universal ordering. A complex Extra High research run may still be very costly.

## 4. Transparency limits

Public documentation describes reset periods, visible percentages, rate cards and approximate local message ranges. It does not disclose an absolute included token budget, a complete per-reasoning-level consumption schedule, a standardized reference message benchmark or a reliable pre-execution budget for an arbitrary agentic task. Plus account rollout, model availability, speed, and separate feature or model limits can also affect behavior.

Use Settings → Usage and the actual limit notice. Instant text interactions remain outside the shared allowance subject to applicable safeguards; escalation and qualifying metered tool use count [2].

## 5. Revised routing recommendation

| Workflow | Starting choice, where available |
| --- | --- |
| Iterative requirements, brainstorming, quick text discussion | Sol Instant |
| Bounded extraction and inventory | Luna |
| Routine narrowly scoped analysis / visual work | Terra |
| General implementation, verification | Sol 6.2 Medium |
| Research methodology, architecture, complex analysis | Trial Astra 6.3 Medium |
| Difficult debugging or synthesis | Sol High or Astra 6.3 Medium/High |
| Exceptionally challenging research tasks | Astra Extra High selectively |

This modifies the earlier recommendation to reserve Astra for only the most difficult tasks. The similar estimated ranges justify a more prominent **trial** of Astra 6.3 Medium; they do not justify assuming it costs the same as Sol. Continue the single-agent default and approval-based delegation policy from the earlier report. Prefer Standard speed for benchmarking. Higher speed and reasoning are separate variables.

## 6. Proposed matched-workload measurement

Record completed-task quality and allowance consumption rather than counting prompts. Use public or synthetic test inputs and avoid publishing account-specific raw balances or confidential materials.

Priority comparisons:

- Astra 6.3 Medium vs Sol 6.2 Medium (matched effort label).
- Astra 6.3 Medium vs Sol 6.2 High (alternative routing).
- Astra 6.3 High vs Sol 6.2 Extra High (alternative routing).
- Luna High and Terra Medium on bounded inventory/document tasks.

Suggested workloads: read-only repository inventory, small documentation update, course material implementation, bug fix with tests, research-methodology review, research draft on frozen supplied sources.

### Procedure

1. Freeze the same repository snapshot, input files, task prompt, acceptance rubric and tool permissions for each matched pair.
2. Start a fresh session per run; record exact model/version, reasoning, speed, local/cloud surface, context policy and cache conditions.
3. Use a single agent by default. Record actual subagent use if any, and isolate it as a separate variable.
4. Record start/end usage readings for both windows privately, timestamp, wall-clock time, retries, tool calls where observable, completion status and quality score. Do not mix in other metered work. Exclude reset-crossing runs from simple differences; indicate meter rounding or delayed updates.
5. Calculate consumption in percentage points (remaining before minus remaining after). Compare paired results with quality; include failed/incomplete runs and subsequent correction costs.
6. Repeat and alternate model order to mitigate order effects; aim for 20–30 representative tasks as an exploratory sample rather than a statistically validated population estimate. Retain uncertainty, variability and unobservable metrics.

Example reporting schema (a template, not measured data):

| Task ID | Model | Effort | Speed | 5h delta (pp) | Weekly delta (pp) | Time | Quality | Agents |
| --- | --- | --- | --- | ---: | ---: | --- | --- | --- |
| INV-01 | Luna | High | Standard | TBD | TBD | TBD | TBD | 1 |
| DEV-01A | Sol 6.2 | Medium | Standard | TBD | TBD | TBD | TBD | 1 |
| DEV-01B | Astra 6.3 | Medium | Standard | TBD | TBD | TBD | TBD | 1 |

A rough capacity estimate for positive measured weekly consumption d is floor(remaining weekly percentage / d), assuming no resets, other tasks, interruptions or changed consumption. Perform the analogous calculation for the five-hour window and respect both limits. This is not an entitlement or a quota predictor for unlike tasks.

## Sources

Consulted 2026-12-17:

1. [ChatGPT Learn: Pricing and included usage estimates](https://learn.chatgpt.com/docs/pricing?codex-pricing-plans=individual)
2. [Understanding ChatGPT and Codex shared usage limits](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits)
3. [Managing usage with GPT-6 Astra](https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-chatgpt-and-codex)
4. [How resets work in Codex](https://help.openai.com/en/articles/20001498-how-resets-work-in-codex)
5. [ChatGPT rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business)
6. [Agentic tools in ChatGPT](https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt)
7. [AdamBench: GPT-6.3 Astra (independent evaluation)](https://adam.new/research/adambench/astra-6-3)
8. [ChatGPT Learn: Model selection](https://learn.chatgpt.com/docs/model-selection)
