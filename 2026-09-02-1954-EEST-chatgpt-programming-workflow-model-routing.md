# ChatGPT Programming Workflow and Model Routing

**Date:** 2026-09-02 19:54 EEST (Europe/Riga)  
**Scope:** ChatGPT Chat, Work, Codex Desktop, Codex VS Code extension, and Codex CLI  
**Focus:** Efficient planning, implementation, debugging, and review for layered applications under ChatGPT Plus usage constraints

## Executive summary

For a conventional but non-trivial application with a database layer, backend/business logic, API surface, and frontend, the optimal workflow is **not** to use the highest-capacity model and highest reasoning effort for every step.

A more efficient routing policy is:

> **Sol High/XHigh for difficult planning and architectural reasoning → Terra Medium for normal implementation → Terra High or Sol for escalation → Sol Medium/High for important holistic review.**

Luna is useful for narrowly specified, repetitive, and locally verifiable implementation work. Sol XHigh, Max, and especially Ultra should be treated as exception modes rather than coding defaults.

The main principle is to route work according to **uncertainty and architectural scope**, not simply according to whether the task is called “coding.”

---

## 1. Recommended default matrix

| Task | Recommended model | Effort | Best surface |
|---|---|---:|---|
| Requirements discussion | Sol | High | Chat |
| Conceptual architecture | Sol | High | Chat |
| Difficult architecture / major redesign | Sol | XHigh | Chat or Codex |
| Exceptional architecture / deeply ambiguous problem | Sol | Max | Codex |
| Repository-grounded implementation planning | Sol | High | Codex |
| Normal feature implementation | Terra | Medium | Codex |
| Cross-layer implementation | Terra | High | Codex |
| Small, tightly specified coding task | Luna | Medium/High | Codex |
| Mechanical/repetitive edits | Luna | Medium | Codex |
| Normal debugging | Terra | Medium/High | Codex |
| Difficult debugging | Terra High → Sol Medium/High | Escalating | Codex |
| Final holistic review | Sol | Medium/High | Codex |
| Security-sensitive or architecture-sensitive review | Sol | High/XHigh | Codex |

### Practical default

For most serious application development:

1. **Chat + Sol High** for conceptual reasoning when repository access is not necessary.
2. **Codex + Sol High** for repository-grounded planning.
3. **Codex + Terra Medium** for the majority of implementation.
4. Escalate to **Terra High** when the task crosses several layers or becomes ambiguous.
5. Escalate to **Sol Medium/High** for hard debugging, architectural corrections, or high-risk changes.
6. Use **Sol Medium/High** for important final review.

---

## 2. Highest reasoning is not automatically the best planning setting

The intuitive workflow “use the strongest model at the highest effort to make the plan, then use something cheaper to execute it” is directionally correct but can still waste usage.

OpenAI’s current guidance treats **medium reasoning as a general baseline** and recommends increasing reasoning when the problem warrants it rather than automatically starting at the maximum setting. Max-level reasoning is intended for the hardest quality-first workloads.

For application work:

### Sol High should be the normal architecture setting

Use it for:

- deciding backend/frontend boundaries;
- choosing persistence patterns;
- designing domain models;
- reasoning about caching;
- planning authentication and authorization;
- evaluating architectural alternatives;
- designing API contracts;
- planning significant refactors;
- deciding how state moves through several layers.

### Sol XHigh is appropriate when

- several architectural choices have serious trade-offs;
- the existing repository is large or historically inconsistent;
- the consequences of an incorrect design are expensive;
- several subsystems interact in non-obvious ways;
- the task requires substantial counter-analysis before implementation.

### Sol Max / Ultra should be exceptional

Do not make Max or Ultra a routine planning default. They make sense when the problem is unusually difficult, uncertain, or benefits from extensive decomposition and verification.

---

## 3. Terra Medium is the default implementation model

For an implementation task with a sufficiently clear plan, most of the architectural uncertainty has already been removed.

Example:

```text
1. Add remaining_space to the database entity.
2. Add migration.
3. Extend response schema.
4. Update service transformation.
5. Update API endpoint.
6. Extend TypeScript interface.
7. Display value in the truck popup.
8. Add tests.
9. Run backend and frontend test suites.
```

This is a multi-file task, but it does not require frontier-level architectural reasoning at every step.

**Terra Medium is the preferred worker for this category.**

It should be the default for:

