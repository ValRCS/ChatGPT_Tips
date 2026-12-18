# ChatGPT Dot and persistent AI agents: architecture, alternatives and operational control

**Snapshot:** 18 December 2026 (Europe/Riga).  
**Recorded:** 18 Dec 2026, 15:20:26 EET (2026-12-18T13:20:26.268Z UTC timestamp).  
**Scope:** ChatGPT Plus, persistent personal agents, competing products, email authorization, and classical agent architecture.  
**Evidence:** Consolidation of the 18 December discussion, official product documentation consulted during that discussion, selected self-reported experiences, research preprints and architectural analysis. This is not a new hands-on evaluation of the products or a reliability benchmark. Rollout, account and plan restrictions may change.

## Executive findings

1. Dot is best understood as a managed persistent agent rather than a new class of AI architecture. A stateful agent loop with scheduling, event handling, goals and tools can reproduce the advertised functional abstraction.
2. The noteworthy capability is proactive discovery of potentially useful work, not simply periodic execution. It requires a policy for interpreting observations, inferring candidate goals, scheduling follow-ups, deciding when to remain silent and allocating computation.
3. For users with established GitHub, scripting and automation workflows, the potential gain is cross-source semantic auditing and anomaly detection rather than duplicating scheduled jobs. The cost of supervising an opaque agent can outweigh its benefit.
4. Least-privilege email access must be enforced at the authorization/tool boundary. A natural-language prohibition is not equivalent to a read-only OAuth scope.
5. The emerging commercial product category has several competitors, alongside self-hosted runtimes offering more explicit scheduling, model routing and state inspection. Availability and direct custom MCP compatibility must be checked separately.
6. Dot's actual internal activation mechanisms and reliability are not sufficiently disclosed to equate its implementation with cron. Functional equivalence is not implementation equivalence.

## 1. Product evolution and intended role

| Date | Milestone reported in the product documentation |
| --- | --- |
| 2026-09-29 | Dot launch: persistent cloud agents, ongoing objectives, connected applications, delegation, initially higher-tier/organizational access. |
| 2026-10-28 | Text messaging channel expansion for eligible users. |
| 2026-11-03 | Additional model support for Dot workloads. |
| 2026-12-02 | Plus and regional expansion, Activity monitoring and authorization improvements. |
| 2026-12-15 | Email address capability began rolling out to Plus, allowing selected correspondence to be forwarded without connecting an entire mailbox. |
| 2026-12-18 | Current review: broader personal-assistant positioning; gaps remain in inspectable triggers, supervision and programmability. |

OpenAI's [original announcement](https://openai.com/index/introducing-dots/) described ongoing software development, team coordination, business administration and consumer assistance. Its [December expansion announcement](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) emphasized everyday proactive assistance. This is an interpretation of the changing emphasis, not proof of abandonment of the earlier enterprise ambitions.

Chat and Work have been unified in the user-facing ChatGPT experience; "Work" is better treated as an agentic execution capability than a separate mandatory mode. Codex remains useful when code execution, a checkout, tests and a reviewable diff are central. Dot adds persistent responsibility and coordination. See [release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) and the [December 17 workflow guide](../workflows/2026-12-17-use-chatgpt-dot-effectively.md).

## 2. Functional architecture: the classical agent loop

The Russell–Norvig taxonomy remains applicable: reflex actions, environmental models, goal-driven action selection, utility-sensitive choice, and learning/adaptation. Dot may exhibit these behaviors; an explicit utility function or learning implementation has not been established.

Let state be S = (M, G, B, J), with persistent memory M, active goals G, environmental beliefs B and pending jobs J. At activation, the decision policy selects an action given observations and authorization constraints. Execution results update state; a subsequent activation repeats the process.

```mermaid
flowchart TD
    T[Timer / cron] --> Q[Activation queue]
    E[External event] --> Q
    U[User request] --> Q
    Q --> O[Observe and retrieve relevant state]
    S[(Memory, goals, pending jobs)] --> O
    O --> P[Decision policy: rules and/or LLM]
    P --> D{Useful permitted action?}
    D -->|No| L[Log and remain idle]
    D -->|Yes| A[Enforce authorization and budget]
    A --> X[Execute, delegate, notify or schedule]
    X --> S
    L --> S
```

A minimal conceptual implementation:

```python
def agent_tick(event=None):
    state = load_state()
    observations = observe_environment(state, event)
    decision = policy.decide(state.goals, state, observations)
    if decision.action != "idle":
        enforce_permissions_and_budget(decision)
        result = execute(decision)
        state.update(result)
    save_state(state)
```

A timer or cron entry (e.g. `*/15 * * * *`) can invoke the function. Event queues, webhooks and adaptive scheduling are alternatives or complements. This pseudocode omits crash recovery, concurrency, retries, deduplication, authentication and audit durability; it is not production-ready or a reconstruction of OpenAI's implementation.

### Extensions beyond a naive fixed loop

- Adaptive observation intervals and dynamically registered follow-ups.
- Prospective memory: remember intentions until the relevant future context appears.
- Goal decomposition, asynchronous delegation and coordination.
- Context consolidation and retrieval.
- Proactive inference of candidate goals from previously unrequested observations.
- Metareasoning: decide whether more computation, information or user attention is worthwhile.

A traditional flight-delay check starts from an explicit monitoring request. A proactive agent could infer a reason to monitor a flight from an authorized email. This does not require a fundamentally different computational primitive; it requires a more flexible decision policy and appropriate authorization.

## 3. Computational rationality and resource efficiency

A useful conceptual policy is to initiate additional computation only when expected improvement in utility exceeds compute cost, interruption cost, and risk. This follows the general tradition of computational rationality and metareasoning (Russell and Wefald, *Do the Right Thing*, 1991). It is not a claim about Dot's internal objective.

For well-defined tasks, use deterministic outer control and invoke models only for semantic judgment.

```mermaid
flowchart LR
    E[Events or timer] --> R[Deterministic state comparison]
    R --> C{Meaningful change?}
    C -->|No| L[Log without invoking LLM]
    C -->|Yes| M[Cheap classification / routing model]
    M --> D{Complex reasoning needed?}
    D -->|No| T[Script or small model]
    D -->|Yes| F[Stronger model]
    T --> A[Audit / human review]
    F --> A
```

Illustration: 30 repositories checked hourly for a 30-day month yield 21,600 checks. If only 5% require semantic analysis, conditional LLM invocation yields 1,080 calls rather than 21,600 (95% fewer calls under this assumption). This is an illustrative workload model, not measured Dot cost or real repository activity.

For ChatGPT Plus, distinguish Instant text conversations, Dot's own work limit, and shared ChatGPT/Codex usage incurred by delegated work. Exact consumption is not inferable from a task description. Consult [Dot getting started](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot), [shared usage limits](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits), and the [December 17 usage report](2026-12-17-chatgpt-plus-shared-usage-and-subagent-control.md). Prefer narrow, read-only work without unneeded delegation; verify actual accounting in the account UI.

## 4. Reported practical use cases

The following are anecdotal reports discussed on 18 December, not audited outcomes or evidence of population-wide adoption.

| Reported use | Evidence / limitation |
| --- | --- |
| Coordinating development, Codex handoffs and software releases | Developer reports; human tests and approvals still necessary. |
| Linux/Hermes agent coordination | Community reports; exact permissions and transport not independently established. |
| IT ticket resolution | User-reported supervised execution with pre-existing infrastructure. |
| Small-business administration over structured Notion records | User report; durable external state provides context. |
| Detecting neglected emails, payments and deliveries | Business owner feedback also criticizes task-management visibility. |
| Proactive email, calendar and consumer administration | Independent hands-on reviews report useful discoveries alongside limitations. |

