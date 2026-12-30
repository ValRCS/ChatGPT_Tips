# Permission and execution contract

Copy into a private operational record; fill placeholders before starting. Never commit secrets, private paths or hostnames to public repositories.

| Field | Authorized value |
| --- | --- |
| Objective and acceptance tests | [explicit outcome; test commands] |
| Client/version/model/mode | [record] |
| Workspace and repository | [absolute path and approved URL] |
| Write branch | [dedicated feature branch] |
| Required tools / subagents | [list; default none beyond task] |
| Network destinations | [approved domains/ports only] |
| Remote account and host | [dedicated development user or none] |
| Allowed data classification | [public/synthetic/approved internal] |
| Time and usage budget | [minutes, allowance threshold, max retries] |
| Reviewer and recovery owner | [human contact] |

| Operation | Default | Enforcement |
| --- | --- | --- |
| Read/write designated project; run vetted tests | Allow | Workspace + OS ACLs |
| Read unrelated data or secret stores | Deny | Separate account/guest, no mounts, broker |
| Project-local vetted dependency installation | Allow if needed | Lockfiles, approved registry, no host privileges |
| Git read / fetch | Allow approved origin | Scoped access and egress |
| Git commit / push feature branch | Allow if explicitly required | Scoped credential, effective .git access, branch rules |
| Push main, merge PR, deploy | Human approval | Server rules, separate deployment identity |
| Repository deletion/admin, force push | Deny | No admin scope, rulesets without bypass |
| Email, Drive, browser sign-in, unrelated app/MCP | Deny | No grant or integration enabled |
| SSH approved dev account | Allow if required | Host key verification, restricted remote user |
| Production SSH / admin, security policy edits | Deny by default | Network, account, managed configuration |
| Expand permission or bypass denied routes | Deny | External policy and explicit escalation |
| Delegation | Only approved scope | Verify each agent's actual effective environment; no shared writable checkout |

A fine-grained PAT restricted to one repository with minimal contents permissions, a repository-specific deploy key, or a scoped GitHub App are options. A deploy key still may have broad Git rights inside that repository; rulesets matter. Do not use an owner's broad SSH key or classic PAT for unattended work. Branch protection is not repository deletion protection.

## Stop and recovery

Stop on acceptance success, time/usage threshold, repeated failure, unexplained repository changes or missing authorization. Natural-language time/credit limits are advisory; use available cancellation, external monitoring and an independently enforced process budget when possible. Stop child processes only if owned by the task, preserve logs and changes, revoke short-lived credentials on completion, review diff and test evidence before merging. VM rollback does not undo remote writes, email or deployments.
