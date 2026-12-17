# ChatGPT Plus: Instant-first and Approval-based Model Escalation

**Date:** 2026-12-17 (Europe/Riga)  
**Scope:** ChatGPT Plus, combined Chat/Work interface, global Custom Instructions and Projects.  
**Status:** Documentation review, user-reported observation and proposed workflow; not a controlled test.

## 1. Observation and documented behavior

A reported GitHub commit request initiated in Sol 6.2 Instant produced an offer to escalate to Medium. This suggests that an Instant-first workflow can defer model selection until an agentic action is requested. It is an observation of one interaction, not proof that every connector or task will trigger the same escalation.

OpenAI documents two higher-reasoning routes: automatic switching for a complex action, or a proposed action that the user accepts. Users can also explicitly select model and effort. With Higher Intelligence disabled, suggestions may still be offered for the user to approve. [1–2]

Differentiate tool requirements from intellectual complexity. A routine repository write may need Medium for agentic capability even when the underlying reasoning is simple. A difficult conceptual question may benefit from High or Astra without requiring a write action.

| Mechanism | Behavior |
| --- | --- |
| Automatic escalation | Product chooses higher reasoning when enabled. |
| Suggested escalation | Product offers an action; user decides whether to proceed. |
| Manual escalation | User selects available model/effort in picker. |
| Prompt-based recommendation | Model recommends a suitable combination; actual native transition may require manual selection. |

Recommended configuration: Settings → General → Higher Intelligence off (if available); default reasoning Instant; Standard speed. Instant text does not draw from the shared Plus allowance, but higher reasoning and qualifying metered tool use do. This is not a hard budget cap and does not disable all metered features. [1, 3]

## 2. Escalation and de-escalation

| Target | Availability and caveat |
| --- | --- |
| Sol 6.2 Medium | Documented higher reasoning for agentic tools; observed suggestion for a GitHub commit. |
| Sol 6.2 High | Default Plus picker option; can be recommended. |
| Sol 6.2 Extra High | Where exposed by the individual model/client picker. |
| Astra 6.3 Light/Medium | Documented default Plus picker options; can be recommended. |
| Astra High/Extra High/Max | Where supported by plan, client and model. |

No documentation guarantees that Instant can trigger a native escalation control for every combination in this table or that a user-defined routing rule will be enforced. Use the actual picker where native suggestions are unavailable.

A higher reasoning selection can persist for subsequent turns. OpenAI describes manually returning to Instant before sending the next message. One-turn escalation with guaranteed automatic return is a desirable product feature, not a confirmed capability. [2]

```mermaid
flowchart TD
    A[Start in Sol Instant] --> B{Sufficient for task?}
    B -->|Yes| C[Complete ordinary task]
    B -->|No| D[Recommend suitable model and effort]
    D --> E{User approves?}
    E -->|Yes| F[Use available escalation or picker]
    E -->|No| G[Continue within Instant capabilities]
    F --> H[Complete and verify task]
    H --> I[Return to Instant for ordinary discussion]
```

The flow is a recommended human-supervised policy, not an implemented automatic router.

## 3. Global Custom Instructions

OpenAI documents account-level Custom Instructions on web, desktop, Android and iOS, applying updates to future responses in existing as well as new conversations. As of the research date, the stated limit is 5,000 characters for Plus, Pro, Business, Enterprise and Education, and 1,500 for Free and Go. [4]

- Android/iOS: Settings → Customize ChatGPT → enable customization → Custom Instructions.
- Web/desktop: Settings → Personalization → Custom Instructions → ChatGPT → save.
- Append the policy to existing preferences rather than discarding them.
- Use the canonical [resource-aware model escalation policy v1.1](../configuration/2026-12-17-resource-aware-model-escalation-policy.md).

| Surface | Applicability |
| --- | --- |
| New and existing standalone ChatGPT chats | Global customization applies to subsequent responses. |
| Web, mobile and desktop ChatGPT | Account-level instructions supported. |
| Personal Plus projects | Project instructions take precedence; verify behavior in each relevant project. |
| Shared projects | Individual external customization is excluded as documented for shared projects. |
| Project-only memory | Context/memory and tool restrictions may affect behavior; do not assume global policy enforcement. |
| Codex CLI | Separate local configuration and AGENTS.md. |
| API | Separate application/system instructions. |

Project-specific instructions override global ones. Enterprise/Edu project behavior may differ from Plus; do not assume global instructions are available in every project. [5]

The practical rollout is global-first, then add a policy copy only in projects where testing shows the global customization is not effective. This avoids unnecessary manual maintenance across numerous projects. For local Codex, use its technical model/effort defaults and agent concurrency settings as well as prompt rules. [6]

## 4. Example routing decisions

| Task | Suggested starting level |
| --- | --- |
| Discuss a programming concept or research question | Instant |
| Ordinary web search and preliminary synthesis | Instant text |
| Plan course improvements | Instant initially |
| Commit findings to repository | Sol Medium if required for write capability |
| Implement teaching materials | Sol Medium |
| Complex algorithmic debugging | Sol High or Astra Medium |
| Research methodology evaluation | Astra Medium |
| Difficult research synthesis | Astra High/Extra High where available |

These are hypotheses for practical routing, not measured optimum choices. Preserve single-agent defaults and explicit delegation approval. Higher levels and model changes may cost substantial allowance. Similar Sol/Astra message estimates do not guarantee equivalent consumption for identical work.

## 5. Validation plan

1. Save the global policy while preserving existing instructions; leave Higher Intelligence off where available.
2. In a standalone chat, submit a simple conceptual question; verify that Instant stays selected.
3. In a standalone chat, ask for a benign repository write and record whether a Medium action is offered. Approve only if wanted.
4. Ask a difficult read-only question; observe whether the assistant recommends a higher level or attempts to answer in Instant. Use the picker manually if necessary.
5. After approved execution, inspect the active reasoning selector before the next routine follow-up; switch to Instant if needed.
6. Repeat in representative personal projects with and without project-specific instructions; do not assume global rules override project settings.
7. Record model/effort, whether a suggestion was offered, whether switching was manual, and usage delta if observable; distinguish lack of native escalation from failure of conceptual complexity classification.

No settings were changed or measured for this report. The GitHub escalation is user-reported rather than independently reproduced. The policy is advisory and does not guarantee permission enforcement or pre-execution budget estimates.

## Sources

Official documentation consulted 2026-12-17:

1. [Bringing Chat and Work together](https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt)
2. [Choosing a model in ChatGPT](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt)
3. [Understanding shared usage limits](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits)
4. [ChatGPT Custom Instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions)
5. [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
6. [Codex developer settings](https://learn.chatgpt.com/docs/developer-settings)

Related repository reports: [reasoning levels](2026-12-17-gpt-6-reasoning-levels-and-controls.md), [shared usage and subagent control](2026-12-17-chatgpt-plus-shared-usage-and-subagent-control.md), [Astra vs Sol included usage](2026-12-17-plus-message-estimates-astra-6-3-vs-sol-6-2.md).
