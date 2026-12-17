# GPT-6 Reasoning Levels and Controls: Instant, Max, Ultra and Persistent

**Research date:** 2026-12-17 (Europe/Riga)  
**Scope:** GPT-6 family, ChatGPT Plus, Codex desktop and CLI, and the Responses API.  
**Status:** Documentation review and recommendations; not a measured cost or quality benchmark.

Related reports: [Shared usage and subagent control](2026-12-17-chatgpt-plus-shared-usage-and-subagent-control.md) and [Message estimates: Astra 6.3 vs Sol 6.2](2026-12-17-plus-message-estimates-astra-6-3-vs-sol-6-2.md).

## 1. Distinct controls

Model selection, reasoning effort, generation speed, and agent orchestration are separate dimensions. Persistent execution adds another dimension: how long the agent is permitted to continue iterating. These affect task quality, latency and resource consumption differently.

Instant does not mean incapable of logical inference. GPT-6.2 Sol Instant can analyze, compare, perform calculations and explain problems. Its exact internal reasoning-token allocation or mapping to API effort is not publicly documented. The Sol 6.2 API explicitly rejects `none`; this does not prove which internal configuration ChatGPT Instant uses.

## 2. GPT-6 family API capability matrix

Documented fixed reasoning levels in the Responses API, not a guarantee of availability in every ChatGPT or Codex picker. [1–5]

| Model | None | Low | Medium | High | Extra High | Max |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| GPT-6.3 Astra | — | ✓ | ✓ | ✓ | ✓ | ✓ |
| GPT-6.2 Astra | — | ✓ | ✓ | ✓ | ✓ | ✓ |
| GPT-6 Astra | — | ✓ | ✓ | ✓ | ✓ | ✓ |
| GPT-6.2 Sol | — | ✓ | ✓ | ✓ | ✓ | ✓ |
| GPT-6.1 Sol | — | ✓ | ✓ | ✓ | ✓ | ✓ |
| GPT-6 Sol | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| GPT-6.1 Terra | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| GPT-6 Luna | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

Luna, despite its low purchased-credit rate, supports Max. Luna does not support Ultra in Codex. The fact that two models expose the same effort label does not demonstrate equivalent intelligence, token allocation, or subscription consumption.

| Level | API value | Practical interpretation |
| --- | --- | --- |
| None | `none` | No separate reasoning phase requested; still capable of inference during generation. |
| Light / Low | `low` | Brief deliberation for bounded tasks. |
| Medium | `medium` | Default candidate for general professional work. |
| High | `high` | More substantial deliberation and checking. |
| Extra High | `xhigh` | Difficult multi-step or constrained problems. |
| Max | `max` | Greatest fixed reasoning effort on supported models. |

Reasoning effort is adaptive: difficult inputs can consume more tokens even at the same labeled setting. Higher effort generally permits more deliberation. No fixed per-level token budget, usage percentage multiplier, or universal quality ordering is established by this table. [1, 6]

## 3. Combined ChatGPT Plus default selector

Official documented ordering for the default combined interface [7]:

| Model | Reasoning | Shared Plus allowance |
| --- | --- | --- |
| GPT-6.2 Sol | Instant | Text replies not metered (including supported search and uploaded-file analysis); escalation or other qualifying metered activity can count. |
| GPT-6.2 Sol | Medium | Metered |
| GPT-6.2 Sol | High | Metered |
| GPT-6.3 Astra | Light | Metered |
| GPT-6.3 Astra | Medium | Metered |

Select a specific model rather than Default to see available levels. Codex desktop and CLI may expose Extra High and Max where supported by the model, client and plan. Do not interpret the API matrix as the Plus picker matrix; rollout and access differ. Pro may expose its highest Pro/Ultra mode, which is not an entitlement assumed for Plus.

If automatic higher-reasoning escalation is undesirable, disable Higher Intelligence under Settings → General when that setting is present, and select effort explicitly. A text response in Instant is not billed against the shared allowance; selecting higher reasoning or a metered activity can draw from it. [7–8]

## 4. Instant, None and Low

