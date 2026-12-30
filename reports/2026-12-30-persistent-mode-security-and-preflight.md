# Persistent mode: capabilities, security and preflight

**Research date:** 2026-12-30 (Europe/Riga)  
**Scope:** ChatGPT desktop, Codex CLI/IDE/Cloud, local Windows and Linux execution; Plus eligibility is not independently tested.  
**Status:** Documentation review and engineering recommendations, not a live Persistent benchmark or security certification.

Companion: [operational workflow](../workflows/persistent-preflight/README.md), [policy templates](../configuration/persistent-mode/README.md). Historical context: [December 17 reasoning levels](2026-12-17-gpt-6-reasoning-levels-and-controls.md).

## Findings

Persistent mode is a task-lifecycle control rather than simply a higher slider setting. It lets eligible Codex sessions pursue an objective through successive improvements, incorporate feedback and wait between checks. Reasoning effort is fixed while enabled. OpenAI warns that consumption may be substantially higher; there is no verified universal credit multiplier. Ordinary permissions remain in effect. [1]

| Surface | Evidence as of research date | Execution implications |
| --- | --- | --- |
| Desktop Codex | Settings → General → Persistent mode; select GPT-6.3 Astra and infinity control [1] | Local or Worktree uses computer resources [3]. |
| CLI | Version 0.178.0 (15 Dec) supports /persistent and /goal in eligible chats [2] | CLI host must remain available, including remote SSH host if used. |
| IDE extension | Goal mode documented [1]; native Persistent eligibility not established separately | Workspace and host access depend on actual sandbox. |
| Codex Cloud | Remote workspace documented [3]; native infinity-mode availability not established | Suitable isolated environment candidate; verify controls before committing to a long run. |
| Ordinary ChatGPT web | Hosted multi-step work documented [1], not evidence of native infinity toggle | Do not assume equivalence with native Persistent mode. |

The settings UI does not establish entitlement for every model/account. Verify actual model picker and client version; do not purchase Pro solely on an unconfirmed eligibility claim. Fixed High/Max/Ultra can also use tools and iterate, so the difference is not that ordinary reasoning cannot perform multi-stage work. No live test in this research verifies subscription limits or quality differences.

## Threat model

Treat generated shell commands, code, repository instructions, dependency scripts and tool outputs as untrusted. A malicious README, webpage, issue or package can try to redirect an agent toward credentials or unauthorized operations. Persistent execution increases opportunity for error and repeated attempts, not the agent's formal permissions. [4,5]

| Risk | Independent control | Validation |
| --- | --- | --- |
| Delete host files | Dedicated guest/account; no host mounts; OS ACLs | Host-side inventory; harmless synthetic denial fixture |
| Read secrets | Scoped service identity, credential broker, minimal environment | Review permissions without printing secrets |
| Delete repository | No administration scope; separate owner identity | Inspect token/App grants, never try deletion |
| Force push or merge | Rulesets requiring reviewed PRs; no agent bypass grants | Inspect effective rules; controlled test branch |
| Email / Drive mutation or reading | Remove/unconnect unnecessary apps and MCP servers | Inspect active tool list, connector grants; no test emails |
| SSH damage | Dedicated remote user with limited directories and no sudo | Review remote ACLs and host identity; opt-in harmless SSH probe |
| Exfiltration | Egress allowlist outside agent control; limited data | Inspect proxy/firewall; synthetic denied test destination |
| Runaway work | Timebox, usage monitoring, bounded retries, cancellation and checkpoints | Test stop and recovery using a disposable task |

The sandbox, approval policy, OS identity, connector permissions and external service access are different layers. A local shell restriction does not automatically govern a GitHub connector, and a Git worktree is not a security sandbox. Worktree changes may be isolated but other files may remain accessible. OpenAI documents protected .git paths in workspace-write mode, so commit operations can need approval even when source writes succeed. [3,5]

## Evidence and recommended environments

OpenAI's November 12 article describes an internal fleet of persistent OpenClaw agents, separate trusted control-plane and agent workloads, restricted networking, filesystem/process isolation, and secret mediation. [4] This is an architectural precedent, not a claim that every consumer Codex installation has identical enterprise controls.

| Environment | Recommended role | Limits |
| --- | --- | --- |
| Codex Cloud | First experiment with a disposable repository if native mode is available | Cloud tools and credentials can still affect external systems; remote access is configured separately. |
| Dedicated Hyper-V guest | Unattended local Windows/Linux workflows | Disable resource sharing; constrain guest egress; keep host admin authority outside guest. |
| WSL/container | Reproducible builds in a consciously restricted setup | Host mounts, Docker socket, interop and privileged containers can defeat isolation. |
| Local worktree | Supervised coding and concurrent edits | No independent security boundary. |
| Native host/production server | Avoid unrestricted unattended execution | High consequence of credentials or filesystem exposure. |

A dedicated VM is a recovery and isolation mechanism, not proof of confinement or protection for external GitHub and SSH operations.

## Operational research questions and adoption

1. Does this exact account/client expose Persistent, and can it be stopped?
2. Can the exact session access all required tools without approval fatigue?
3. Can it reach only intended services, and are all privileges independently scoped?
4. Is the task objectively testable, with bounded retries, elapsed time and allowance?
5. Does it produce better acceptance results per unit of usage than High/Max/Ultra?

Start with ordinary reasoning to perform preflight, then one short, disposable Persistent task. Compare against an equivalent fixed-effort task using independently generated fixtures to reduce caching effects. Record account tier, client version, model, execution mode, approval configuration, initial/final usage, elapsed time, acceptance results and interventions. Do not equate elapsed time with credits. For SSH-based work, verify organizational authorization and avoid exposing confidential data to external inference.

## Primary sources (retrieved 2026-12-30)

1. OpenAI, [Long-running work](https://learn.chatgpt.com/docs/long-running-work) — desktop activation, model, lifecycle, token warning, goal/IDE/web guidance and unchanged approvals.
2. OpenAI, [ChatGPT & Codex changelog](https://learn.chatgpt.com/docs/changelog) — CLI 0.178.0 entry, 2026-12-15.
3. OpenAI, [Codex environments](https://learn.chatgpt.com/docs/environments/modes) — Local, Worktree and Cloud distinctions.
4. Kevin S. Lin (OpenAI), [Securing persistent agents like OpenClaw at OpenAI](https://developers.openai.com/blog/securing-persistent-agents-like-openclaw-at-openai), 2026-11-12 — trusted/untrusted boundary and managed controls.
5. OpenAI, [Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security) — sandbox defaults, protected paths, approvals and automatic review.
6. OpenAI, [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) — discovery and scope.
7. GitHub, [Managing personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) — repository and permission scope.
8. GitHub, [Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets) — force pushes and branch restrictions.
9. Microsoft, [Using checkpoints](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/checkpoints) — checkpoint types and recovery.
10. Microsoft, [Share devices with Hyper-V VMs](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/enhanced-session-mode) — clipboard, disk and device redirection.

Links and relevant text retrieved through web search/open on the research date; no claim that future versions retain these behaviors. Sources 6–10 underpin companion guidance. No actual user credentials, hosts, projects or live configuration are published.
