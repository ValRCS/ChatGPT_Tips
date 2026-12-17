# ChatGPT Plus: Shared Usage, Model Selection and Subagent Control

**Research date:** 2026-12-17 (Europe/Riga)  
**Scope:** ChatGPT Plus, combined Chat/Work experience, and local Codex; web, mobile and desktop where supported.

This is a reconstructed follow-up to the December 17 discussion, with official references checked on the same date. It preserves the findings and suggested configuration rather than claiming to be a verbatim transcript. Product rollouts, model availability, rates and configuration schemas can change.

## 1. Shared allowance and the planning workflow

For Plus accounts migrated to shared usage, ChatGPT and Codex consume the same included allowance for metered activities. Both the five-hour and weekly windows matter. A reset of one does not refill the other. The allowance is not a fixed message count; model, context, reasoning, generated output, tool activity and task complexity affect consumption. Check **Settings → Usage** for account-specific status and reset times. [1–3]

| Activity | Shared allowance implications |
| --- | --- |
| Instant text chat, including web search, questions about uploaded files and Python analysis | Does not draw on the allowance; other safeguards, upload and storage restrictions still apply. |
| Medium/High or higher reasoning; advanced models such as Astra | Metered. |
| Automatic escalation from Instant | The escalated work counts. |
| Codex execution | Metered, whether the task is local or cloud-based; cloud workloads may consume more. |
| Voice and image generation | Metered even if the request began in Instant. |
| Work-style cloud file creation/editing, slides, sites, interactive browser actions | Generally requires Medium or higher; metered work is not equivalent to Instant analysis of an uploaded file. |
| Deep research | Treat as a separate advanced activity, not as ordinary Instant web search; check feature-specific limits and account usage. |

**Practical setting:** in **Settings → General**, turn off **Higher Intelligence** (where exposed) to avoid automatic escalation. Choose Instant deliberately for unrestricted conversational planning, brainstorming, iterative clarification, and quick research. Select higher reasoning explicitly for implementation. Availability, wording and behavior may differ across rollout cohorts and surfaces. [1, 4, 5]

The chief workflow drawback is added decision friction: rapid back-and-forth planning should not require constant attention to a meter. A higher subscription allowance may defer exhausting it but does not restore automatic, cost-insensitive routing. The practical mitigation is to separate the inexpensive planning loop from the metered execution loop.

## 2. Model selection and relative resource costs

Standard purchased-credit rates as checked on December 17, 2026, from the official rate card [3]. These are **credits per million tokens**, not dollars, API rates, or a guaranteed conversion from the included Plus percentage.

| Model | Input | Cached input | Output | Typical role (recommended) |
| --- | ---: | ---: | ---: | --- |
| GPT-6 Luna | 2.5 | 0.25 | 12.5 | Extraction, inventory, narrow search and simple transforms |
| GPT-6.1 Terra | 25 | 1.25 | 125 | Routine analysis, small changes and checks |
| GPT-6.2 Sol | 50 | 2.5 | 250 | General implementation, verification and substantive analysis |
| GPT-6.3 Astra | 200 | 10 | 1,000 | Difficult architecture, ambiguous debugging and complex research |

For the same uncached input and output quantities, the nominal rates are in the ratio 1:10:20:80 (Luna:Terra:Sol:Astra). Actual work may require different token counts, reasoning depths and retries; a cheaper model is not necessarily cheaper for every completed task. Cached input, speed multipliers and model-version differences matter. In particular older GPT-6 Astra has a different rate; do not generalize this table to every Astra or Terra version. Fast modes can consume more.

**Same-day follow-up:** [Interpreting message estimates and Astra 6.3 vs Sol 6.2](2026-12-17-plus-message-estimates-astra-6-3-vs-sol-6-2.md) revises the Astra selection recommendation below in light of published included-usage estimates. The purchased-credit rate card is not a proxy for included allowance consumption.

Recommended progression:

1. Sol Instant for ordinary text discussion, requirements, questions and quick analysis.
2. Sol Medium for most implementation and tool-based tasks.
3. Sol High or above when the task demonstrably needs stronger reasoning.
4. Astra selectively, after evidence that Sol is inadequate or when the cost of a difficult failure justifies it.
5. Where selectable, use Luna or Terra for carefully bounded, low-risk subtasks rather than employing a premium model indiscriminately.

## 3. Subagent controls: hosted ChatGPT versus local Codex

Hosted ChatGPT: specify one agent by default, whether delegation is allowed, a maximum of two concurrent subagents when requested, preferred models and effort, and a reporting requirement. Such natural-language instructions describe a policy, **not an enforceable billing or runtime quota**. Different hosts may select models, tools and concurrency differently; do not assume administrators can configure the hosted runtime via local TOML. Ask for the actual number of agents and models used, or state when that information is unavailable.

