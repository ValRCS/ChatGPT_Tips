# ChatGPT Plus Usage Optimization: Model, Effort, and Tool Routing

**Research date:** 2026-09-01  
**Scope:** ChatGPT Plus, regular Chat, ChatGPT Work, ChatGPT Desktop, Codex Desktop, Codex VS Code extension, GPT-5.6 Sol/Terra/Luna, reasoning effort, and practical quota optimization.

## Executive summary

The key lesson from intensive use on 2026-09-01 is that maximizing a ChatGPT Plus subscription is not mainly about finding one "best model." It is about making three separate routing decisions correctly:

1. **Choose the right execution surface:** Chat, Work, or Codex.
2. **Choose the cheapest model that is strong enough:** Luna, Terra, or Sol.
3. **Choose the lowest reasoning effort that reliably produces the required quality:** usually Medium, escalating to High only when needed.

A practical default policy is:

- **Regular Chat:** use the normal Chat experience for questions, discussion, planning, explanation, brainstorming, and ordinary web research.
- **Work/Codex:** reserve the shared agentic allowance for tasks that genuinely benefit from executing multi-step work, manipulating files, using a browser, running commands, producing artifacts, or editing repositories.
- **GPT-5.6 Terra Medium:** use as the general default for most Work and Codex tasks.
- **GPT-5.6 Luna:** use aggressively for mechanical, repetitive, well-specified, testable work.
- **GPT-5.6 Sol:** reserve for resolving uncertainty, difficult architecture, ambiguous debugging, high-value synthesis, or genuinely hard research problems.
- **High / Extra High / Max:** treat as escalation settings, not sticky defaults.

OpenAI's current model guidance explicitly recommends **Medium as the balanced starting point**, testing one reasoning level lower when possible, using **High or xHigh only when they provide a measured quality improvement**, and reserving **Max for the hardest quality-first workloads**.

The strongest operational rule is:

> **Choose the harness according to the actions required; choose the model according to the reasoning required.**

A task can be intellectually easy but still belong in Work or Codex because it requires sustained execution. Conversely, a difficult conceptual problem can often remain in regular Chat if the desired outcome is an answer rather than an agent operating on files, repositories, or websites.

---

## 1. Why the five-hour allowance can disappear quickly

On 2026-09-01, intensive use consumed roughly 92% of the five-hour agentic allowance after combining:

- GPT-5.6 Sol at very high reasoning effort in ChatGPT Desktop;
- Work usage from the Android app;
- additional Work/Codex activity;
- long repository-aware sessions and tool use.

The important quota fact is that **Codex, ChatGPT Work, ChatGPT for Excel, and Workspace Agents draw from the same agentic usage and credit pool**. Moving from Desktop Work to mobile Work to Codex does not create independent quotas.

OpenAI also states that consumption varies with:

- selected model;
- execution location;
- task complexity;
- context size;
- reasoning effort;
- speed;
- tool use;
- long-running or extended sessions.

Therefore a long repository-aware Sol High/Extra-High task with tools is intrinsically expensive compared with a short Luna or Terra task.

### Current OpenAI guidance

OpenAI's GPT-5.6 documentation says:

- `medium` is the balanced starting point;
- `low` is appropriate for latency-sensitive work;
- `high` and `xhigh` should be used where extra reasoning shows a measured quality gain;
- `max` should be reserved for the hardest quality-first workloads.

OpenAI also specifically encourages testing **one reasoning level lower** than the current baseline.

This strongly argues against using Sol High as a default for routine Work or Codex activity.

---

## 2. The GPT-5.6 family should be treated as a routing hierarchy

OpenAI currently positions the GPT-5.6 family as follows:

| Model | OpenAI positioning | Best practical use |
|---|---|---|
| **GPT-5.6 Sol** | Flagship capability | Difficult reasoning, architecture, ambiguity resolution, hard debugging, complex research synthesis |
| **GPT-5.6 Terra** | Balance of intelligence and cost | Everyday substantial Work/Codex tasks, normal software engineering, structured research and artifact work |
| **GPT-5.6 Luna** | Fastest and most affordable | Mechanical transformations, repetitive edits, routine implementation, background work, well-specified testable tasks |

As of 2026-07-30, OpenAI reduced the effective cost of Terra and Luna and explicitly stated that these reductions are reflected in **how usage counts against paid subscriptions in ChatGPT Work and Codex**. Terra and Luna therefore do not merely have lower API prices; they also consume fewer subscription credits.

Indicative current API prices, useful as a proxy for relative model economics, are:

| Model | Input / 1M tokens | Cached input / 1M | Output / 1M |
|---|---:|---:|---:|
| **Sol** | $4.00 | $0.40 | $20.00 |
| **Terra** | $2.00 | $0.20 | $12.00 |
| **Luna** | $0.20 | $0.02 | $1.20 |

These prices are not a literal formula for the Plus percentage meter, but they demonstrate the large cost gradient underlying model choice.

### Practical interpretation

The hierarchy should not be understood simply as "bad / good / best." A better interpretation is:

- **Luna:** the task is already specified and success is readily testable.
- **Terra:** the task needs independent reasoning, but the problem structure is understood.
- **Sol:** discovering the correct interpretation, architecture, or plan is itself a major part of the task.

A particularly efficient pattern is:

> **Sol to resolve uncertainty and define the plan -> Terra or Luna to implement the now-specified work.**

OpenAI itself recommends this kind of model matching and describes Luna as suitable for multi-step workflows and routine implementation.

---

## 3. Surface selection matters before model selection

OpenAI currently distinguishes the three main experiences in ChatGPT as:

- **Chat:** conversational assistance, search, brainstorming, answers, explanations and short-form help.
- **Work:** longer multi-step work, research, files, artifacts, browser use and finished deliverables.
- **Codex:** software development and technical repository work.

This distinction is crucial for Plus optimization because ordinary Chat and Work/Codex do not draw from the same quota domain.

### Recommended routing

| Desired outcome | Recommended surface |
|---|---|
| Answer, explanation, conceptual discussion | **Chat** |
| Brainstorming or planning | **Chat** |
| Normal current web research and synthesis | **Chat** |
| Difficult conceptual reasoning without execution | **Chat Medium/High** |
| Multi-step research requiring browser/files and a finished artifact | **Work** |
| Create a document, spreadsheet, presentation, report or Site | **Work** |
| Operate on local non-code files/apps | **Desktop Work Local** |
| Edit a repository while actively coding in the IDE | **Codex VS Code extension** |
| Large repository-wide autonomous engineering | **Codex Desktop** |
| Run tests, commands, Git operations and iterative code edits | **Codex** |
| Coordinate parallel software-engineering workstreams | **Codex Desktop**, deliberately |

### The critical principle

A task being "important" does **not** imply it needs a high reasoning setting.

Likewise, a task being "simple" does **not** imply regular Chat is the right harness.

For example:

- "How should students keep forks synchronized with an upstream teaching repository?" -> **Chat**.
- "Implement the agreed fork workflow in the course repository, create documentation, validate it and commit it." -> **Codex/Work**.

The first is primarily a reasoning/answer problem. The second is primarily an execution problem.

---

## 4. Evidence from actual work on 2026-09-01

GitHub activity during roughly the five-hour window provides a useful real-world sample. It is incomplete because some local ChatGPT Desktop work had not yet been synchronized to GitHub.

### Visible work units

#### A. Production V4 architecture plan

Repository: `ValRCS/truck_fleet_dispatch_visualizer`  
Commit: `ff8d3f1f19407456419a5f2e571074beb7c3668f`

This work produced a large DB2-first production simplification plan. It required:

- repository-wide architectural inspection;
- distinguishing verified facts from inference;
- reconciling stakeholder knowledge and DB2 schema evidence;
- deciding which prototype components could safely be removed;
- preserving deployment constraints and domain semantics;
- defining a future implementation path.

**Recommended configuration:** **Sol High** is justified. A final xHigh/Max review could be reasonable if the architectural decision carries enough value.

This is a genuine frontier-reasoning task.

#### B. Codex VS Code/Desktop synchronization research

Repository: `ValRCS/ChatGPT_Tips`  
Commit: `3102982049c7036ae45ace02065d3c30b4ed5582`

This work involved current web research, product-state reconciliation and comparison of upstream Codex issues.

**Recommended configuration:** **Terra High** or **Sol Medium**. Sol High is usually unnecessary.

#### C. ChatGPT Work/Plus access-mode research

Repository: `ValRCS/ChatGPT_Tips`  
Commit: `7008dce79ee96e5d77f7717aa692000a90ae0aef`

This required current OpenAI research, a product comparison, quota interpretation and synthesis.

**Recommended configuration:** **Terra High** or **Sol Medium**.

#### D. Week 1 quiz + Moodle GIFT

Repository: `ValRCS/ValRCS-RBS_BS0013_Data_Structures_Instructor`  
Commit: `c1fd8229028aaa4bd90745daf19c0b0dc331472e`

The lecture content and pedagogical context already existed. The task required generating ten defensible multiple-choice questions, explanations and GIFT-format output.