| Feature | Instant | None | Light / Low |
| --- | --- | --- | --- |
| Surface | ChatGPT mode | API setting | API / supported product controls |
| Logical reasoning ability | Yes | Yes | Yes |
| Separate deliberate reasoning | Undisclosed implementation | Not requested | Enabled |
| Sol 6.2 | Yes in ChatGPT | Rejected by API | Supported |
| Luna / Terra | Not documented as equivalent | Supported by API | Supported |
| Shared allowance | Instant text excluded | Not inherently excluded; API bills separately | Agentic use metered |

Instant is useful for iterative research planning, conversational analysis, logical and programming questions. Lower cost does not imply a lack of intelligence; test the answer quality against the task.

## 5. Max, Ultra and Persistent

- **Max:** extended fixed reasoning for a difficult problem. Does not itself mean parallel delegation; standard agent runs can still delegate if enabled. 
- **Ultra:** uses subagents as part of the execution approach for separable work. On eligible Pro accounts, the corresponding highest ChatGPT slider position is Pro; in Codex it is Ultra. Luna supports Max but not Ultra.
- **Persistent:** GPT-6.3 Astra long-running mode in Codex, enabled through Settings → General → Persistent mode and selected via the infinity control where available. It can keep iterating within a turn; effort is fixed while active. Supported API persistent reasoning uses a separate configuration and allows up to 24 hours, not a guaranteed 24-hour execution or a 24-hour Plus quota. Substantial token consumption is possible.

Persistent is separate from selecting fixed Max or Ultra. On supported Codex versions, /persistent and /goal can activate Persistent mode; older /goal behavior may differ. Usual permission and approval policies still apply. [6, 9, 10]

## 6. Degree of control by surface

| Control | ChatGPT web/mobile | Codex desktop | Codex CLI | API |
| --- | --- | --- | --- | --- |
| Model selection | Picker | Picker | /model or flags | Model ID |
| Reasoning selection | Limited picker | Supported levels | /model or config | reasoning.effort |
| Automatic escalation | Setting where present | Explicit selection | Explicit selection | Explicit parameters |
| Default effort | Picker/saved choice where available | Config / saved choice | Config | Application settings |
| Subagent model defaults | Advisory prompt policy | Supported config | Supported config | Application-controlled where supported |
| Concurrent agents | Advisory prompt policy | Supported config | Supported config | Application-controlled where supported |
| Reasoning-token telemetry | Generally not exposed | Depends on telemetry | Depends on telemetry | Usage response fields |
| Maximum generated tokens | No direct control | Version-dependent | Version-dependent | Output token limit |
| Exact reasoning-token allocation | No | Not generally exposed | Not generally exposed | Not generally exposed |

An output-token ceiling is not a precise reasoning-token allocation, and neither is a cap across all invocations in an agentic turn. API usage is billed separately from ChatGPT Plus.

### Codex examples (PowerShell)

Use the interactive `/model` selector to inspect available models and reasoning levels, including additional efforts where exposed.

```powershell
codex -m gpt-6.3-astra -c 'model_reasoning_effort="medium"'
codex -m gpt-6-luna -c 'model_reasoning_effort="high"'
```

These illustrate command-line overrides; check quoting and supported arguments in the installed PowerShell/Codex versions. In particular native argument handling can vary by shell version.

Global configuration example: `%USERPROFILE%\.codex\config.toml`.

```toml
model = "gpt-6.2-sol"
model_reasoning_effort = "medium"

[agents]
enabled = true
max_concurrent_threads_per_session = 2
default_subagent_model = "gpt-6-luna"
default_subagent_reasoning_effort = "high"
```

Merge with existing config. The concurrency setting caps open spawned threads, not all sequential work or costs. Preserve the earlier single-agent-by-default policy, requiring explicit delegation approval. Agent defaults can be overridden by explicit role or spawn settings. No live configuration changes or CLI tests were made for this report. [11, 12]

## 7. Reasoning versus speed

| Setting change | Principal effect |
| --- | --- |
| Medium → High | More deliberation |
| Standard → Fast | Faster generation at the selected effort |
| Fast → Ultrafast | Further speed acceleration on eligible models |
| Max | Extended fixed deliberation |
| Ultra | Parallel agent orchestration |
| Persistent | Sustained autonomous iteration |

