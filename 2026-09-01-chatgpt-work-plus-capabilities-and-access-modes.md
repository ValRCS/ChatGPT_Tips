# ChatGPT Work, Plus Capabilities, and Access Modes

**Research date:** 2026-09-01  
**Scope:** ChatGPT Plus subscription, ChatGPT Work, Codex surfaces, API access, model availability, and usage-limit structure.

## Executive summary

As of September 1, 2026, a ChatGPT Plus subscription is best understood as access to several distinct OpenAI working environments rather than a single web chatbot. The important distinction is not only which GPT model is selected, but also which **execution harness** surrounds it.

The main environments are:

- **ChatGPT Chat** — conversational reasoning and tool-assisted analysis.
- **ChatGPT Work** — a general-purpose agent runtime for longer knowledge-work tasks, browser interaction, files, applications, artifacts, and delegation.
- **Codex** — a software-engineering-focused agent runtime for repositories, terminals, tests, Git, and IDE workflows.
- **OpenAI API** — programmable model access with separate pay-as-you-go billing.

The most important quota distinction for Plus users is:

> **Ordinary Chat usage and Work/Codex agentic usage do not draw from the same allowance.**

Work, Codex, ChatGPT for Excel, and Workspace Agents share an agentic allowance. Ordinary Chat uses a separate usage system.

---

## 1. Comparison of current access modes

| Surface | Best conceptual description | Typical Plus model access | Execution location | Direct local file/repository access | Browser / Internet | Primary quota domain |
|---|---|---|---|---|---|---|
| **ChatGPT Web — Chat** | Conversational reasoning assistant | GPT-5.6 Sol via Instant / Medium / High | OpenAI cloud | No direct local filesystem | Search and supported tools | **Chat quota** |
| **ChatGPT Web — Work** | General-purpose autonomous agent | GPT-5.6 Sol, Terra, Luna | OpenAI cloud | Cloud/project workspace | Full cloud browser and internet-capable environment | **Shared Work/Codex allowance** |
| **ChatGPT Desktop — Chat** | Desktop version of normal Chat | Same basic Chat model family | OpenAI cloud | Limited desktop integrations | Supported tools | Chat quota |
| **ChatGPT Desktop — Work Cloud** | Cloud Work agent in desktop UI | Sol, Terra, Luna | OpenAI cloud | Cloud/project files | Cloud browser | Shared Work/Codex allowance |
| **ChatGPT Desktop — Work Local** | General-purpose local agent | Sol, Terra, Luna | User computer | **Yes** | Browser and network subject to permissions | Shared Work/Codex allowance |
| **ChatGPT Desktop — Codex** | Full software-engineering agent | Sol, Terra, Luna and supported Codex models | Local development environment plus supported delegation | **Yes** | Network subject to permissions | Shared Work/Codex allowance |
| **Codex VS Code extension** | Coding agent embedded in the IDE | Sol, Terra, Luna | Local workspace | **Yes** | Terminal/network subject to permissions | Shared Work/Codex allowance |
| **Codex CLI** | Terminal-native coding agent | Sol, Terra, Luna | Local shell | **Yes** | Configurable | Shared Work/Codex allowance |
| **Codex web/cloud** | Remote Codex execution surface | Supported Codex models | OpenAI cloud | Remote repository/environment | Yes | Shared Work/Codex allowance |
| **OpenAI API / SDK** | Raw programmable model access | API model catalog including Sol/Terra/Luna where available | User application / infrastructure | Whatever the application provides | Whatever tools the developer provides | **Separate API billing** |

---

## 2. What ChatGPT Work is

OpenAI launched ChatGPT Work in July 2026 as an agentic environment aimed at tasks that extend beyond a single conversational answer. It is designed to gather information, work with files and applications, browse websites, perform multi-step operations, and produce finished artifacts such as documents, spreadsheets, presentations, reports, and Sites.

A useful technical interpretation is:

> **Work = GPT model + agent runtime + workspace + browser + applications + artifact tools + delegation.**

This is substantially different from ordinary Chat, even if both surfaces expose closely related GPT models.

### Work Cloud versus Work Local

Simon Willison's August 30, 2026 technical review is particularly useful because it distinguishes two materially different execution environments that OpenAI presents under the single Work product name:

