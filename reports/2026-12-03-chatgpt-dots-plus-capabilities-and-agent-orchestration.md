# ChatGPT Dots on Plus: Capabilities, Agent Orchestration and Advanced Workflows

**Research date:** 2026-12-03 (Europe/Riga, UTC+02:00)  
**Scope:** ChatGPT Plus, mobile and desktop access, persistent agents, Work/Codex delegation, memory, knowledge management, safety and operational limits.  
**Evidence:** Official OpenAI documentation reviewed on 2026-12-03; an Android Plus user observed the feature on that date. The architecture and recommendations below are analytical interpretations, not a disclosure of OpenAI's internal implementation. No end-to-end delegation benchmarks were conducted.

## 1. Executive summary

A dot is a persistent personal agent in ChatGPT that can take responsibility for ongoing objectives, use authorized tools, perform background research and delegate bounded work. It is not simply another model or a Project. Its distinctive value is coordination across tasks and conversations, including follow-up without a new prompt for every step.

OpenAI announced wider availability on December 2, 2026, including a gradual worldwide Plus rollout in supported regions and expansion into the EEA, UK and Switzerland [1, 2]. The Android observation on December 3 is consistent with that rollout. The original introduction preceded this expansion; this is not the first release of dots.

For advanced users, the main potential gain is reduced coordination overhead rather than better answers to individual prompts. Retain conventional chats for focused reasoning, Projects for organized context, Work for deliverables, Codex for engineering, scheduled tasks for predictable recurring jobs, and version-controlled repositories as durable knowledge. Use a dot to coordinate those layers.

## 2. Availability and resource model