- implementing ordinary CRUD functionality;
- adding fields through persistence/API/frontend layers;
- implementing clearly specified endpoints;
- updating existing services;
- normal component changes;
- implementing tests alongside features;
- small and medium refactors whose intended end state is already known.

The most useful change to a coding workflow is therefore:

> **Do not make Sol High or Sol XHigh the normal implementation default. Make Terra Medium the default and escalate only when evidence justifies escalation.**

---

## 4. Terra High for genuinely cross-layer work

Some implementation tasks remain reasoning-heavy even after a plan exists.

Example:

```text
DB / source system
    ↓
ETL
    ↓
domain representation
    ↓
service layer
    ↓
API serialization
    ↓
TypeScript client
    ↓
UI state
    ↓
map or visualization
```

A change that crosses most of this chain may require continuous local decisions about data representation, compatibility, error handling, sequencing, and tests.

Use **Terra High** when:

- a feature touches several layers;
- implementation decisions cannot be fully predetermined;
- the agent must infer conventions from several parts of the repository;
- failures may arise from interactions rather than one local function;
- the task is a substantial but still conventional refactor.

Terra High is a strong “senior implementation” mode without paying the full cost of Sol for every token of coding work.

---

## 5. Luna as a fast worker, not the project architect

Luna is most useful when the task is narrow, explicit, repetitive, and easy to verify.

Good Luna tasks include:

- adding unit tests for already defined behavior;
- updating repetitive CRUD endpoints;
- propagating an already-defined field through simple structures;
- updating TypeScript interfaces from a known API schema;
- generating fixture data;
- fixing lint or formatting issues;
- renaming a symbol consistently;
- adding docstrings;
- updating straightforward documentation;
- implementing a clearly specified migration;
- mechanical dependency or configuration edits.

A useful operational rule is:

> **Luna should not have to discover what the application ought to do. The specification should already make that clear.**

Community reports from recent Codex usage generally support Luna as a useful high-volume worker, but reports are more mixed when Luna is asked to make substantial application-level decisions. Therefore Luna is better treated as a junior implementation agent than as the default developer for an entire layered application.

---

## 6. Use an escalation ladder instead of one fixed coding model

Rather than asking “Which model is my coding model?”, use an escalation policy.

```text
Luna Medium/High
    ↓
Terra Medium        ← DEFAULT IMPLEMENTATION
    ↓
Terra High
    ↓
Sol Medium
    ↓
Sol High
    ↓
Sol XHigh
    ↓
Sol Max / Ultra
```

### Tier 1 — Luna Medium/High

Use for clearly specified, mechanical, locally verifiable work.

### Tier 2 — Terra Medium

Default for ordinary software development.

### Tier 3 — Terra High

Use for cross-file, cross-component, or reasoning-heavy implementation.

### Tier 4 — Sol Medium/High

Use for difficult bugs, architecture-sensitive implementation, large refactors, or when Terra repeatedly fails.

### Tier 5 — Sol XHigh

Use for serious architecture, highly ambiguous failures, major migrations, or high-consequence design work.

### Tier 6 — Sol Max / Ultra

Reserve for exceptional problems.

This is substantially more efficient than permanently selecting one powerful model.

---

## 7. Chat vs Work vs Codex

The product surface should also be routed according to the type of work.

### Regular Chat

Best for discussion and reasoning that does not require a live working tree:

- requirements analysis;
- architectural brainstorming;
- technology evaluation;
- comparing libraries or frameworks;
- discussing alternative designs;
- researching external documentation;
- reviewing an architectural proposal;
- producing a conceptual specification.

A good default is:

> **Chat + Sol High for conceptual architecture.**

For a Plus subscriber this can also be usage-efficient because ordinary Chat and agentic Work/Codex workflows are not identical consumption paths.

### Work

Best when the task involves a longer multi-step process or a finished deliverable built from several sources, for example:

- analyze requirements plus several documents;
- synthesize specifications and external sources;
- create an implementation specification;
- produce a substantial report or structured deliverable.

For actual repository modification, Work is generally not the main programming environment if Codex can work directly with the local repository.

### Codex

Best when the task depends on the actual codebase:

- inspect files and imports;
- follow call chains;
- modify code;
- run tests;
- inspect failures;
- use Git state;
- build or lint the project;
- implement and verify repository changes.

A useful distinction is:

> **Conceptual architecture → Chat.**  
> **Implementation architecture → Codex.**

---

## 8. Repository-grounded planning belongs in Codex

There is an important boundary between generic planning and implementation planning.

### Conceptual question

