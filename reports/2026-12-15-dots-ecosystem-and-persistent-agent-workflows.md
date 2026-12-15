# Dots on December 15, 2026: Ecosystem, Persistent Coordination and GitHub-backed Memory

**Research date:** 2026-12-15 (Europe/Riga). **Scope:** Plus, EEA, personal agents, Work/Codex delegation, memory, governance and persistent coordination. **Evidence:** Official documentation rechecked on December 15. No account-specific integration, quota or performance experiments were conducted. This is a follow-up to the [December 3 Dots report](2026-12-03-chatgpt-dots-plus-capabilities-and-agent-orchestration.md).

**Visual tools:** [Interactive comparison dashboard](2026-12-15-dots-ecosystem-and-persistent-agent-workflows.html) (download and open locally in a browser; no dependencies or network calls). GitHub renders the Mermaid diagrams and static tables below. The interactive page preserves the original qualitative scores, selection filters and suitability charts.

## 1. Assessment and release chronology

Dots is most useful as a persistent coordination layer for ongoing responsibilities, not a replacement for interactive reasoning, coding agents or durable repositories.

| Date | Development |
| --- | --- |
| 2026-09-29 | Initial announcement [1] |
| 2026-11-03 | GPT-6.1 Terra added to the family powering dots [1] |
| 2026-12-02 | Plus expansion and new features announced [2] |
| 2026-12-14 | Global availability confirmed, including EEA, UK and Switzerland [1] |
| 2026-12-15 | This assessment; eligible adult Plus users in Latvia are covered, subject to account availability [3] |

Documented capabilities include continuing work between conversations, proactive research and updates, cloud computer/browser, recurring tasks, connected apps, memory sharing, voice, optional local access and Work/Codex delegation. A Codex cloud environment must first be configured. The December update adds improved reliability, activity visibility and approved website authentication. A separate agent email address is rolling out to Plus; it is not guaranteed for every account. Meeting assistance remains a roadmap item [1–3]. US-only Wallet features should not be assumed available in the EEA.

## 2. Functional architecture

Conceptual model, not OpenAI's internal architecture. Edges represent potential interactions, not guaranteed integrations or unrestricted access.

```mermaid
flowchart TD
    U["Human: goals, decisions, oversight"] <--> D["Dot: persistent orchestration"]
    D <--> C["ChatGPT: interactive reasoning"]
    D --> W["Work: substantial deliverables"]
    D --> X["Codex: engineering"]
    D --> A["Automations: scheduled execution"]
    C --> T["Authorized plugins and tools"]
    W --> T
    X --> T
    A --> T
    D --> T
    T <--> G["Git repositories: authoritative versioned state"]
    T <--> F["Files and databases"]
    C <--> P["Projects: domain context"]
    D <--> M["Memory: personal and operational context"]
```

| Tool | Responsibility | Analogy |
| --- | --- | --- |
| ChatGPT | Interactive reasoning | Consultant |
| Projects | Organize domain context | Department |
| Deep Research | Extensive investigation | Research analyst |
| Work | Substantial deliverables | Contractor |
| Codex | Software engineering | Engineer |
| Automations | Scheduled or supported event-driven tasks | Scheduler |
| Dots | Continuing responsibility and coordination | Chief of staff |
| Plugins | Access external systems | Interfaces |
| GitHub | Versioned knowledge and code | Archive |
| Memory | Implicit personalization | Notebook |

Projects are context containers, not independent execution engines; GitHub is infrastructure, not an LLM. Retain predictable recurring automations and use Dots for adaptive follow-up. Use Codex for implementation, tests and review. Do not assume complete access to all Projects, private repositories or past chats.

## 3. Comparative visual tools

These scores reproduce the December 15 discussion's illustrative suitability estimates: 1 = low, 5 = high. They are ordinal judgments about typical workflows (including tools available within Projects), not product benchmarks, access guarantees or measurements. Do not aggregate them as quantitative performance evidence.