1. **Work Cloud** — runs on OpenAI infrastructure and is available through web/mobile and desktop interfaces.
2. **Work Local** — available through the desktop application and capable of interacting directly with files and applications on the user's computer, subject to permissions.

This distinction is critical when choosing between Work and Codex.

---

## 3. Work Cloud capabilities

### Internet-capable execution

Work Cloud is more than ordinary Chat with additional UI controls. Its agent environment can carry out networked operations needed for multi-step work, including retrieving external resources and interacting with websites.

This is architecturally different from the more restricted execution sandbox normally associated with ordinary Chat data-analysis/code-execution tasks.

### Cloud Browser

OpenAI documents a dedicated **Cloud Browser** for Work. It can:

- navigate websites;
- click interface controls;
- fill forms;
- interact with authenticated services where the user authorizes access;
- pause for authentication or approval;
- continue a cloud task independently of the user's local browser session.

Willison's testing further demonstrated DOM-level interaction and browser automation behavior consistent with a genuine computer-using agent rather than simple web search.

### Persistent workspace

Work Cloud maintains a working filesystem for agent tasks. This makes it better suited than ordinary Chat for multi-step or multi-session tasks where intermediate files, cloned repositories, generated artifacts, and working data need to persist during the workflow.

### Delegation and sub-agents

Work can delegate subtasks to additional model instances. This architecture is useful for broad research, document analysis, artifact generation, and other tasks that can be decomposed into parallel or specialized activities.

---

## 4. Model availability

### Ordinary Chat

For Plus subscribers, ordinary Chat primarily exposes GPT-5.6 Sol through user-facing reasoning levels such as:

- **Instant**
- **Medium**
- **High**

Higher tiers such as Extra High or certain Pro-only configurations are not generally included in ordinary Plus Chat.

### Work and Codex

Work and Codex provide explicit access to multiple GPT-5.6 variants, notably:

- **GPT-5.6 Sol** — highest general capability and highest agentic cost.
- **GPT-5.6 Terra** — strong capability/cost compromise.
- **GPT-5.6 Luna** — fast and comparatively inexpensive; useful for mechanical, repetitive, or delegated agent work.

This model choice is important because Work/Codex allowance consumption is affected by the selected model and task complexity.

A sensible allocation strategy is therefore:

- reserve **Sol** for hard reasoning, architecture, difficult debugging, or high-value synthesis;
- use **Terra** for substantial but routine agent work;
- use **Luna** for mechanical transformations, searches, repetitive edits, and inexpensive sub-agent tasks.

---

## 5. Plus usage limits for Work and Codex

The Work/Codex allowance is not well represented by a simple fixed number of prompts.

As of September 1, 2026, Plus users are subject to two overlapping agentic limits:

1. a **five-hour usage window**;
2. an additional **weekly allowance**.

Both apply to the same shared Work/Codex quota domain.

Consumption depends on factors such as:

- model selected;
- input/context size;
- output size;
- reasoning effort;
- task duration;
- browser/tool use;
- command execution;
- sub-agent delegation;
- local versus cloud execution patterns.

Consequently, one complex Work task may consume substantially more allowance than many lightweight coding prompts.

### Published Codex-oriented Plus estimates

OpenAI's Codex pricing/usage page has published approximate local-message ranges per five-hour period. These are best treated as rough orientation rather than guaranteed Work limits:

| Model | Approximate Plus local messages / 5 h |
|---|---:|
| GPT-5.6 Sol | **15–90** |
| GPT-5.6 Terra | **20–110** |
| GPT-5.6 Luna | **50–280** |
| GPT-5.5 | **15–80** |

These ranges are coding-oriented examples. Work tasks can differ substantially in computational cost.

### Five-hour bucket and weekly allowance

A practical consequence of the current system is that a user may still have weekly capacity remaining but exhaust the shorter five-hour window during an intensive session.

OpenAI also supports paid agentic credits and, for eligible accounts, an instant usage reset mechanism. API-key usage remains a separate option for workloads that should be billed directly rather than deducted from subscription allowance.

---

## 6. Ordinary Chat allowance

Ordinary Chat should not be treated as a cheaper version of Work. It has a different quota system and remains the economically preferable environment for conversational tasks.

OpenAI currently describes everyday Plus text chat as effectively unlimited subject to safeguards, while specific advanced reasoning modes and tools may have their own limits.