Local Codex offers more explicit configuration, named roles and inspection through the subagent UI (including `/subagents` where available). Agents can retain context for follow-up work. A cap on open threads is not a cap on total sequential spawns, tokens or cost. Defaults do not prevent an explicit spawn from choosing other settings; custom role settings can supersede them. Permissions inherit from the parent; instructions alone do not constitute a read-only sandbox. [6–7]

### Global configuration example

Illustrative Windows path: `%USERPROFILE%\.codex\config.toml` (equivalent to `~/.codex/config.toml` on other platforms). Merge with existing configuration instead of replacing it wholesale. Confirm accepted model identifiers and reasoning settings in the installed Codex version and subscription.

```toml
model = "gpt-6.2-sol"
model_reasoning_effort = "medium"

[agents]
enabled = true
max_concurrent_threads_per_session = 2
default_subagent_model = "gpt-6-luna"
default_subagent_reasoning_effort = "high"

[goals]
max_goal_token_budget = 100000
```

The `[agents]` settings express a concurrency limit and fallback choices. To disallow delegation at the tool level, consider `enabled = false` in compatible versions/backends; the current source indicates that feature switches may override this. Check the actual installed runtime. A goal budget bounds an individual goal where supported; it is **not** a spending cap, account allowance, or guarantee that all tasks remain under 100,000 tokens. [6–7]

### Project-scoped explorer

Example file: `.codex/agents/explorer.toml`.

```toml
name = "explorer"
description = "Bounded read-heavy repository inventory and evidence extraction."
model = "gpt-6-luna"
model_reasoning_effort = "high"
developer_instructions = """
Inspect only the requested scope. Do not edit files or delegate.
Return concise findings, file paths, and uncertainties.
"""
```

This example reconstructs the prior suggested role; wording is illustrative. A role called explorer can override the built-in role of that name. Verify the supported schema against the actual installed release. [6]

## 4. Resource management policy

Suggested reusable project instructions (for example in a project instruction or AGENTS.md):

```text
Use a single agent by default. Do not spawn subagents unless I explicitly
request or approve delegation. When approved, use at most two concurrent
subagents unless I authorize a higher limit.

Prefer Luna for extraction/inventory, Terra for routine analysis, and Sol
for implementation and verification. Reserve Astra for genuinely complex
work. Select the least expensive suitable model and reasoning level where
selection is supported; do not claim to control models that are unavailable.

Do not delegate recursively. Avoid redundant analyses, repeated retrieval
and overlapping work. Explain why materially more expensive processing is
necessary and request approval before undertaking it.

Report the number of subagents used, their models, reasoning levels and
assigned roles, if observable. If no subagents were used, say so when an
execution/resource report is requested. Disclose unavailable metrics.
```

Apply this policy alongside technical controls, not in place of them. A local configuration cannot enforce the same behavior in hosted sessions. Monitor actual allowance, prefer narrow scopes, and retain durable findings in Markdown/Git for later reuse instead of repeatedly rebuilding context. Keep an execution record when comparing consumption; compare similar jobs rather than treating nominal credit ratios as measured savings.

## 5. Evidence, caveats and follow-up

- Shared usage is subject to account rollout. If an account still has separate tabs or limits, its actual settings and limit notices take precedence.
- The earlier discussion's rates were recovered and checked against the current official rate card; its original citations were incomplete. The URLs below are independently located references, not reconstructed historical citations.
- Examples are configuration templates, not a local execution or billing benchmark. No live Codex settings were changed or measured for this report.
- Model strings, feature switches, goal support and commands may vary by version. The code schema and documentation describe available settings; verify local behavior before relying on enforcement.
- The complete original answer was not available; the recovered findings, numerical table, configuration examples and resource policy are preserved, with reconstructed example wording clearly identified.
- Avoid publishing personal account balances, confidential work details or credentials.

## Sources

Official references checked 2026-12-17:

1. [Understanding ChatGPT and Codex shared usage limits](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits)
2. [Managing usage with GPT-6 Astra in ChatGPT and Codex](https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-chatgpt-and-codex)
3. [ChatGPT rate card for Plus, Pro, and Business](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business)
4. [Bringing Chat and Work together in ChatGPT](https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt)
5. [Choosing a model in ChatGPT](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt)
6. [Codex subagents documentation](https://learn.chatgpt.com/docs/agent-configuration/subagents)
7. [Codex configuration types (upstream source)](https://github.com/openai/codex/blob/main/codex-rs/config/src/config_toml.rs)
8. [Deep research in ChatGPT](https://help.openai.com/en/articles/10500283-deep-research-in-chatgpt)

## Related repository material

- [Earlier Plus usage optimization and model routing](../workflows/2026-09-01-chatgpt-plus-usage-optimization-model-effort-and-tool-routing.md)
- [Programming workflow and model routing](../workflows/2026-09-02-1954-EEST-chatgpt-programming-workflow-model-routing.md)
- [Dots supervision policy and activity ledger](../configuration/2026-12-15-dots-supervision-policy-and-activity-ledger.md)
