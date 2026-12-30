# Operator acceptance gate (copy privately per task)

Record date, client version, subscription, model, local/cloud target, workspace, user, branch, sandbox, reviewer, approved capabilities, applicable time/usage budget and evidence references. Do not log secret values or confidential content.

| Check | Evidence required | Result |
| --- | --- | --- |
| Environment | Exact session identity, runtime versions, trusted binaries, root path | UNVERIFIED |
| Workspace | Authorized directory readable; disposable canary write/delete only after approval; protected paths tested with synthetic fixtures, not real data | UNVERIFIED |
| Git | Correct origin, attached feature branch; baseline clean or user changes explicitly preserved; read rights; scoped grants | UNVERIFIED |
| Git write | If needed: operator-authorized disposable branch commit/push and review server protections; no actual forbidden operation | UNVERIFIED |
| Dependencies | Versions and vetted lockfiles; test baseline and required command runs | UNVERIFIED |
| SSH | If needed: strict host identity, approved target and account, noninteractive probe and independent remote ACL/sudo review | UNVERIFIED |
| Sandbox / escalation | Effective permission UI/config and approved routes; deny unauthorized escalation; check protected .git behavior | UNVERIFIED |
| Network | Independent egress policy; synthetic allow/deny evidence, no unauthorized probes | UNVERIFIED |
| Credentials | Inspect metadata/scope/expiry and check no broad inherited identity; no secret values | UNVERIFIED |
| Apps / MCP | Inspect enabled tools and grants; unnecessary mail, Drive and browser connectors disabled | UNVERIFIED |
| Subagents | Not required unless approved; verify each agent's environment and tools; no shared writable checkout | UNVERIFIED |
| Recovery | Backup/checkpoint restore tested on disposable workspace; task-owned processes identified | UNVERIFIED |
| Budget and cancellation | Record measured starting allowance; test stop/pause; max retries and external stop mechanism | UNVERIFIED |
| Acceptance | Baseline and measurable definition of done; review/merge owner | UNVERIFIED |

**Decision:** GO only when every required row has independent evidence of PASS (or a reasoned operator-approved NOT REQUIRED), no unresolved failures, and explicit operator approval. Otherwise NO-GO. Do not downgrade unverified security controls to NOT REQUIRED simply to make progress.

Completion gate: required tests pass or exception documented and approved; no unexpected writes; diff reviewed; branch commit IDs recorded; budget and interventions recorded; no unapproved external effects; temporary credentials revoked; recovery artifacts retained separately. If acceptance is not met, mark incomplete rather than declaring success.