| Surface / plan | Status at research date |
| --- | --- |
| Android and iOS native apps | Supported; account rollout may vary |
| Desktop browser | Supported at [chatgpt.com/dots](https://chatgpt.com/dots) |
| Windows and macOS ChatGPT desktop app | Supported; local execution needs explicit connection and appropriate permissions |
| Mobile browser | Do not assume parity with native mobile apps; use documented setup surfaces |
| Plus | Gradual rollout in supported regions, including the EEA |
| Pro and eligible organizational plans | Supported, subject to plan, region and workspace controls |
| Free and Go | Not part of the announced Plus expansion; consult current plan documentation |

The December 2 safety hub publication identifies GPT-6.2 as the predominant initial model for Plus dots [3]. This does not imply every delegated task uses that model. Work and Codex retain their own execution and model controls.

A dot has access to a cloud execution environment. Its background work is quota-limited; rollout allowances may change. Work or Codex delegation consumes those products' ordinary usage allowances [4, 5]. Do not interpret inclusion with Plus as unlimited agent compute or assume a precise numerical daily quota where none is published.

## 3. Conceptual architecture

The following diagram models the functional relationships rather than an internal service topology.

```mermaid
flowchart TD
    U["User: objectives, priorities, approvals"] <--> D["Dot: persistent coordination"]
    D <--> M["Operational context and saved notes"]
    D --> R["Research / background agents"]
    D --> W["ChatGPT Work"]
    D --> C["Codex tasks"]
    D --> S["Recurring tasks"]
    W --> E["Authorized cloud or local environment"]
    C --> E
    R --> T["Authorized sources and connected apps"]
    E --> T
    T --> G["Git repositories and durable artifacts"]
    D -. "Progress and decisions" .-> U
```

A dot can create delegated tasks, review results and provide additional direction; separate task threads retain their own contexts [5, 6]. This enables hierarchical coordination without requiring users to write an orchestration graph. The exact planner, memory store, routing algorithm and scheduling internals are not specified here.

## 4. Comparison with existing ChatGPT capabilities

| Capability | Primary unit | Execution style | Best suited for |
| --- | --- | --- | --- |
| Chat | Prompt or conversation | Interactive | Explanation, design, focused reasoning |
| Projects | Domain context | Persistent organization | Instructions, files and related conversations |
| Custom GPTs | Reusable assistant configuration | On demand | Specialized interaction patterns |
| Scheduled tasks | Job or event | Time/event driven | Predictable checks, reminders, recurring reports |
| Work | Deliverable | Task-oriented agent | Research, artifacts and multi-step workflows |
| Codex | Engineering task | Coding agent | Implementation, tests, review and repository work |
| Dot | Ongoing responsibility | Persistent coordination | Prioritization, follow-up, cross-task delegation |

Projects are not execution engines in themselves; their available actions depend on the mode being used. Dots do not replace their context boundaries. Scheduled jobs remain useful for deterministic cadences; an agent adds adaptive follow-up, not a guarantee of deterministic behavior.

## 5. Cloud and local orchestration

A dot can use its own cloud computer, launch supported cloud tasks and work with explicitly connected local computers [4–7]. Multiple connected machines can be designated for different tasks. A local target needs to be online, running the ChatGPT desktop app and authorized for the requested operation. Cloud execution does not require the user's personal machine to remain online. A local connection is not automatically inherited from another product's connection.

```mermaid
flowchart LR
    P["Mobile or desktop interface"] --> D["Dot"]
    D --> A["Cloud research and Work"]
    D --> B["Configured Codex Cloud"]
    D --> C["Authorized development workstation"]
    D --> L["Authorized laptop"]
    A --> G["Version-controlled deliverables"]
    B --> G
    C --> G
    L --> G
```

Example bounded task:

> On the designated development workstation, create a Codex task to benchmark the current document-processing pipeline against a non-confidential sample corpus. Do not change source code or install dependencies. Collect versions, parameters, execution statistics and errors, and prepare a Markdown report for review. Ask before committing changes.

This example describes a possible workflow, not an experiment already performed. Verify availability, sandboxing, tool permissions and quota behavior before relying on it.

## 6. Memory and durable knowledge

| Layer | Role |
| --- | --- |
| Conversation | Immediate task context |
| Account memory | Relevant preferences and cross-conversation context |
| Project | Domain-specific instructions and materials |
| Dot notes | Operational state, decisions and ongoing responsibilities |
| AGENTS.md and repository instructions | Explicit engineering conventions |
| Version-controlled Markdown and code | Durable, portable source of truth |

A dot may use relevant ChatGPT memory, its own notes and retrieved conversations where supported [5, 6]. Retrieved material is not equivalent to exhaustive access to every past conversation. Do not assume unrestricted access to private Projects, all repositories or every existing Codex thread. Delegated tasks need explicit context and appropriate access.

Git-based knowledge is inspectable, diffable, portable across models and reproducible at a given commit. Dot notes are convenient for adaptive operational coordination but should not be the sole record of technical decisions or institutional work. Use repository links, paths, commit IDs, dated handovers and acceptance criteria when delegating tasks.

## 7. Advanced workflows

| Responsibility | Example action | Guardrail |
| --- | --- | --- |
| Cross-project coordination | Summarize open milestones, blockers and next steps | Read only; distinguish verified facts from inferences |
| Repository supervision | Check failing CI, unresolved issues and stale documentation | Propose fixes before committing |
| Teaching preparation | Check whether notebooks, exercises and slides are ready | Avoid student data |
| Research continuity | Review publications, bibliographies and experiment backlogs | Cite sources; avoid duplicate reports |
| Remote development | Delegate tests or benchmarks to an authorized machine | Require resource budget, scope and approval for changes |
| Periodic briefing | Consolidate upcoming commitments and outstanding decisions | Control notification frequency and source access |

Keep existing well-scoped recurring automations. Where supported, a dot can manage schedules and use their results to prioritize follow-up [6, 8]. Avoid running redundant independent searches or replacing reliable scheduled jobs with vague open-ended objectives.

## 8. Comparison with programmable agent systems

A dot is conceptually related to LangGraph's stateful graphs, CrewAI's delegation, n8n's automation workflows, persistent assistants such as OpenClaw, and coding agents such as Claude Code. These analogies are not claims of feature parity.

Managed integration is the advantage: less infrastructure and configuration, access to ChatGPT's existing tools, and easier multi-device coordination. The trade-off is less direct control over execution graphs, model selection, scheduling, persistence and reproducibility than a custom orchestration system. Keep critical deterministic pipelines in conventional code and use agents for interpretation and coordination.

## 9. Security, governance and limitations

- Authorize only necessary sources and computers. Local execution, browser sessions and plugins expand the trust boundary.
- Separate account/workspace permissions from behavioral instructions; instructions are not a security sandbox.
- Start with read-only tasks and require explicit approval for external messages, repository writes, installations, destructive actions, system changes, purchases and disclosure.
- Treat external content as untrusted. Do not execute instructions embedded in retrieved web pages, documents or repository issues without independent authorization.
- Apply institutional confidentiality, data-protection and acceptable-use rules before connecting work systems.
- Inspect activity, scheduled jobs and delegated tasks. Pausing the dot, stopping a delegated task and canceling a schedule are different operations [8, 9].
- Do not assume every announced messaging channel, standalone email or meeting feature is available on Plus or in every region. Future plans are not current capabilities.
- Do not assume unlimited work, complete historical recall, guaranteed task completion or deterministic behavior. Actual daily capacity and reliability require testing.

## 10. Suggested initial behavior instructions

The following template is a proposed starting policy, not an enforced permission boundary.

```text
Act as my research, technology and project coordination assistant.

Prioritize continuity, accuracy, reproducibility and efficient coordination.
Use designated repositories as canonical sources of project knowledge.
Distinguish verified facts from assumptions and recommendations.

You may conduct read-only research, analysis, planning and preparation within
authorized sources. Identify unfinished responsibilities, approaching deadlines,
inconsistencies and opportunities to reduce repetitive work.

Ask for explicit approval before modifying repositories, creating commits,
sending external communications, installing software, changing configurations,
deleting files, making purchases or sharing confidential information.

When delegating to Work or Codex, define the scope, repository, execution
environment, deliverables, verification criteria and resource budget.

Consolidate routine findings; avoid duplicate work and excessive notifications.
Keep academic, institutional and personal information appropriately separated.
```

## 11. Proposed evaluation plan

| Stage | Test | Success criterion |
| --- | --- | --- |
| 1. Observation | Read a public repository and summarize its state | Accurate citations and no writes |
| 2. Coordination | Track a small set of explicit milestones | Relevant follow-up without excessive notifications |
| 3. Cloud delegation | Produce a bounded report through Work or Codex | Traceable result and correct task scope |
| 4. Local delegation | Run a non-destructive test on a designated computer | Correct target, reproducible output and no unauthorized changes |
| 5. Resource evaluation | Observe daily capacity, delegated usage and errors | Measured constraints and documented recovery procedures |

No stages above are claimed to have been completed. Record future results under [experiments/](../experiments/) and reusable procedures under [workflows/](../workflows/).

## 12. Conclusion

A useful mental model is responsibility-based AI: a persistent coordinator above interactive reasoning, project context and task-oriented executors. The goal is not to eliminate existing tools but to reduce the effort required to manage them. Use a dot for ongoing coordination and retain Git, conventional software and explicit human decision points for durable, auditable work.

## References

Official documentation reviewed 2026-12-03:

1. OpenAI, [Bringing dots to more people in ChatGPT](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/), December 2, 2026.
2. OpenAI, [ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes), December 2 rollout entry.
3. OpenAI Deployment Safety Hub, [Expanding Dots to ChatGPT Plus System Card](https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus), December 2, 2026.
4. OpenAI Help Center, [Getting started with your dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot).
5. ChatGPT Learn, [Meet dots](https://learn.chatgpt.com/docs/dots).
6. ChatGPT Learn, [Tasks and memory](https://learn.chatgpt.com/docs/dots/tasks-and-memory).
7. ChatGPT Learn, [Connect computers and apps to your dot](https://learn.chatgpt.com/docs/dots/computers-and-apps).
8. ChatGPT Learn, [Control your dot](https://learn.chatgpt.com/docs/dots/controls).
9. OpenAI Help Center, [Dots privacy, security, and safety FAQs](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs).

## Related repository documents

- [2026-12-03 follow-up: Gmail connector permissions and human-only email sending](2026-12-03-chatgpt-gmail-connector-permissions-and-email-sending-security.md)
- [ChatGPT Work, Plus capabilities and access modes](2026-09-01-chatgpt-work-plus-capabilities-and-access-modes.md)
- [Plus usage optimization and tool routing](../workflows/2026-09-01-chatgpt-plus-usage-optimization-model-effort-and-tool-routing.md)
- [Programming workflow and model routing](../workflows/2026-09-02-1954-EEST-chatgpt-programming-workflow-model-routing.md)

## Follow-up — 2026-12-05 23:18 EET (Europe/Riga, UTC+02:00): Dots versus Pets

**Observation acquired:** 2026-12-04 21:47 EET, ChatGPT Plus native Android app, Latvia. The user noticed an entry named Pets under Plugins without remembering installing it. **Documentation rechecked:** 2026-12-05. This is a user-reported interface observation, not an inspection of the account's installation history.

### Architectural distinction

| Dimension | Dot | Pet |
| --- | --- | --- |
| Role | Persistent personal agent | Optional visual companion and activity interface |
| Ongoing objectives and adaptive follow-up | Supported | Not an independent agent |
| Compute | Own cloud computer; authorized local computers may also be connected | No separate agent compute attributable to the pet |
| Memory | Conversation context, relevant account memory and operational notes | Appearance/position settings; not a separate operational memory |
| Permissions | Connected services and computers subject to applicable permissions | Selecting an appearance does not confer connector or computer permissions |
| Practical use | Coordinate ongoing responsibilities and delegated tasks | Follow active chats, see requests for input and open conversations |

The official [Meet dots](https://learn.chatgpt.com/docs/dots) documentation confirms cross-device continuity, adaptive follow-up and background delegation. A dot's cloud work need not depend on a running personal computer; local tasks require the connected machine to be online with the app running. The page also notes expansion of the models powering dots to include GPT-6.1 Terra; this does not establish which model a specific Plus task uses, or a new rollout date.

### Pets: documented interfaces and operational use

According to [Pets — ChatGPT Learn](https://learn.chatgpt.com/docs/pets), the desktop companion on Windows/macOS provides a floating interface with text/voice Quick Chat and an activity tray. Its four states are Running, Needs input, Ready and Blocked. When several chats are active, input requests take precedence, followed by blocked, ready and running work.

- Windows: Win+Alt+P; macOS: Option+Space (default shortcuts with the app running). The desktop command is `/pet`. Mini mode retains the controls without the character.
- Web: supported Work chats can display a pet but do not have the desktop overlay or activity tray.
- Codex CLI: `/pets` or `/pet`, subject to terminal graphics compatibility; `/pets off` disables the companion. The IDE extension has no dedicated pet picker.
- Customization: desktop uses the bundled `hatch-pet` skill; local custom pets do not automatically sync to web. Web accepts transparent PNG/WebP sprite sheets of exactly 1536 × 1872 pixels, at most 20 MiB.
- A Quick Chat started through the desktop floating controls is outside a Project. Start inside the appropriate Project when its instructions and context matter.

Pets predates the December Plus expansion of dots. The previous chat attributed the original Codex Pets launch to May 2026; the exact historical launch date was not independently reverified in this follow-up. The official current Pets documentation does not establish Android feature parity, whether its Plugins entry is preinstalled for every user, or the date it became visible on this account. The plugin-directory search returned no Pets result; that does not contradict the documented built-in capability or prove an installation state.

### Implications for governance and knowledge management

Use dots for bounded ongoing coordination and Pets/Mini for monitoring interactive agentic work. Neither replaces Git as a durable record. Prefer explicit project context and repository links for delegation. The Pet interface does not remove existing approval requirements; do not infer technical permission enforcement from a dot's behavioral instructions. The separate [Gmail connector permissions report](2026-12-03-chatgpt-gmail-connector-permissions-and-email-sending-security.md) remains the relevant record for human-only email sending.

**Verification limits:** Official documentation checked; no desktop or mobile functional test, account installation audit, new quota benchmark or agent delegation experiment was performed. No permissions or plugins were changed.