Therefore, using Work for routine discussion, conceptual explanation, brainstorming, or ordinary research can unnecessarily consume the scarcer Work/Codex allowance.

A good rule is:

> **Use Chat when the desired result is primarily an answer. Use Work when the desired result requires the model to operate on the world, applications, files, websites, or artifacts.**

---

## 7. Desktop Work versus Codex Desktop

The desktop product line has converged. The modern ChatGPT desktop application now encompasses ordinary Chat and Work, while Codex remains a distinct software-engineering mode/harness.

### Desktop Work

Optimized for general knowledge work:

research → browse → manipulate files → analyze → create documents/spreadsheets/presentations/PDFs/Sites → interact with applications.

### Codex Desktop

Optimized for software engineering:

repository → inspect source → edit → shell → compile → test → inspect browser → review diff → Git → repeat.

For tasks whose primary object is a Git repository or software project, Codex remains the cleaner abstraction.

---

## 8. Codex VS Code extension versus Codex Desktop

Both consume the same overall Codex/Work entitlement, but their interfaces encourage different workflows.

| Aspect | Codex VS Code extension | Codex Desktop |
|---|---|---|
| Primary context | Current IDE/workspace | Whole project/repository |
| Interactive editing | **Excellent** | Excellent |
| Human coding alongside AI | **Best fit** | Good |
| Diff review | Native IDE workflow | Dedicated agent workflow |
| Terminal | IDE integrated | Agent-controlled terminal |
| Parallel agents | Available but less central | **Major strength** |
| Multiple repositories/tasks | Possible | Better orchestration |
| Long autonomous jobs | Good | **Better fit** |
| Supervising multiple agents | Adequate | **Best fit** |

The VS Code extension is therefore not obsolete. It remains the most natural environment when a developer is actively coding alongside the agent.

---

## 9. Codex CLI

Codex CLI remains useful for:

- terminal-centric development;
- SSH and remote Linux workflows;
- Unix pipelines and shell tooling;
- environments where an IDE provides little additional value;
- reproducible scripted workflows.

It consumes the same ChatGPT subscription agentic allowance when authenticated through ChatGPT.

Users can also authenticate suitable Codex/API workflows with an API key. In that case, usage is billed through the API rather than deducted from the Plus Work/Codex allowance.

---

## 10. OpenAI API

ChatGPT Plus does **not** include OpenAI API credits. API usage has a separate billing account and pay-as-you-go economics.

The API is appropriate when the goal is to build a controlled application or automated workflow rather than interact manually with ChatGPT.

It provides programmatic control over:

- model selection;
- system/developer instructions;
- context management;
- structured outputs;
- tool/function calling;
- web search and computer-use tools where supported;
- agent orchestration;
- caching;
- application integration.

Approximate GPT-5.6 API pricing at the time of research:

| Model | Input / 1M tokens | Cached input / 1M | Output / 1M |
|---|---:|---:|---:|
| **Sol** | $4.00 | $0.40 | $20.00 |
| **Terra** | $2.00 | $0.20 | $12.00 |
| **Luna** | $0.20 | $0.02 | $1.20 |

Pricing is time-sensitive and should be rechecked before cost-sensitive implementation decisions.

---

## 11. Practical division of labour for a Plus subscriber

| Type of work | Recommended surface |
|---|---|
| Questions, conceptual analysis, explanation | **Chat** |
| Ordinary web research | **Chat** |
| Long research synthesis across many sources | **Work Cloud** |
| Generate DOCX/PPTX/XLSX/PDF from multiple inputs | **Work** |
| Work across connected productivity applications | **Work** |
| Browser automation | **Work Cloud / Desktop Work** |
| Recurring research or monitoring | **Work scheduled/agentic tasks** |
| Edit one codebase interactively | **Codex VS Code extension** |
| Large repository-wide refactor | **Codex Desktop** |
| Run tests, commands, iterative agent loops | **Codex** |
| Remote Linux / SSH-heavy development | **Codex CLI** |
| Coordinate several coding agents | **Codex Desktop** |
| Build a custom AI workflow/application | **OpenAI API** |
| High-volume routine agent subtasks | **Terra or Luna** |
| Difficult architecture/research problem | **Sol** |

### Recommended Plus strategy

For a Plus subscriber, the most efficient approach is:

1. **Use ordinary Chat liberally** for discussion, analysis, explanation, planning, and lightweight research.
2. **Reserve Work/Codex allowance** for tasks that benefit from actual autonomous execution.
3. **Use Luna/Terra deliberately** for routine agent operations rather than defaulting every task to Sol.
4. **Use Codex instead of Work when the repository is the primary object of work.**
5. **Use Work when the task crosses files, websites, applications, research, and artifact creation.**
6. **Use API billing** when a sustained automated workload no longer fits comfortably inside subscription quotas.

---

## 12. Architectural mental model

OpenAI's current product stack becomes easier to understand if separated into layers:

```text
GPT-5.6 models
    ↓
agent / tool infrastructure
    ↓
Chat   Work   Codex
    ↓
Web   Mobile   Desktop   IDE   CLI   API
```

The three major harnesses can be summarized as:

```text
Chat  = model + conversational tools

Work  = model + general agent runtime
        + filesystem/workspace
        + browser
        + applications
        + artifact tools
        + delegation

Codex = model + software-engineering agent runtime
        + repository
        + shell
        + tests/build tools
        + Git
        + browser/development tools
```

This explains why identical or closely related GPT models can behave very differently depending on the product surface in which they are invoked.

---

## 13. Independent assessments

### Simon Willison — August 30, 2026

Simon Willison's review, *Understanding ChatGPT Work*, is particularly valuable because it examines Work's actual execution model rather than merely summarizing product marketing. His characterization of Work as both **extraordinarily powerful and extraordinarily confusing** is consistent with the current architecture.

His investigation highlights:

- the material difference between Work Cloud and Work Local;
- internet-capable agent execution;
- browser automation;
- persistent workspace behavior;
- sub-agent delegation;
- the security implications of allowing an agent to combine private data, authenticated applications, and untrusted web content.

The latter point is important: Work's broader capability creates a larger prompt-injection and data-exfiltration attack surface than ordinary Chat.

### TechCrunch — August 24, 2026

TechCrunch's hands-on coverage similarly described Work as unusually capable while identifying rough edges around permissions, setup, and agent reliability. Their testing also suggested that higher reasoning settings can materially improve difficult agent tasks.

---

## 14. Sources

### Official OpenAI sources

- OpenAI — **ChatGPT Work and Codex**  
  https://help.openai.com/en/articles/20001275

- OpenAI — **Using Cloud Browser in ChatGPT**  
  https://help.openai.com/en/articles/20001280

- OpenAI — **GPT-5.6 in ChatGPT**  
  https://help.openai.com/en/articles/20001354-gpt-56-in-chatgpt

- OpenAI — **Codex pricing and usage limits**  
  https://chatgpt.com/codex/pricing/

- OpenAI — **Using credits for flexible usage in ChatGPT personal plans**  
  https://help.openai.com/en/articles/12642688

- OpenAI — **Paid weekly Work and Codex rate-limit resets**  
  https://help.openai.com/en/articles/20001507

- OpenAI — **What is ChatGPT Plus?**  
  https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus

- OpenAI — **ChatGPT pricing**  
  https://chatgpt.com/pricing/

- OpenAI — **GPT-5.6 model documentation**  
  https://developers.openai.com/api/docs/models

- OpenAI — **ChatGPT for your most ambitious work**  
  https://openai.com/index/chatgpt-for-your-most-ambitious-work/

### Independent sources

- Simon Willison — **Understanding ChatGPT Work**, August 30, 2026  
  https://simonwillison.net/2026/Aug/30/understanding-chatgpt-work/

- TechCrunch — **OpenAI is building an AI agent for everything. Will everyone use them?**, August 24, 2026  
  https://techcrunch.com/2026/08/24/openai-is-building-an-ai-agent-for-everything-will-everyone-use-them/

---

## 15. Caveats

The product was changing rapidly at the time of this research. In particular:

- rate-limit windows and included allowances can change without corresponding model changes;
- model availability differs by subscription tier and product surface;
- experimental/local/cloud Work capabilities may evolve quickly;
- API prices and promotional pricing can change;
- user-visible product names have changed rapidly during the Codex-to-ChatGPT-desktop convergence.

For operational decisions, the current OpenAI Help Center, Codex pricing page, and in-product usage indicators should therefore take precedence over this dated research note.
