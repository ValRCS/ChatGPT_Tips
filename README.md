# ChatGPT Tips

General tips, workflows and research on ChatGPT, Work, Codex, Dots and related AI tools.

This repository is a public, version-controlled knowledge base for experienced AI users. Product capabilities and usage limits change; dated reports describe their research date, not guaranteed current behavior.

## Repository taxonomy

| Directory | Scope |
| --- | --- |
| [reports/](reports/) | Dated capability research, release snapshots and evidence-based product assessments. |
| [workflows/](workflows/) | Reusable operational playbooks for Chat, Work, Codex and other AI-assisted activities. |
| [experiments/](experiments/) | Hands-on evaluations, reproducible benchmarks and observed behavior. |
| [configuration/](configuration/) | Reusable instruction templates, permission policies and environment configuration. |
| [troubleshooting/](troubleshooting/) | Specific symptoms, diagnostic procedures, root causes and verified remedies. |
| [comparisons/](comparisons/) | Cross-product, cross-model and cross-platform comparative analyses. |

## Chronological index

| Date | Document | Category |
| --- | --- | --- |
| 2026-12-30 | [Persistent mode: security and preflight](reports/2026-12-30-persistent-mode-security-and-preflight.md) · [Scripts and workflow](workflows/persistent-preflight/) · [Policy templates](configuration/persistent-mode/) | Report / Workflow / Configuration |
| 2026-12-29 | [Restore the Codex desktop Projects sidebar](troubleshooting/2026-12-29-codex-desktop-projects-sidebar-toggle.md) | Troubleshooting |
| 2026-12-29 | [ChatGPT Plus: Last-used model as an implicit default](experiments/2026-12-29-last-used-model-default-persistence.md) | Experiment |
| 2026-12-23 | [Automatic Model Routing for ChatGPT and Codex](reports/2026-12-23-automatic-model-routing-chatgpt-and-codex.md) | Report |
| 2026-12-23 | [ChatGPT Plus: Model and Reasoning Task Matrices](reports/2026-12-23-plus-model-and-reasoning-task-matrices.md) | Report |
| 2026-12-23 | [ChatGPT Instant: Reliability and Source Grounding](reports/2026-12-23-instant-reliability-and-source-grounding.md) · [Evidence-first instructions](configuration/2026-12-23-evidence-first-instructions.md) | Report / Configuration |
| 2026-12-22 | [ChatGPT Plus Usage Analytics: Untitled Conversations](reports/2026-12-22-usage-analytics-untitled-conversations.md) | Report |
| 2026-12-20 | [Repository Discovery and Execution Transparency in ChatGPT](reports/2026-12-20-repository-discovery-and-execution-transparency.md) | Report |
| 2026-12-20 | [GitHub Commits: Model Reasoning and Tool Access](reports/2026-12-20-github-commits-model-reasoning-and-tool-access.md) | Report |
| 2026-12-18 | [ChatGPT Dot and Persistent AI Agents: Architecture, Alternatives and Operational Control](reports/2026-12-18-dots-persistent-agents-architecture-and-alternatives.md) | Report |
| 2026-12-17 | [ChatGPT Plus: Image Generation and Editing Allowance](reports/2026-12-17-chatgpt-plus-image-generation-and-editing-allowance.md) | Report |
| 2026-12-17 | [ChatGPT Plus: Instant-first and Approval-based Model Escalation](reports/2026-12-17-instant-first-approval-based-escalation.md) | Report |
| 2026-12-17 | [Resource-aware Model Escalation Policy v1.1](configuration/2026-12-17-resource-aware-model-escalation-policy.md) | Configuration |
| 2026-12-17 | [GPT-6 Reasoning Levels and Controls: Instant, Max, Ultra and Persistent](reports/2026-12-17-gpt-6-reasoning-levels-and-controls.md) | Report |
| 2026-12-17 | [How to use your ChatGPT Dot effectively](workflows/2026-12-17-use-chatgpt-dot-effectively.md) | Workflow |
| 2026-12-17 | [ChatGPT Plus: Interpreting Message Estimates and Astra 6.3 vs Sol 6.2](reports/2026-12-17-plus-message-estimates-astra-6-3-vs-sol-6-2.md) | Report |
| 2026-12-17 | [ChatGPT Plus: Shared Usage, Model Selection and Subagent Control](reports/2026-12-17-chatgpt-plus-shared-usage-and-subagent-control.md) | Report |
| 2026-12-15 | [Dots: Controls, Activity Monitoring and Governance](reports/2026-12-15-dots-controls-activity-monitoring-and-governance.md) | Report |
| 2026-12-15 | [Dots supervision policy and activity ledger](configuration/2026-12-15-dots-supervision-policy-and-activity-ledger.md) | Configuration |
| 2026-12-15 | [Dots on December 15, 2026: Ecosystem, Persistent Coordination and GitHub-backed Memory](reports/2026-12-15-dots-ecosystem-and-persistent-agent-workflows.md) · [Interactive visuals](reports/2026-12-15-dots-ecosystem-and-persistent-agent-workflows.html) | Report |
| 2026-12-03 | [Agentic image processing and binary publishing: capability test and roadmap](experiments/2026-12-03-agentic-image-processing-and-binary-publishing.md) | Experiment |
| 2026-12-03 | [Android: publish ChatGPT images to GitHub through Google Drive](workflows/2026-12-03-android-chatgpt-images-google-drive-github.md) | Workflow |
| 2026-12-03 | [ChatGPT Gmail Connector Security: Permissions, Drafts and Human-Only Email Sending](reports/2026-12-03-chatgpt-gmail-connector-permissions-and-email-sending-security.md) | Report |
| 2026-12-03 | [ChatGPT Dots on Plus: Capabilities, Agent Orchestration and Advanced Workflows](reports/2026-12-03-chatgpt-dots-plus-capabilities-and-agent-orchestration.md) | Report |
| 2026-09-02 | [Concurrent web chat workflow](workflows/2026-09-02_chatgpt-web-ui-concurrent-chat-workflow.md) | workflows |
| 2026-09-02 | [Programming workflow and model routing](workflows/2026-09-02-1954-EEST-chatgpt-programming-workflow-model-routing.md) | workflows |
| 2026-09-01 | [Codex VS Code and desktop project/chat synchronization](reports/2026-09-01-1420-EEST-codex-vscode-desktop-project-chat-sync-status.md) | reports |
| 2026-09-01 | [Plus usage optimization and model routing](workflows/2026-09-01-chatgpt-plus-usage-optimization-model-effort-and-tool-routing.md) | workflows |
| 2026-09-01 | [ChatGPT Work capabilities and access modes](reports/2026-09-01-chatgpt-work-plus-capabilities-and-access-modes.md) | reports |

## Writing and maintenance conventions

- Use `YYYY-MM-DD-short-descriptive-title.md` for dated entries; include a local time and timezone when it matters. Preserve existing filenames when migrating historical material.
- State the observation or research date, product surface, plan, scope, evidence, limitations and source URLs.
- Clearly separate documented capabilities, direct observations, hypotheses and recommendations.
- For experiments, record setup, versions, procedure, expected and actual results, and reproducibility constraints.
- Use GitHub-compatible Markdown, relative internal links and Mermaid where helpful. Keep one canonical copy of a document; cross-link rather than duplicate.
- Preserve historical reports; add dated follow-ups or clearly labeled corrections instead of silently treating old claims as current.
- Do not publish private project details, credentials, personal schedules, restricted data or confidential paths. Use synthetic or generalized examples.
- Choose a category by the primary purpose of the document; update the directory README and root index when adding a dated entry.

## License

[MIT](LICENSE).
