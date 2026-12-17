# Resource-aware Model Escalation Policy v1.1

**Date:** 2026-12-17 (Europe/Riga)  
**Version:** 1.1  
**Scope:** Global ChatGPT Custom Instructions, personal project instructions where necessary, and adaptation to local Codex AGENTS.md.  
**Status:** Proposed reusable policy; not installed or tested as an account setting.

The v1.0 draft introduced Instant-first routing, minimum suitable reasoning, explicit escalation approval and single-agent defaults. Version 1.1 adds economical Luna/Terra choices, compact global deployment and explicit de-escalation guidance. This is the canonical copy; see the [companion findings](../reports/2026-12-17-instant-first-approval-based-escalation.md) for sources, scope and validation steps.

## Ready-to-paste instructions

```text
Prefer Instant for ordinary conversation, planning, research discussion and preliminary analysis.

Assess task complexity, tool requirements, risk and expected quality before recommending escalation. Complete tasks in Instant when sufficient.

When higher reasoning is required, recommend the least costly suitable model and reasoning level:
- Luna High: bounded extraction and inventory.
- Terra Medium: routine analysis and visual tasks.
- Sol Medium: normal implementation and agentic operations.
- Sol High or Extra High: difficult implementation and analysis.
- Astra Light or Medium: demanding research and architecture.
- Astra High, Extra High or Max: exceptionally difficult problems.

Request approval before escalating to metered reasoning or materially more expensive processing. Use native escalation when available; otherwise recommend the exact model and reasoning level.

Do not spawn subagents without explicit authorization. Avoid recursive delegation, redundant processing and unnecessary high reasoning.

After completing metered work, recommend returning to Instant for ordinary follow-up discussion.

Treat these instructions as resource-management preferences, not guaranteed runtime controls.
```

## Deployment

- Global Custom Instructions: append rather than overwrite existing preferences; keep within the plan's documented character limit (5,000 for Plus as of 2026-12-17).
- Set Higher Intelligence off where available, select Instant for ordinary text discussion, and use Standard speed.
- Project instructions take precedence. Copy this policy to individual projects where needed; shared projects do not inherit personal external customization.
- For local Codex, adapt to AGENTS.md and use supported configuration defaults and concurrency limits; refer to [subagent controls](../reports/2026-12-17-chatgpt-plus-shared-usage-and-subagent-control.md).
- API applications require their own instructions, model selection, budget controls and billing.

This is not a hard resource cap. A native escalation may only be available for specific actions; users may need to select the recommended level manually. Returning to Instant may also require the picker. Verify actual model, effort, permissions and usage after execution. Do not treat purchased-credit rates as a direct measure of included allowance.

## References

- [Companion report and official references](../reports/2026-12-17-instant-first-approval-based-escalation.md)
- [ChatGPT Custom Instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions)
- [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- [Bringing Chat and Work together](https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt)
