# ChatGPT Instant: Reliability and Source Grounding

**Date:** 2026-12-23 (Europe/Riga)  
**Scope:** User-reported Sol Instant behavior in ChatGPT and practical mitigation.  
**Evidence:** Qualitative user reports and published general hallucination research. No controlled Sol Instant evaluation was run.

## Observed concerns

The user reports frequent conflation, unsupported assumptions and inaccurate answers, including failure to consult prior project research. One example was an external 6 TB drive priced around €880 despite earlier research near €250. This is a reported example, not a fresh market quote. Check the original product and dated offers before using it as a benchmark item.

## Possible explanations

| Hypothesis | What to check |
| --- | --- |
| Limited inference effort | Compare equivalent tasks at different effort settings. |
| Missing or ignored context | Compare a prompt with and without the relevant project excerpt. |
| Inadequate retrieval | Inspect visible tool calls and whether retrieved pages support the answer. |
| Entity conflation | Check model number, capacity, currency, region and date against source. |
| Overconfident guessing | Count unsupported claims and appropriate abstentions. |

These mechanisms can coexist. The knowledge cutoff alone cannot explain ignoring supplied evidence. Instant does not establish that no reasoning occurs. Internal routing, training cutoff, retrieval decisions and compute for the named model are not observable here. No model-specific causal claim or error rate is established.

## Published evidence

OpenAI's September 2025 research describes how accuracy-only evaluations can reward guessing. Its historical SimpleQA example reports 22% correct, 26% incorrect and 52% abstentions for GPT-5 Thinking Mini, versus 24%, 75% and 1% for o4-mini. These results concern different models and do not measure Sol Instant. [OpenAI research overview](https://openai.com/index/why-language-models-hallucinate/) and [paper](https://arxiv.org/abs/2509.04664).

## Practical recommendations

- Consult relevant project files or supplied evidence before answering project-specific questions.
- Retrieve current authoritative sources for prices, specifications, releases and other changing facts. Verify exact identity, units and location.
- Distinguish source-backed facts from estimates and inferences. Cite sources actually consulted and disclose gaps.
- Check contradictions and plausibility before responding. Preserve established facts unless newer evidence warrants a correction.
- Use the lowest sufficient reasoning effort. If retrieval is unavailable, state the limitation. Escalate for difficult analysis according to the existing approval policy.

The [portable instructions](../configuration/2026-12-23-evidence-first-instructions.md) complement the [resource-aware escalation policy](../configuration/2026-12-17-resource-aware-model-escalation-policy.md). Instructions cannot force retrieval, model routing or a particular inference budget.

## Proposed evaluation

Extend the existing usage benchmark with paired conditions

| Condition | Configuration |
| --- | --- |
| A | Instant, ordinary prompt |
| B | Instant, reliability instructions |
| C | Instant, explicit source retrieval where available |
| D | Medium, ordinary prompt |
| E | Medium, reliability instructions |
| F | Alternative low-cost model with equivalent evidence access |

Use the same dated fixtures and ground truth, randomize order and repeat runs. Include current prices, similar product identifiers, supplied project facts and unanswerable questions. Score factual errors, unsupported claims, entity conflation, context adherence, source support and appropriate abstention. Record latency, visible usage and human correction time. Distinguish source access from actual source support. API and ChatGPT settings may differ, and usage percentages are not API costs.

No paid calls or benchmark runs were performed for this report.

## Product recommendations

Offer retrieval controls independently of reasoning effort, surface source provenance, check entity identity and contradictions, and allow lightweight verification with resource-aware escalation. These are proposed capabilities. Their availability has not been established.