**Recommended configuration:** **Terra Medium** or **Luna High**. Sol High would be poor quota economics.

#### E. Week 1 Codespaces package

Repository: `ValRCS/ValRCS-RBS_BS0013_Data_Structures_Instructor`  
Commit: `5d590309f21f4ab9d6f21361b8f0d8257047026d`

This was a bounded engineering task involving:

- devcontainer configuration;
- CMake;
- VS Code tasks/debugging configuration;
- C++ starter files;
- local compilation and validation;
- repository organization.

**Recommended configuration:** **Terra Medium**. Escalate only if difficult debugging appears.

#### F. DB2 export data dictionary profiling

Repository: `ValRCS/truck_fleet_dispatch_visualizer`  
Commit: `5db5ffcc3b1f64a43f5eb15c211583872d4f7604`

This required direct profiling, anomaly detection, sentinel discovery, value distributions and cautious semantic interpretation.

**Recommended configuration:** **Terra High** or **Sol Medium**. Sol High is appropriate only for unresolved domain/schema inference.

### Main conclusion from the sample

Of the visible work units, only the production V4 architectural analysis clearly justified Sol High throughout. Several other jobs were substantial, but their complexity was bounded and their output was testable or structured.

The sample therefore supports changing the default from **Sol High -> Terra Medium** for Work/Codex.

---

## 5. Recommended reasoning-effort ladder

The effort setting should be treated as an escalation ladder rather than a measure of how important the task feels.

| Effort | Recommended use |
|---|---|
| **Low / Light** | Mechanical or latency-sensitive work with clear instructions and validation |
| **Medium** | **Default for normal substantial work** |
| **High** | Several interacting constraints, non-obvious planning/debugging, or expensive potential rework |
| **Extra High / xHigh** | Hard problem where High plausibly leaves reasoning quality on the table |
| **Max** | Exceptional quality-first tasks where extra compute is intentionally justified |
| **Ultra** | Complex parallelizable work that genuinely benefits from multiple coordinated agents |

The most important discipline is:

> **Do not choose High because the task matters. Choose High because the task is reasoning-difficult.**

A high-stakes but mechanically specified task may still be appropriate for Luna or Terra with good tests and review.

---

## 6. Recommended defaults for a ChatGPT Plus workflow

### Regular Chat

Use regular Chat liberally for:

- explanations;
- planning;
- design discussion;
- comparisons;
- normal research;
- critique;
- preliminary reasoning before execution.

For Plus, GPT-5.6 Sol powers the paid Chat experience. OpenAI currently lists Medium and High as included on Plus; Extra High and Pro are not included in ordinary Plus Chat. Automatic reasoning does not consume the manually selected reasoning allowance.

A sensible approach is to remain in the normal Chat experience and manually select Medium or High only when the question requires it.

### Work and Codex

Recommended persistent default:

> **GPT-5.6 Terra + Medium reasoning**

Escalation path:

> **Terra Medium -> Terra High -> Sol Medium -> Sol High -> xHigh/Max**

For clearly mechanical work, move in the opposite direction:

> **Terra Medium -> Luna Medium/High**

### Surface/model matrix

| Surface | Default | Escalation |
|---|---|---|
| Regular Chat | Normal Chat / automatic reasoning | Medium -> High |
| Web/mobile Work | **Terra Medium** | Terra High -> Sol Medium -> Sol High |
| Desktop Work Cloud/Local | **Terra Medium** | Same |
| Codex VS Code extension | **Terra Medium** | Luna for mechanical work; Sol for hard debugging/architecture |
| Codex Desktop | **Terra Medium** | Sol Medium/High for repo-wide design; xHigh/Max deliberately |
| Routine delegated/background work | **Luna Medium** | Luna High before larger model |

---

## 7. Image-generation tasks are a useful counterexample

A task such as:

> "Read the lecture notes and visual guidelines, generate ten appropriate lecture images, organize the files correctly, and commit them to the repository."

is **not** necessarily reasoning-difficult, but it is still a strong Work task.

Its complexity is primarily orchestration:

```text
lecture + instructor notes + guidelines
                |
                v
       identify visual needs
                |
                v
       define image specifications
                |
                v
          generate images
                |
                v
        inspect / regenerate
                |
                v
       name and organize files
                |
                v
      update inventory / README
                |
                v
          commit and verify
```

Regular Chat can often discuss or specify the images, but the end-to-end workflow benefits from an agent harness that can sustain multiple operations.

### Recommended configuration

For a normal lecture where the pedagogy and design system are already established:

> **Work + Terra Medium**

Escalate to **Terra High** if the visuals require substantial conceptual design, for example:

- technically precise data-structure diagrams;
- subtle algorithmic visualizations;
- a coherent narrative sequence across many slides;
- mathematical correctness that is not easily validated mechanically.

If a detailed visual manifest already exists, some execution may be appropriate for **Luna Medium/High**.

### Important conceptual distinction

Increasing the supervising model from Terra Medium to Sol Extra High does not necessarily improve the underlying image renderer proportionally. The model is mainly providing:

- reasoning;
- image specification;
- prompt construction;
- tool orchestration;
- evaluation and retry decisions.

If the main failure is an awkward image composition or a malformed generated object, **improving the prompt or regenerating the asset is often more useful than escalating the whole Work session to Sol Extra High**.

---

## 8. Durable instructions reduce future quota use

One of the strongest optimization techniques is to stop asking expensive models to rediscover the same project conventions every session.

Durable project knowledge should live in repository files such as:

- `AGENTS.md`;
- architecture documents;
- course/instructor conventions;
- visual-design guidelines;
- naming rules;
- validation procedures;
- release checklists;
- data dictionaries.

For lecture visual production, for example, a stable `visual-guidelines.md` should encode:

- aspect ratios and resolutions;
- branding requirements;
- background conventions;
- typography constraints;
- whether text inside generated images is acceptable;
- diagram versus generative-image preferences;
- filename rules;
- repository locations;
- visual-density expectations;
- when **not** to create an image.

Then future agent work becomes:

> "Apply the established visual system to Week 7."

rather than:

> "Invent a visual system, infer all conventions, and apply it to Week 7."

The former is a Terra/Luna problem. The latter can legitimately need Sol.

OpenAI's own GPT-5.6 efficiency engineering also emphasizes avoiding context bloat and repeated work.

---

## 9. A practical routing policy

Before starting a prompt, ask two questions.

### Question 1: Does this require agency?

If the desired output is primarily an answer, explanation, analysis, recommendation or discussion:

> **Use Chat.**

If the task must actually manipulate files, websites, repositories, applications, commands or artifacts:

> **Use Work or Codex.**

### Question 2: How much uncertainty must the model resolve?

If the instructions and validation criteria are already clear:

> **Luna or Terra.**

If the task requires normal independent judgment:

> **Terra Medium.**

If resolving ambiguity is itself difficult:

> **Sol Medium/High.**

If the task is truly exceptional and quality-first:

> **xHigh/Max, deliberately.**

This produces the following compact decision tree:

```text
Need mainly an answer?
    |
    +-- yes --> Chat
    |
    +-- no --> Need file/browser/repo/application execution?
                    |
                    +-- general knowledge/artifact work --> Work
                    |
                    +-- software/repository work --> Codex

Then select model:

well specified/testable --> Luna
normal substantial work  --> Terra
hard uncertainty          --> Sol

Then select effort:

Medium by default
   -> High if necessary
   -> xHigh/Max only with a reason
```

---

## 10. Suggested quota-management behavior inside a five-hour window

The following is an operational heuristic, not an OpenAI-published rule.

| Five-hour usage consumed | Recommended behavior |
|---:|---|
| **0-50%** | Terra Medium freely; Luna for routine jobs; Sol Medium/High when clearly justified |
| **50-75%** | Move routine implementation aggressively to Luna/Terra; keep discussion/research in Chat |
| **75-90%** | Reserve Work/Codex for tasks that genuinely need agency |
| **90%+** | Sol High/xHigh should be exceptional; prefer regular Chat for all analytical discussion |

This is more effective than simply rationing the number of prompts because agentic usage is highly non-uniform.

---

## 11. Simon Willison's practical observations on Work

Simon Willison's 2026-08-30 review, **"Understanding ChatGPT Work,"** provides a useful independent technical perspective.

He distinguishes:

- **Work Cloud**, available through web/mobile/desktop and running on OpenAI infrastructure;
- **Work Local**, available through the desktop application and able to operate directly on the local computer.

His testing identifies several capabilities that materially distinguish Work from Chat:

- selectable Sol, Terra and Luna models;
- Internet-capable code execution;
- a full headless Chrome browser;
- persistent filesystem behavior;
- sub-agents;
- ChatGPT Sites;
- workflow automation.

This supports the same practical conclusion reached here: **Work is valuable primarily because of its execution environment and agent capabilities, not merely because it exposes a stronger model.**