| Capability | Dots | ChatGPT Projects | Work | Codex | Automations | GitHub |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Interactive reasoning | 4 | 5 | 4 | 3 | 1 | 1 |
| Background autonomy | 5 | 1 | 4 | 4 | 5 | 2 |
| Software engineering | 3 | 3 | 4 | 5 | 2 | 4 |
| Project coordination | 5 | 3 | 3 | 3 | 2 | 3 |
| Recurring monitoring | 5 | 2 | 3 | 3 | 5 | 3 |
| Persistent context | 4 | 4 | 3 | 3 | 2 | 5 |
| Reproducibility | 2 | 3 | 4 | 5 | 3 | 5 |
| Cross-project awareness | 5 | 2 | 2 | 2 | 2 | 4 |

The companion HTML provides selectable series, horizontal bars and vertical grouped bars, plus a static accessible table. It also reproduces these two assessment charts:

### Candidate applications

| Application | Rating (1–5) |
| --- | ---: |
| Cross-project management | 5 |
| Academic research coordination | 5 |
| GitHub repository maintenance | 5 |
| Teaching preparation | 4 |
| Software development coordination | 4 |
| Technology monitoring | 4 |
| Personal administration | 3 |
| Direct software implementation | 2 |
| Email management (human-only sending policy) | 2 |

### Overall suitability

| Application | Rating (1–10) |
| --- | ---: |
| Personal chief of staff | 9 |
| Cross-project coordination | 9 |
| Persistent research assistant | 8 |
| GitHub-backed knowledge coordination | 8 |
| Replacement for automations | 5 |
| Replacement for Codex | 3 |
| Replacement for GitHub memory | 2 |

The latter ratings concern a research/development workflow with a strict human-only external communication policy. Other users may assign different scores.

## 4. GitHub-backed persistence

Use a private cross-project registry to reference existing authoritative repositories rather than duplicate their contents. Proposed synthetic layout:

```text
Personal_Agent_State/
├── README.md
├── AGENTS.md
├── STATE.md
├── priorities.md
├── constraints.md
├── projects/
│   ├── registry.yaml
│   ├── research.md
│   ├── teaching.md
│   └── development.md
├── planning/
│   ├── weekly.md
│   └── monthly.md
├── reports/
│   ├── daily/
│   └── weekly/
├── handoffs/
├── decisions/
└── archive/
```

```mermaid
flowchart TD
    R["Read canonical state and commit references"] --> E["Evaluate priorities, changes and blockers"]
    E --> D["Research or delegate bounded tasks"]
    D --> V["Validate evidence and results"]
    V --> H{"Human approval required?"}
    H -->|Yes| U["Human decision"]
    U -->|Approved| S["Record approved state update"]
    U -->|Rejected| E
    H -->|No, within explicit scope| S
    S --> R
```

Keep records human-readable, inspectable, diffable, portable across models and tied to evidence. The agent's opaque working memory must not be the only copy of project knowledge. A daily briefing could review deadlines, changed repositories, blocked milestones, unexecuted plans, decisions and appropriate delegation candidates. Use authorized read-only access first; confirm actual GitHub operations before automating writes.

## 5. Usage and economics

| Activity | Allowance on Plus as documented on December 15 |
| --- | --- |
| Direct dot activity | Separate daily allowance, temporarily increased; precise universal numeric quota not published in the reviewed docs |
| Delegated Work/ChatGPT tasks | Applicable ordinary ChatGPT/shared allowance |
| Delegated Codex tasks | Applicable ordinary Codex/shared allowance |

Direct dot work currently does not consume the shared ChatGPT/Codex allowance; delegated tasks do [3,5]. The temporary daily capacity can change, and hitting it limits new tasks in other threads. This is an opportunity to evaluate direct research and coordination, not a way to obtain unlimited coding credits.

## 6. Governance and reliability

