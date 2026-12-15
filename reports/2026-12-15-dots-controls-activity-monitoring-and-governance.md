# Dots: Controls, Activity Monitoring and Governance

**Research date:** 2026-12-15 (Europe/Riga). **Scope:** ChatGPT Plus, Android, web and desktop; supervising persistent personal agents. **Evidence:** Records the December 15 discussion and its official documentation references. No account-specific UI inspection, permissions test or independent action-log export test was performed. Menu labels may differ by rollout, device and app version. See also the [December 15 ecosystem assessment](2026-12-15-dots-ecosystem-and-persistent-agent-workflows.md).

## 1. Activity and control surfaces

Start at [chatgpt.com/dots](https://chatgpt.com/dots) on web or the Dot area of the native app. Open the dot name/avatar or profile menu to locate Activity, Scheduled, Computers, customization and pause controls. Treat the following paths as navigation guidance rather than verified screenshots of every client.

| Surface | Purpose |
| --- | --- |
| Activity | Monitor running and completed tasks, progress, intermediate steps, results, generated files and approval requests. Open individual tasks to inspect, redirect or stop them where supported. |
| Scheduled | Review future and recurring tasks; pause or cancel separately as needed. |
| Computers | Inspect cloud computer/browser and authorized local computers; manage access. |
| Customize / Custom rules | Set behavioral instructions and action-specific approval rules. |
| Profile menu | Pause, resume or delete the dot, subject to documented behavior. |
| Plugins | Review or disconnect connected services and available permission settings. |

```mermaid
flowchart TD
    U["Human supervisor"] --> P["Dot profile"]
    P --> A["Activity: inspect tasks and results"]
    P --> S["Scheduled: inspect recurring jobs"]
    P --> C["Computers: access and browser supervision"]
    P --> R["Customize: action rules"]
    P --> D["Pause / resume / delete"]
    A --> T["Task detail: inspect, redirect, stop"]
    R --> X["Approval or human handoff"]
    U --> G["Plugin / account permissions"]
```

Activity is the principal operational monitoring interface; it is not established to be a complete forensic audit log.

## 2. Action-specific Custom Rules

The December 15 discussion identified desktop/web navigation via Settings → Personalization → Permissions → Custom rules, and mobile navigation via Sidebar → Customize → Custom rules or Behavior. Exact labels and availability should be checked on the actual device. Consult the current [Control your dot](https://learn.chatgpt.com/docs/dots/controls) guidance.

| Rule | Intended behavior |
| --- | --- |
| Take action without asking | May perform the specified action independently, subject to other permissions and safeguards. |
| Take action when you say so | An explicit request authorizes the scoped action; otherwise seek approval. |
| Ask before taking action | Request approval before proceeding. |
| Hand off to you | Leave the action for the human to perform. |

Natural-language rules are a behavioral layer, not a technical security sandbox. Plugin permissions, account access, built-in approval mechanisms and external service controls remain applicable. Use technical permission restrictions where available; do not assume that a custom rule revokes a connector's write scope.

The recommended complete least-privilege policy and copyable instructions are maintained in [the supervision configuration template](../configuration/2026-12-15-dots-supervision-policy-and-activity-ledger.md). In summary, allow authorized read-only research and analysis, require explicit requests for repository writes and delegated Work/Codex tasks, ask before software installations or local changes, and reserve email sending, purchases, destructive changes, merges and deployments for the human.

## 3. Pause, stop and revoke are different operations

```mermaid
flowchart TD
    U["Human: suspend agent activity"] --> P["Pause parent dot"]
    U --> W["Inspect and stop Work tasks"]
    U --> C["Inspect and stop Codex tasks"]
    U --> S["Pause or cancel recurring schedules"]
    U --> R["Revoke computer access / disconnect plugins"]
    P -. "May not terminate existing delegated work" .-> W
    P -. "May not terminate existing delegated work" .-> C
    P -. "Do not assume schedules are cancelled" .-> S
    W --> V["Verify actual task state"]
    C --> V
    S --> V
    R --> V
```

| Objective | Suggested control |
| --- | --- |
| Suspend parent agent | Dot profile → menu → Pause |
| Resume | Dot profile → Resume |
| Stop a delegated task | Activity → task detail → Stop, or use its Work/Codex task controls |
| Disable recurring work | Scheduled → selected task → Pause/cancel |
| Remove local computer access | Computers → revoke access |
| Remove external service access | Plugins → disconnect or restrict permissions |
| Delete dot | Dot profile → menu → Delete; review retention and externally created artifacts separately |

No universal kill switch simultaneously stopping all delegated work, canceling schedules and revoking permissions was documented in the assessment. Inspect each independently. Completed external actions may be irreversible; disconnecting a plugin does not erase previously acquired context. Deleting the dot is not equivalent to deleting all externally stored artifacts.

## 4. Cloud and local computer supervision

A dot has its own cloud computer. Inspect its browser preview when supported; take over and return browser control when those controls are available. Review authorized computers and revoke access where necessary. Local computer authorization is separate from ordinary Work Sync or Codex connections. Do not assume one grants the other.

Start with cloud execution and approved non-confidential repositories. Before connecting any institutional machine, review data protection requirements, access boundaries, credentials and confidential material.

## 5. Activity ledger and independent evidence

Ask the dot to record requested, scheduled and proactive activities, including reads versus writes, tool usage, authorization, delegation links, results, verification, blockers and quota impact if known. A reusable prompt and Markdown ledger schema are in [the configuration template](../configuration/2026-12-15-dots-supervision-policy-and-activity-ledger.md).

An agent-generated activity report may be incomplete or mistaken. Cross-check it with independent records: Git commits and diffs, pull requests, CI runs, application logs, task status and external-service audit facilities where available. Do not publish real private activity logs in this public tips repository.

### Illustrative daily dashboard (synthetic data)

| Status | Count |
| --- | ---: |
| Completed | 3 |
| Running | 2 |
| Awaiting approval | 1 |
| Failed | 0 |

| Task | Type | Status |
| --- | --- | --- |
| Literature scan | Read-only research | Completed |
| Repository status review | GitHub read | Completed |
| Project briefing | Cloud analysis | Completed |
| Documentation review | Research | Running |
| Technology monitoring | Research | Running |
| Commit findings | GitHub write | Approval needed |

The key questions are what changed, why it changed, who authorized it and what evidence exists. These counts are an example, not a live feed.

## 6. Supervision setup checklist

- [ ] Inspect Activity and any active delegated tasks.
- [ ] Review scheduled tasks and their recurrence.
- [ ] Review connected plugins and available permissions.
- [ ] Configure human-only email sending and external communication.
- [ ] Require explicit authorization for GitHub writes.
- [ ] Restrict autonomous Work/Codex delegation.
- [ ] Review and restrict connected computers.
- [ ] Establish a daily activity ledger.
- [ ] Test pause/resume and task cancellation on a harmless task.
- [ ] Verify external changes against independent records.

## 7. Limitations as of December 15

| Capability | Assessment |
| --- | --- |
| Inspect delegated tasks and progress | Documented |
| Intervene in execution | Documented, subject to task and interface |
| Action-specific rules | Documented |
| Revoke local computer access | Documented |
| Inspect/edit every individual internal dot memory | Not supported as a granular memory interface |
| Export comprehensive machine-readable action audit log on Plus | Not established by documentation reviewed |
| Enforce arbitrary natural-language rules independently | Not guaranteed |
| Reverse every completed action | Not possible |
| Universal stop-all control | Not documented |

**Recommendation:** read-first, least-privilege access; explicit approvals for state changes; independently verifiable logs for important work; human control over irreversible external actions. No settings have been changed, no automation has been created and no actual dot configuration has been tested.

## References

Official resources from the December 15 assessment (product documentation can change):
- [Control your dot](https://learn.chatgpt.com/docs/dots/controls)
- [Tasks and memory](https://learn.chatgpt.com/docs/dots/tasks-and-memory)
- [Connect computers and apps](https://learn.chatgpt.com/docs/dots/computers-and-apps)
- [Getting started with your dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)
- [Dots privacy, security and safety FAQs](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)
- [Related Gmail connector security report](2026-12-03-chatgpt-gmail-connector-permissions-and-email-sending-security.md)

[Return to reports](README.md).
