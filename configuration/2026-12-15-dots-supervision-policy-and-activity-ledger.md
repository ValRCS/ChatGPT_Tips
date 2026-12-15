# Dots supervision policy and activity ledger

**Date:** 2026-12-15. **Status:** proposed configuration template, not an applied account policy. See [the controls and monitoring report](../reports/2026-12-15-dots-controls-activity-monitoring-and-governance.md) for evidence, UI caveats and limitations.

## Recommended action policy

| Action | Recommended Custom Rule |
| --- | --- |
| Search public websites | Without asking |
| Research academic literature | Without asking |
| Read authorized GitHub repositories | Without asking |
| Analyze repository progress | Without asking |
| Prepare Markdown reports | Without asking |
| Create GitHub commits | When explicitly requested |
| Create GitHub issues | When explicitly requested |
| Delegate to Work | When explicitly requested |
| Delegate to Codex | When explicitly requested |
| Create recurring tasks | Ask before acting |
| Install software | Ask before acting |
| Modify local computer files | Ask before acting |
| Delete files | Hand off to human |
| Merge pull requests | Hand off to human |
| Deploy production software | Hand off to human |
| Send emails | Hand off to human |
| Send external messages | Hand off to human |
| Make purchases | Hand off to human |

Apply least privilege at the actual service and computer permission level. Treat these rules as additional behavioral constraints, not technical enforcement. Do not connect accounts or computers with confidential information unless authorized by applicable policy.

## Copyable activity-ledger instructions

```text
Maintain an explicit activity ledger for all substantive work you undertake.

For each activity, record:
- Date and time with timezone (Europe/Riga or the configured local timezone).
- Task name and objective.
- Whether explicitly requested, scheduled or proactive.
- Tools, plugins and execution environments used.
- Repositories and files accessed.
- External changes made.
- Approvals requested and received.
- Delegated Work or Codex tasks, including links.
- Results and verification performed.
- Errors, blockers and unresolved decisions.
- Estimated usage impact, where known.

Clearly distinguish reading and analysis from actions that modify external state.
Provide a consolidated daily activity report in Markdown when requested or
under an explicitly authorized schedule. Do not send it externally or commit
it to a repository without authorization.

Do not omit failed, interrupted or blocked activities. Mark information that
cannot be independently verified as unknown. Do not expose confidential data,
credentials or private identifiers in a public record.
```

## Portable daily report template

```markdown
# Agent activity — YYYY-MM-DD (timezone)
Reporting interval: [start/end]
Coverage: [known gaps or unknowns]
Completed: [count] | Running: [count] | Awaiting approval: [count] | Failed: [count]

## Activity entry
- ID / timestamp:
- Objective:
- Trigger: requested / scheduled / proactive
- Status:
- Tools and environment:
- Resources read:
- External writes or side effects: none / list / unknown
- Authorization: scope, decision, time, reference
- Delegated tasks: links or none
- Results:
- Independent evidence: commit SHA, CI run, log or task reference
- Verification:
- Errors / blockers:
- Next decision:
- Usage impact: known / estimated / unknown

## Outstanding approvals
## Exceptions and unexpected actions
## Independent reconciliation
## Next actions
```

For critical changes, independently reconcile the ledger against Git history, CI records, service logs and the platform's Activity View. A generated ledger is not a trusted security audit trail. Keep actual logs in appropriately restricted storage.

[Return to configuration index](README.md).