> What is the best architecture for historical route reconstruction in this kind of application?

This can be handled in Chat using Sol High.

### Repository-grounded question

> Inspect this repository and determine exactly how historical route reconstruction should be introduced without breaking the existing ETL, API, and frontend architecture.

This belongs in Codex because plan quality depends on facts contained in the repository:

- current schemas;
- imports;
- service boundaries;
- migrations;
- tests;
- frontend state flow;
- existing conventions;
- Git history/state where relevant.

For this category, **Codex + Sol High** is a strong planning combination.

---

## 9. VS Code extension vs Codex Desktop vs CLI

These are best viewed as different interfaces to the Codex development environment rather than unrelated products.

### Codex VS Code extension — best for interactive implementation

Best when a human developer is actively steering one task.

Strengths:

- editor context is immediately available;
- easy inspection of generated changes;
- natural one-feature-at-a-time workflow;
- easy intervention and manual edits;
- good fit for Terra Medium implementation;
- convenient test/fix/review loop.

Operational model:

> **You + one AI developer.**

For day-to-day programming, this is often the most natural default.

### Codex Desktop — best as an engineering command center

Best when several tasks can proceed independently.

Strengths include:

- multiple agent threads;
- parallel work;
- isolated Git worktrees;
- supervisory rather than purely interactive development.

Example:

```text
Project

Agent A — backend feature
Agent B — frontend feature
Agent C — tests
Agent D — investigate database/source-system behavior
```

Operational model:

> **You + several AI developers.**

This becomes increasingly useful as repositories become larger and work can be decomposed cleanly.

### Codex CLI — best for terminal-centric and remote workflows

Strong use cases:

- SSH development;
- remote Linux machines;
- tmux sessions;
- backend-heavy development;
- migrations;
- shell-intensive work;
- infrastructure/configuration tasks;
- repositories where terminal execution is the dominant activity.

CLI should not be thought of as an inferior version of Codex. It is another interface optimized for terminal-oriented workflows.

---

## 10. Recommended end-to-end workflow for a layered application

```text
                           ┌──────────────────┐
                           │ Problem / feature│
                           └────────┬─────────┘
                                    │
                                    ▼
                       Regular Chat — Sol High
                    requirements / architecture
                                    │
                      difficult? ───┴──→ Sol XHigh
                                    │
                                    ▼
                         concise design document
                                    │
                                    ▼
                           Codex local repo
                              Sol High
                       inspect actual codebase
                                    │
                                    ▼
                         implementation plan
                                    │
                  ┌─────────────────┼─────────────────┐
                  │                 │                 │
               simple            normal          difficult
                  │                 │                 │
             Luna M/H        Terra Medium       Terra High
                  │                 │                 │
                  └─────────────────┼─────────────────┘
                                    │
                              tests + lint
                                    │
                                    ▼
                           Sol Medium/High
                              final review
                                    │
                                    ▼
                                 commit
```

The flow should be shortened whenever the task does not justify every stage.

---

## 11. Do not over-plan simple changes

A hidden cost of “Sol plans → cheaper model implements → Sol reviews” is that planning and review themselves consume resources.

For a small task such as:

```text
Add truck_type to the existing truck popup.
```

Do not automatically run:

```text
Sol XHigh architecture
→ exhaustive design plan
→ Terra implementation
→ Sol High audit
```

Prefer:

```text
Terra Medium
→ inspect
→ implement
→ test
```

By contrast, a change such as:

```text
Replace the current load-status classification with a temporal
WORKING/PLANNED model affecting ETL, database state, API filtering,
and map presentation.
```

justifies the full planning pipeline because the primary risk is architectural inconsistency rather than typing code.

### Rule

> **Planning depth should correspond to implementation uncertainty and blast radius.**

---

## 12. Plus usage optimization

For Plus users, model routing matters because Work/Codex agentic usage is finite and task cost depends on factors such as model selection, context size, reasoning effort, tools, and task complexity.

A common inefficient pattern is:

```text
Sol XHigh for planning
Sol High/XHigh for implementation
Sol High for review
```

Even when the implementation is routine.

A more sustainable pattern is:

```text
Sol High planning        — when planning is actually needed
Terra Medium coding      — default
Terra High escalation    — when implementation becomes difficult
Sol review               — only for important or risky changes
Luna                     — absorb repetitive worker tasks
```

The objective is not merely to use a cheaper model. It is to preserve high-capacity reasoning for the portions of the development process where it materially changes the result.

---

## 13. Recommended personal defaults