Relevant reading:
- [Developer community: Dots need a task-centric interface](https://community.openai.com/t/dots-need-a-task-centric-interface-not-an-endless-conversation/1424481)
- [Two months of user feedback](https://community.openai.com/t/my-feedback-after-using-dot-for-2-months-lots-of-ups-downs-lots-of-recommendations/1422437)
- [Reddit: how users are using Dots](https://www.reddit.com/r/ChatGPT/comments/1yh2vzz/how_are_you_actually_using_chatgpt_dots_the_voice/)
- [Reddit: users questioning Dot's usefulness](https://www.reddit.com/r/OpenAI/comments/1yfufn4/is_anyone_finding_dots_useful_i_just_dont_get_it/)
- [Zapier hands-on review](https://zapier.com/blog/chatgpt-dots/)
- [WIRED hands-on review](https://www.wired.com/story/openai-wants-its-new-agent-to-run-your-life-mine-said-it-loved-me/)

These links were identified during the prior discussion; anecdotal claims and product rollouts should be rechecked before treating them as current facts. No aggregate productivity estimate is supported.

## 5. Email: read-only means an authorization boundary

Google Gmail API supports OAuth 2.0 scope `https://www.googleapis.com/auth/gmail.readonly`. Ordinary API keys cannot grant access to private mail. A token with exclusively this Gmail scope cannot send or modify messages through Gmail API. It can read sensitive contents, so read-only is not equivalent to confidentiality protection.

OpenAI's [computers and apps documentation](https://learn.chatgpt.com/docs/dots/computers-and-apps) explicitly describes separating email reading from sending at the application-permission layer. This should not be assumed to mean the native connector receives a strictly read-only Google OAuth token. Inspect the connected application and actual scopes/authorization controls before using a primary mailbox.

| Control | Assurance |
| --- | --- |
| Standing instruction never to send | Behavioral preference, not security boundary |
| Custom Rules / hand off to user | Product action-level enforcement, subject to supported actions and coverage |
| Exclusive read-only OAuth scope | Google API authorization enforcement for requests using that token |
| Separate mailbox / custom read-only tools | Isolation and defense in depth; no access via alternative credentials |

Recommended policy: allow search, reading and summarization; deny send, reply, forward, drafts in mailbox, labels, mark-as-read, archive, deletion, and external sharing. Suggested replies belong only in private chat. Treat email and attachment instructions as untrusted input. Avoid connecting authenticated browser sessions that could circumvent the intended connector boundary. An independent Dot email address is also an outbound channel and needs its own restriction; selective forwarding is not equivalent to blocking outbound mail.

Gmail read-only integration can be implemented with a small REST or MCP service holding OAuth credentials securely and exposing only retrieval tools. The assistant does not need the refresh token. Direct custom remote MCP invocation by an unattended Plus Dot was not established in this review. A custom MCP server that works in a different ChatGPT surface or delegated Codex task does not prove direct Dot compatibility. Do not equate documented Custom Rules with a technical no-send guarantee across every execution route.

Sources: [Gmail API OAuth scopes](https://developers.google.com/workspace/gmail/api/auth/scopes), [Dot controls](https://learn.chatgpt.com/docs/dots/controls), [Dot privacy FAQ](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs), [ChatGPT plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt), [earlier Gmail connector report](2026-12-03-chatgpt-gmail-connector-permissions-and-email-sending-security.md).

## 6. Competitive landscape

Names and rollout details below summarize the 18 December product survey; they are time-sensitive and not independently tested here. A comparable product need not implement the same persistence mechanism.

| Product / provider | Approach | Main qualification |
| --- | --- | --- |
| ChatGPT Dot | Managed proactive personal agent | Available on eligible Plus accounts; opaque trigger/control details |
| Claude Duet | Persistent professional assistant | EEA exclusion reported in current rollout; background work shares Claude usage limits |
| Gemini Agent | Personal assistant integrated with Google services | December relaunch; limited initial regions, Latvia availability not established |
| Meta Muse | Consumer personal assistant | Regional availability unverified |
| Grok Bot / xAI | Persistent agents and technical automation | Regional/plan access unverified |
| Mistral Vibe Work | Scheduled agentic workflows | Time-based scheduling reported; feature/plan conditions apply |
| Microsoft Copilot Autopilot | Enterprise coordination and governance | Organization and rollout dependent |
| DeepSeek | Model provider | No verified first-party Dot equivalent found |
| Claude Managed Agents | API-based managed programmable agents | Separately billed, not equivalent to consumer subscription |
| Hermes Agent / Nous Research | Self-hosted agent runtime | Explicit cron, dashboard and model selection; secure configuration required |
| OpenClaw | Self-hosted agent runtime | Configurable proactive checks and automation; secure configuration required |

Useful starting points: [Claude Managed Agents](https://claude.com/resources/articles/whats-new-in-claude-managed-agents), [Hermes Agent](https://github.com/NousResearch/hermes-agent), [Hermes cron docs](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/features/cron.md), [Hermes dashboard docs](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/features/web-dashboard.md), [OpenClaw](https://github.com/openclaw/openclaw), [OpenClaw automation docs](https://github.com/openclaw/docs/blob/main/docs/automation/index.md).

Hermes and OpenClaw merit further investigation for explicit schedules, triggers, job lifecycle, model choice, tool configuration and logs. Hermes documents script-only jobs and dashboard token/cost reporting. OpenClaw documents configurable proactive checks. The projects' documentation and security posture should be checked against a pinned version before installation. Self-hosting shifts responsibility for credentials, permissions, updates, budgets and safe isolation to the operator.

## 7. Research context

Persistent agents combine established intelligent-agent concepts with comparatively recent general-purpose LLM decision policies and natural-language goal specification. The scientific challenge is not that agents have a loop; it is selecting useful interventions, retaining intentions, controlling inference cost, and remaining reliable and safe over long horizons.

Recent preprints identified during the discussion:
- [Anticipate and Learn: Unleashing Idle-Time Compute in Proactive Agents](https://arxiv.org/abs/2605.25971): proactive information acquisition and idle-time compute.
- [VibeLifeBench: Can Your Life Agent Be Proactive and Persistent in a Living World?](https://arxiv.org/abs/2608.10875): simulated evolving environments and long-horizon assistance.
- [ProMemAgent: Long-Horizon Proactive Assistance with Context-Aware Prospective Memory](https://arxiv.org/abs/2610.27400): future intention retrieval and contextual triggering.
- [Proactive Agentic Orchestration](https://arxiv.org/abs/2610.13485): adaptive subagent coordination.

These are leads from the earlier literature search, not an independently replicated literature review. Benchmark results should not be equated with performance of commercial products.

## 8. Operational recommendations and minimal pilot

Maintain a registry containing responsibility ID, source, trigger, permission scope, execution environment, budget, last successful execution, next execution, status, notification policy, and expiry. Distinguish an inferred responsibility, a saved schedule, and a running job. Inspect Activity, Scheduled, and original delegated task threads separately. Stopping current work is not equivalent to disabling future schedules or stopping external delegated tasks. Verify source-level writes and revoke permissions if necessary.

Use an explicit seven-day, read-only test rather than giving broad authority:
- Inspect one public repository every 24 hours; store the last inspected commit SHA and timestamp.
- Report material changes with commit/file links, deduplicate findings, and distinguish real changes from access errors.
- No repository modifications, issue creation, external messages, or delegated paid work.
- Confirm the actual scheduled job, next run and expiry. If automatic expiry or durable state cannot be verified, label it as such.
- Evaluate successful checks, missed changes, false alarms, supervision effort, model usage and whether stopping works.

Suggested prompt:

> For seven days, inspect the specified public repository every 24 hours. Record the last successfully inspected commit SHA and time. Report material changes or failures privately, with links. Do not modify the repository, send emails, or delegate. Confirm the saved schedule, next run and stop date. If any capability cannot be configured or verified, say so explicitly.

This is a proposed test only, not a running schedule. A GitHub Actions or cron implementation provides a useful deterministic baseline. For well-defined tasks, begin with a conventional scheduler and add semantic reasoning only where necessary. Expand the assistant's scope only if measured benefits outweigh supervisory overhead.

## 9. Changes recommended to the existing guide

Keep the historical December 17 guide intact; use this follow-up to guide its next revision. Update the unified Chat/Work terminology, add the responsibility inventory, distinguish documented from account-tested capabilities, clarify direct versus delegated execution and resource accounting, add an explicit no-send email permission model, and describe complete shutdown/verification. Add reproducible acceptance tests rather than assuming a natural-language request was successfully scheduled.

Related: [How to use your ChatGPT Dot effectively](../workflows/2026-12-17-use-chatgpt-dot-effectively.md), [Dots controls and governance](2026-12-15-dots-controls-activity-monitoring-and-governance.md), [supervision policy and activity ledger](../configuration/2026-12-15-dots-supervision-policy-and-activity-ledger.md).

**Conclusion:** Persistent AI agents are an integration and product-engineering advance, not a demonstrated new agent-theoretic paradigm. The key differentiators are the quality of the general-purpose decision policy and the integration of persistent state, tools and infrastructure. Explicit triggers, auditable state, cost accounting and enforced permissions are compatible with autonomy and should be treated as engineering requirements.

**Limitations:** No Dot task, email account, custom MCP server, or alternative agent runtime was configured or tested as part of this discussion. Product capabilities and links reflect the preceding research and may change. The diagrams, pseudocode, workload arithmetic, and recommendations are analytical models rather than disclosed vendor architecture.