Willison also describes sub-agents as a power-user feature. This is a useful warning for quota optimization: multi-agent/Ultra-style execution should be selected because the task genuinely parallelizes, not because "more agents" sounds generally better.

---

## 12. Recommended policy for teaching-material production

A typical teaching workflow can be routed as follows:

| Stage | Recommended configuration |
|---|---|
| Discuss lecture content | **Chat** |
| Critically review lecture structure | **Chat Medium/High** |
| Define overall visual pedagogy initially | **Sol Medium/High**, infrequently |
| Create visual inventory for a normal week | **Work Terra Medium** |
| Difficult visual inventory | **Work Terra High** |
| Generate 8-15 specified assets | **Work Terra Medium** |
| Mechanical diagram/render/export work | **Luna Medium/High** where practical |
| Organize files and commit | **Terra Medium or Luna** |
| Validate technical correctness | **Terra Medium/High** |
| Major redesign after poor results | **Sol Medium/High** |

The same principle applies to laboratory packages and quizzes: once pedagogical structure is established, the remaining execution often belongs to Terra or Luna rather than Sol.

---

## 13. Recommended policy for software projects

### Architecture and uncertain domain reasoning

Use **Sol Medium/High** for:

- deciding architecture;
- reconciling conflicting evidence;
- interpreting unclear domain semantics;
- difficult repository-wide refactors;
- debugging where the cause is unknown and spans several systems.

### Implementation after the plan is established

Use **Terra Medium** or **Luna High** for:

- implementing a clearly defined plan section;
- removing known obsolete modules;
- repairing imports;
- writing ordinary tests;
- running tests and making bounded fixes;
- documentation updates;
- formatting and mechanical transformations.

A useful software-engineering pattern is therefore:

```text
Sol:   decide what should change and why
Terra: implement substantial ordinary changes
Luna:  execute mechanical/testable subtasks
Sol:   return only if validation reveals genuine uncertainty
```

---

## 14. Final recommendations

### Change the Work/Codex default

The single highest-leverage change is:

> **Use Terra Medium as the persistent default instead of Sol High.**

### Use Luna much more often

Luna is now explicitly designed for inexpensive multi-step tool-using work and routine implementation. It should be treated as a production agent model, not merely as a low-end fallback.

### Reserve Sol for uncertainty

Use Sol where additional intelligence changes the probability of obtaining the correct architecture, interpretation, diagnosis or synthesis.

### Reserve Work/Codex for execution

Do not consume the shared five-hour agentic pool for ordinary conversation simply because the topic concerns work or programming.

### Escalate effort after evidence, not before

Start from Medium. Move to High when the task demonstrates that more reasoning is useful. Treat Extra High/xHigh and Max as deliberate exceptions.

### Encode project knowledge durably

Good `AGENTS.md`, design guidelines, data dictionaries and explicit plans convert future Sol problems into cheaper Terra/Luna execution tasks.

---

## Sources

### OpenAI

1. **GPT-5.6: Frontier intelligence that scales with your ambition**  
   https://openai.com/index/gpt-5-6/

2. **Advancing the price-performance frontier with GPT-5.6** (2026-07-30)  
   https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/

3. **How GPT-5.6 fuses frontier intelligence with frontier efficiency** (2026-07-29)  
   https://openai.com/index/gpt-5-6-frontier-intelligence-efficiency/

4. **GPT-5.6 model guidance**  
   https://developers.openai.com/api/docs/guides/latest-model

5. **GPT-5.6 Sol model documentation**  
   https://developers.openai.com/api/docs/models/gpt-5.6-sol

6. **GPT-5.6 Terra model documentation**  
   https://developers.openai.com/api/docs/models/gpt-5.6-terra

7. **GPT-5.6 in ChatGPT**  
   https://help.openai.com/en/articles/20001354-gpt-56-in-chatgpt/

8. **Using Codex with your ChatGPT plan**  
   https://help.openai.com/en/articles/11369540

9. **ChatGPT Work and Codex**  
   https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex

### Independent practitioner analysis

10. Simon Willison, **Understanding ChatGPT Work**, 2026-08-30  
    https://simonwillison.net/2026/Aug/30/understanding-chatgpt-work/

### Related repository research from the same day

11. `2026-09-01-chatgpt-work-plus-capabilities-and-access-modes.md`

12. `2026-09-01-1420-EEST-codex-vscode-desktop-project-chat-sync-status.md`

---

## Status

**Snapshot date:** 2026-09-01.  
ChatGPT, Work, Codex, model availability, effort controls and quota policies are changing rapidly. Revalidate this guide against current OpenAI documentation before relying on specific limits, model availability or pricing in future months.