For a developer working across several non-trivial repositories:

### Regular Chat

**Default:** Sol High  
Escalate manually to XHigh for difficult architecture or research.

### Codex VS Code

**Default:** Terra Medium

Use for ordinary implementation and interactive coding.

### Codex Desktop

**Default:** Terra Medium

Choose stronger or weaker models per agent role when running several threads.

### Codex CLI

**Default:** Terra Medium

Escalate according to the same ladder used in VS Code/Desktop.

### Manual escalation policy

```text
Luna Medium/High
    ↓
Terra Medium        ← everyday implementation
    ↓
Terra High
    ↓
Sol Medium
    ↓
Sol High
    ↓
Sol XHigh
    ↓
Sol Max / Ultra
```

---

## 14. Useful mental model

A convenient, non-official role abstraction is:

> **Sol = architect / senior engineer / investigator**  
> **Terra = experienced everyday developer**  
> **Luna = fast junior developer / worker**

This avoids thinking that one model must handle the entire software lifecycle.

For a normal layered application, the majority of code changes should usually be handled by **Terra Medium**, while Sol is concentrated on difficult decisions, ambiguous failures, and high-value review. Luna is used to absorb mechanical work that does not require discovering the design.

---

## 15. Decision checklist before starting a coding task

Ask these questions in order:

1. **Does the task require understanding the actual repository?**
   - No → Chat may be sufficient.
   - Yes → Codex.

2. **Is the desired behavior already clear?**
   - No → plan first with Sol.
   - Yes → implementation can often start with Terra.

3. **How large is the blast radius?**
   - One local component → Luna or Terra Medium.
   - Several files/layers → Terra Medium/High.
   - Architecture-wide → Sol planning first.

4. **Can correctness be tested locally?**
   - Yes → weaker worker models are safer because tests provide feedback.
   - No → use stronger reasoning and review.

5. **Has the current model failed more than once for substantive reasons?**
   - Yes → escalate one tier rather than repeatedly prompting the same configuration.

6. **Would a second independent review materially reduce risk?**
   - If yes, use Sol review for migrations, security changes, architectural refactors, or high-consequence business logic.

---

## 16. Sources and evidence

### Official OpenAI material

- OpenAI model selection / latest-model guidance:  
  <https://developers.openai.com/api/docs/guides/latest-model>
- GPT-5.6 Terra model documentation:  
  <https://developers.openai.com/api/docs/models/gpt-5.6-terra>
- GPT-5.6 Luna model documentation:  
  <https://developers.openai.com/api/docs/models/gpt-5.6-luna>
- GPT-5.6 announcement / model-family information:  
  <https://openai.com/index/gpt-5-6/>
- ChatGPT Work/Codex usage documentation:  
  <https://help.openai.com/en/articles/11369540>
- Codex app introduction and parallel-agent/worktree workflow:  
  <https://openai.com/index/introducing-the-codex-app/>
- Codex upgrades / IDE and CLI workflow:  
  <https://openai.com/index/introducing-upgrades-to-codex/>
- Codex harness discussion:  
  <https://openai.com/index/unlocking-the-codex-harness/>

### Recent community experience

Community reports are useful for operational patterns but should be treated as anecdotal rather than authoritative.

- Discussion of GPT-5.6 model selection for Codex:  
  <https://www.reddit.com/r/codex/comments/1vf3i0r/after_researching_gpt56_models_heres_the_simple/>
- Discussion of stretching Codex limits through model routing:  
  <https://www.reddit.com/r/OpenaiCodex/comments/1w2aa7y/how_ive_been_making_my_codex_limits_last_much/>
- Luna vs Terra vs Sol coding experience:  
  <https://www.reddit.com/r/codex/comments/1vlrhij/luna_vs_terra_vs_sol_for_coding/>
- Discussion of Sol planning + Luna execution trade-offs:  
  <https://www.reddit.com/r/codex/comments/1vxbuf2/sol_for_planning_luna_for_execution_is_this/>

---

## Bottom line

For substantial but conventional application development in September 2026:

> **Use Sol to decide difficult things.**  
> **Use Terra Medium to write most of the application.**  
> **Use Terra High when implementation itself becomes reasoning-heavy.**  
> **Use Luna for well-specified mechanical work.**  
> **Escalate instead of permanently over-provisioning.**

The most important workflow improvement is therefore not choosing one “best coding model,” but establishing a disciplined **model-routing and escalation policy** across planning, implementation, debugging, and review.