Fast speed is not a stronger reasoning level. At usual rates it can consume more allowance for otherwise comparable tasks. As of the research date, Sol 6.2 and Astra 6.3 support Fast where available; Astra 6.3 does not support Ultrafast. Product access, speed rates and promotions vary. Use Standard speed when comparing reasoning configurations. [8, 13]

## 8. Suggested routing for professional work

These are starting points, not established empirical optima.

| Workload | Model | Effort |
| --- | --- | --- |
| General academic discussion, research planning | Sol 6.2 | Instant |
| Structured extraction | Luna | Medium |
| Repository inventory | Luna | High |
| Routine documentation commits | Luna or Sol | Medium |
| Screenshot and interface analysis | Terra 6.1 | Medium |
| Teaching material and ordinary code implementation | Sol 6.2 | Medium |
| Architecture | Astra 6.3 | Light–Medium |
| Research methodology | Astra 6.3 | Medium |
| Doctoral argument review | Astra 6.3 | Medium–High |
| Difficult algorithmic debugging | Astra 6.3 | High |
| Full research synthesis | Astra 6.3 | High–Extra High |
| Exceptional mathematical problem | Astra 6.3 | Max |

OpenAI's model guidance suggests starting with High for Luna, Light for quick Astra 6.3 tasks, and adjusting Sol from the client-selected default. [6] Model and effort should be chosen separately.

Luna High is especially worth exploring for bounded tasks because its standard purchased-credit rates are 2.5/12.5 per million input/output tokens. Astra Light or Medium may be attractive under the improved 6.3 included allowance, despite its purchased-credit rates of 200/1,000. These rates are not direct estimates of subscription meter usage. See the [previous allowance comparison](2026-12-17-plus-message-estimates-astra-6-3-vs-sol-6-2.md).

## 9. Extensions to the proposed benchmark

| Task class | Combination A | Combination B |
| --- | --- | --- |
| Economical analysis | Luna High | Terra Medium |
| Routine implementation | Luna Extra High | Sol Medium |
| Complex implementation | Sol High | Astra Medium |
| Research methodology | Sol Extra High | Astra Medium |
| Difficult problem solving | Astra Medium | Astra Extra High |

Freeze workload, context, acceptance criteria, permissions and speed; record both five-hour and weekly allowance deltas, time, subagent use, retries and result quality. Repeat matched trials; account for reset crossings and meter rounding. No measured results are claimed.

The hypothesis is that a less expensive model with more reasoning may outperform a higher-tier model with less reasoning for some tasks, while the reverse may hold for other tasks. This does not imply equal tokens or costs across reasoning labels. Optimize for completed, verified work rather than model tier or messages alone.

## Sources

Consulted 2026-12-17:

1. [OpenAI API reasoning guide](https://developers.openai.com/api/docs/guides/reasoning)
2. [API deployment checklist: reasoning effort](https://developers.openai.com/api/docs/guides/deployment-checklist)
3. [GPT-6 Astra model](https://developers.openai.com/api/docs/models/gpt-6-astra)
4. [GPT-6.1 Sol model](https://developers.openai.com/api/docs/models/gpt-6.1-sol)
5. [GPT-6 Sol model](https://developers.openai.com/api/docs/models/gpt-6-sol)
6. [ChatGPT Learn: Models and reasoning](https://learn.chatgpt.com/docs/models)
7. [Bringing Chat and Work together](https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt)
8. [Choosing a model in ChatGPT](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt)
9. [Long-running work and Persistent mode](https://learn.chatgpt.com/docs/long-running-work)
10. [Model selection](https://learn.chatgpt.com/docs/model-selection)
11. [Developer settings](https://learn.chatgpt.com/docs/developer-settings)
12. [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
13. [Pricing and speed multipliers](https://learn.chatgpt.com/docs/pricing)
14. [GPT-6 Luna model](https://developers.openai.com/api/docs/models/gpt-6-luna)
15. [GPT-6.2 Sol model](https://developers.openai.com/api/docs/models/gpt-6.2-sol)

The official descriptions are version-sensitive. Verify the actual model picker, installed Codex release and account limits before applying these recommendations.