| Dimension | Dot context | Markdown/Git |
| --- | --- | --- |
| Human inspection and granular editing | Limited; individual dot memories not currently exposed for direct editing/deletion [4] | Explicit |
| Versioning and branching | No equivalent documented | Native Git |
| Portability | Platform-dependent | High |
| Automatic context acquisition | Built in, subject to permissions | Requires retrieval workflow |
| Auditability | Activity history, separate tasks | Diffs, commits and review |

Plugin permissions are shared across ChatGPT, Work, Codex and Dots. Custom Rules may prohibit email sending, but behavioral instructions should not be confused with removal of technical permissions. A separate dot email address can also send messages under documented authorization conditions; do not enable it when human-only sending is essential. Proactive research itself can read permitted sources and save notes, but cannot directly send messages, change plugin content or operate a browser/computer; later authorized tasks have separate controls [3,4].

Disconnecting a plugin prevents future access but does not erase previously acquired dot context. Pausing does not erase memory or necessarily stop delegated tasks and independent schedules. Deleting a dot initiates removal of its context, not all externally stored artifacts [3,4].

Use least privilege, protect institutional and student data, treat retrieved content as untrusted, require review for destructive operations and external communications, and preserve deterministic pipelines (CI, cron, systemd, tests) for critical functions.

## 7. Proposed operating instructions

```text
Act as a personal research and project coordinator.

Treat designated repositories as authoritative project records.
Distinguish verified facts from assumptions and proposals.
Track priorities, deadlines, dependencies and unresolved decisions.
Avoid duplicate scheduled searches and excessive notifications.
Preserve reproducibility and cite source material.
Record durable findings in human-readable versioned formats when authorized.

Prefer direct analysis for lightweight assignments. Delegate to Work or
Codex only within explicitly authorized scope and usage budgets.
Define repository, environment, deliverables and acceptance checks.

Never send external messages or make purchases or financial commitments.
Require explicit approval for repository writes, protected branch changes,
production deployment, installations, destructive actions and disclosure.
Do not silently change project priorities or deadlines.
Keep confidential data out of unauthorized systems.
Do not rely on internal agent memory as the sole authoritative record.

Report approaching deadlines, meaningful state changes, blockers,
decisions, recommended next actions and evidence links.
```

These are policy instructions, not a security sandbox. See the [Gmail connector report](2026-12-03-chatgpt-gmail-connector-permissions-and-email-sending-security.md) for additional context.

## 8. Four-week pilot

| Week | Experiment | Acceptance criterion |
| --- | --- | --- |
| 1 | Daily project overview | Accurate, actionable priorities |
| 2 | GitHub state retrieval | Correct repository, paths and change detection |
| 3 | Persistent research coordination | Useful non-duplicate findings |
| 4 | Bounded Codex delegation | Correct scope, reproducible result and acceptable quota cost |

Track time saved minus supervision overhead, factual error rate, missed obligations, duplicate reports, unnecessary notifications and unexpected actions. Start on synthetic/public data; record experiments separately. No pilot has been executed.

## 9. Conclusion and open questions

The strongest role for Dots is ongoing orchestration and situational awareness. Keep Git as canonical state, Projects for domain context, ChatGPT for interactive reasoning, Work for deliverables, Codex for engineering and conventional automations for predictable jobs.

Unresolved: long-term pricing and daily limits, account-specific GitHub operations, cross-project recall coverage, reliability of approval enforcement and empirical coordination overhead. Scores and diagrams are recommendations, not official specifications. No personal account permissions were changed.

## References

Official sources rechecked 2026-12-15:
1. [Introducing dots](https://openai.com/index/introducing-dots/) — September 29, November 3 and December 14 updates.
2. [Bringing dots to more people in ChatGPT](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) — December 2.
3. [Getting started with your dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot).
4. [Dots privacy, security, and safety FAQs](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs).
5. [Understanding ChatGPT and Codex shared usage limits](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits).

[Return to reports](README.md).
