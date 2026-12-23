# Automatic model routing for ChatGPT and Codex

**Research date** 23 December 2026  
**Scope** Personal ChatGPT Plus, Codex, external coding harnesses and API routers. Product availability and third-party integrations can change. Examples are proposed configurations unless explicitly attributed to a source.

## Findings

ChatGPT can escalate reasoning automatically from Instant. OpenAI documents that higher reasoning can remain selected for follow-ups and that users can manually return to Instant. I found no documented user-configurable policy that automatically selects Luna High for a routine commit after an Astra investigation. [Chat and Work together](https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt) · [Agentic tools](https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt)

A December 16 [community feature request](https://community.openai.com/t/bidirectional-automatic-model-switching-and-natural-language-model-control/1433245) describes this asymmetry. The [Codex per-thread Auto proposal](https://github.com/openai/codex/issues/34278) discusses selection of both model and effort. A feature request does not establish a shipped native feature.

## Routing options

| Option | Selection | Subscription and limitations |
| --- | --- | --- |
| Native ChatGPT | Automatic escalation from Instant, manual model picker | Plus shared allowance where enabled; no documented custom bidirectional rules |
| [Codex App Server](https://learn.chatgpt.com/docs/app-server) | Client can set model and effort at turn/start | Codex with ChatGPT sign-in uses plan allowance. A custom client must implement routing |
| [Pi Auto Router](https://pi.dev/packages/@cafeshop-ai/pi-auto-router) | Classifies each user message and selects model and effort | Third-party extension. Verify provider authentication and entitlement for each configured route |
| [Pi Auto Model](https://pi.dev/packages/pi-auto-model) | Virtual model with capability, cost, context and cache policies | Third-party extension. Subscription cost estimates may be unknown |
| [Pi Jev Model Router](https://pi.dev/packages/pi-jev-model-router) | Typed decisions, configurable tiers and quota guards | External classifier credentials may be needed. Quota reader uses an internal endpoint |
| [Agent Router](https://github.com/FlorianBruniaux/agent-router) | Routes planning, execution and verification to separate host processes | Experimental Codex and Claude Code orchestration. Authors report limited validation |
| [Reasoning Router](https://github.com/robertn702/reasoning-router) | Chooses effort for a fixed generation model | Plugin or proxy; check provider compatibility and classifier billing |
| [Codex Model Routing](https://github.com/peterjohannmedina/codex-model-routing) | Advisory route recommendations and budget checks | Does not automatically change the current native model |
| [OpenRouter Auto](https://openrouter.ai/docs/guides/routing/routers/auto-router) and [Auto Code](https://openrouter.ai/docs/guides/routing/routers/auto-code) | Select model and effort with cache and session signals | OpenRouter billing, separate from Plus |

The third-party projects were assessed from their documentation and available source. They were not installed or independently benchmarked.

## A concrete example from Pi

The [Pi Auto Router configuration](https://github.com/cafeshop-ai/pi-packages/blob/HEAD/packages/pi-auto-router/src/config.ts) defines Luna Max for fully specified mechanical work, Sol High for ordinary implementation and Astra Extra High for complex work. It explicitly treats an approved routine commit of completed work as low complexity even if the earlier work was difficult. Its model versions are older than the current 6.2 Sol and 6.3 Astra choices.

The extension classifies a new user message using bounded recent context, retains the selection through tool calls and retries, and classifies again on the next user message. Conflict resolution, security review and deciding what to commit require independent assessment. Classification can fall back to the configured medium route on timeout. Review the [package documentation](https://pi.dev/packages/@cafeshop-ai/pi-auto-router) before installation.

## Decision models

| Candidate | Deployment | Published characteristics |
| --- | --- | --- |
| [OpenAI Decisions](https://developers.openai.com/api/docs/guides/decisions) | API, GPT-6 Luna | Structured choices and probabilities. Standard uncached input $0.10 per million tokens, no output charge |
| [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | Google Decisions API | Released December 15. Google reports 120–170 ms and $0.10 per million input tokens |
| [TypeSafe Jev](https://typesafe.ai/) | Hosted decision API | Used by several Pi extensions and routing services |
| [S1 LLM Auto Router](https://huggingface.co/decisionmodels/s1-llm-auto-router) | Local ONNX, MIT | 183 MB, CPU inference, seven decisions per request |

At $0.10 per million input tokens, 1,000 decisions with 1,000 input tokens each cost $0.10 before applicable pricing adjustments. Classification costs and context transfer must be included in the comparison. The OpenAI Decisions API requires API access and separate billing.

The S1 model card reports 89.8% category accuracy and 74.2% routing agreement on 2,175 synthetic multilingual requests. Its reference labels came from model consensus. This measures agreement with a routing policy and does not establish downstream task success. The authors report 14–26 ms median CPU inference on their tested machines.

A [Hacker News commenter](https://news.ycombinator.com/item?id=50914472) identifying as a Google employee described companies using decision models to route requests to expensive models. The commenter explicitly disclaimed involvement with the Gemini Decision team. This is anecdotal industry context.

## Subscription integration

[OpenAI's Sign in with ChatGPT directory](https://learn.chatgpt.com/docs/sign-in-with-chatgpt) lists Pi, OpenCode, OpenClaw and T3 among open-source integrations. Eligibility and model choices depend on account and integration. Signing in does not automatically transfer ChatGPT conversations or memories. Review permissions and app usage limits in ChatGPT settings.

[Models and inference](https://developers.openai.com/siwc/token-sharing-open-source/models-and-inference) documents the public Responses endpoint for eligible ChatGPT plan integrations. Use the supported authentication flow and account-specific model list. A cached catalog alone does not establish entitlement.

[Codex App Server](https://learn.chatgpt.com/docs/app-server) supports model and effort overrides in `turn/start`. Overrides become defaults for subsequent turns, so an automatic client should explicitly supply both on every routed turn. `account/rateLimits/read` and `account/rateLimits/updated` expose usage windows. A custom client can use those signals to inform routing. The standard ChatGPT web interface does not expose this client policy.

## OpenRouter and caching

OpenRouter's [November 6 release](https://openrouter.ai/blog/announcements/auto-and-auto-code-routers/) introduced revised Auto and Auto Code routers. The service rates requests, chooses a model and effort using performance, pricing and cache signals, and carries session information forward. Use a session ID and inspect routing metadata. Restrict allowed models where appropriate. Each request bills at the selected model's rate.

The [Auto documentation](https://openrouter.ai/docs/guides/routing/routers/auto-router) lists global and US availability, excluding its dedicated EU data region. Check data policy before sending institutional content. OpenRouter cannot spend a ChatGPT Plus allowance.

## Proposed routing policy

Start with deterministic rules for clear tasks, then classify ambiguous requests using recent context. Select a model and effort before each user turn. Keep a stable route through tool calls unless a verified failure requires reassessment.

| Task | Proposed starting choice | Escalation trigger |
| --- | --- | --- |
| Reformat supplied text | Luna Medium | Meaning changes or requirements conflict |
| Commit reviewed changes | Luna High | Conflicts, unclear scope or failed checks |
| Implement specified change | Luna High | Unexpected behavior or failing tests without a clear cause |
| Investigate unfamiliar code | Sol Medium | Multiple plausible causes across services |
| Synthesize conflicting evidence | Sol High | Consequential unresolved assumptions |
| Review difficult research or architecture | Astra Medium | Further reasoning can change the decision |
| Interpret complex screenshots | Terra Medium, optional | Visual ambiguity or missing evidence |

These choices are hypotheses for evaluation. Terra is optional because its advantage over Sol depends on completion rate and total usage. Keep user overrides and explicit spending ceilings. If a quality-critical task exceeds the budget, request a decision or defer it.

A sample pacing measure divides the fraction of weekly allowance remaining by the fraction of the week remaining. Apply the same reasoning to the five-hour window. Low ratios can favor cheaper routes for discretionary work. Calibrate thresholds using observed usage and avoid treating rounded percentages as exact measurements.

## Evaluation

Compare fixed Luna High, Sol Medium, Astra Medium, deterministic rules, local S1 and hybrid routing on the same tasks. Include follow-ups such as an approved commit after a complex investigation. Record verified completion, total allowance changes, actual API cost where applicable, retries, latency and human correction time. Separate five-hour and weekly windows and exclude resets or unrelated activity.

The [stateful routing preprint](https://arxiv.org/abs/2610.19292) reports better results with conversation history on spreadsheet tasks. It also examines cache costs and the narrowing advantage of cheaper models over longer trajectories. Its results use earlier models and cannot establish savings for this configuration.

## Limitations

No paid inference calls or installations were performed for this research. Native account entitlements were not independently tested. Third-party routing behavior and savings require validation on representative tasks. Model selection, tool permissions and write access remain separate concerns.
