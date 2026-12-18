# OpenRouter model verification — 2026-12-18

Public documentation and live public endpoint metadata were inspected without invoking models.

- Sol model identifier: `openai/gpt-6.2-sol` ([model/API](https://openrouter.ai/openai/gpt-6.2-sol?view=api), [endpoint metadata](https://openrouter.ai/api/v1/models/openai/gpt-6.2-sol/endpoints)).
- Astra: `openai/gpt-6.3-astra` ([model/API](https://openrouter.ai/openai/gpt-6.3-astra), [endpoint metadata](https://openrouter.ai/api/v1/models/openai/gpt-6.3-astra/endpoints)).
- Both advertise reasoning controls; [reasoning reference](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens) defines medium/high/xhigh in reasoning.effort. Sol native OpenAI endpoint lists reasoning, reasoning_effort, max_tokens, and model metadata lists image input. Endpoint metadata does not enumerate every accepted effort value; actual acceptance and reasoning budgets have not been tested with paid inference.
- Use endpoint tag openai (standard native OpenAI route), not openai/fast or openai/ultrafast; [provider routing](https://openrouter.ai/docs/guides/routing/provider-selection). Require parameters and no fallback. Discovery checks exact tag, reasoning and max_tokens, and image modality where required.
- [Prompt caching](https://openrouter.ai/docs/guides/best-practices/prompt-caching): explicit root mode without breakpoints disables OpenAI-managed cache writes on GPT-5.6 and later. This root option is documented separately, not enumerated in Sol endpoint supported_parameters. It is not dropped if endpoint rejects it; the run fails. Verify reported reads/writes. Native route only for cold requests.
- [Usage accounting](https://openrouter.ai/docs/use-cases/usage-accounting) and the response usage object expose tokens and cost; the raw response is authoritative for a run. Missing fields are null. Dashboard can help reconcile uncertain charges.
- Indicative listed standard prices: Sol $2/$10 per million input/output tokens; Astra $8/$40. See [comparison](https://openrouter.ai/compare/openai/gpt-6.2-sol/openai/gpt-6.3-astra). Actual provider tier/cache prices can differ; catalog snapshots and actual billed cost supersede these figures.
- ChatGPT Instant is not mapped to an API model/effort. A candidate low/none configuration is not evidence of equivalence. UI and API labels alone cannot establish equal hidden context, model snapshots, reasoning budget or image preprocessing.
- Recheck model ID/endpoint/pricing through bench.py discover before inference. No test completions were sent to validate request acceptance.
