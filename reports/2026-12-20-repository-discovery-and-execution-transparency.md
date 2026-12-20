# Repository Discovery and Execution Transparency in ChatGPT

**Date:** 2026-12-20 (Europe/Riga)  
**Scope:** ChatGPT projects using the GitHub connector.  
**Evidence:** User observation and visible tool calls from the preceding commit. Product internals and allowance costs remain unverified.

## Why repository discovery recurs

A canonical URL in project instructions should be used directly. A search across repositories adds little when the target is already explicit. Several other operations can still be useful.

| Operation | Purpose |
| --- | --- |
| Resolve the specified repository | Confirm connector access or obtain an identifier if required. |
| Read branch HEAD | Establish the parent for a commit and detect concurrent changes. |
| Read affected files | Preserve existing content and obtain current blob SHAs if needed. |
| Inspect relevant directories | Follow existing conventions where the target path is unclear. |
| Search all repositories | Reserve for an unspecified or inaccessible target. |

Possible explanations for apparent rediscovery include incomplete context reaching a tool-execution step, generic planning language, or a connector requiring repository metadata. The visible record alone cannot determine which internal mechanism occurred. Project memory and instructions do not guarantee that every execution component receives identical context.

## Progress messages and reasoning

Displayed progress messages may be assistant commentary, tool activity labels or reasoning summaries. OpenAI distinguishes internal reasoning tokens from summaries. A summary is not a verbatim transcript of internal reasoning. A message such as “looking for the repository” does not establish that a repository search was actually performed. Inspect available tool calls to establish what happened.

## Audit of the preceding commit

The visible execution for [commit 1d8562b](https://github.com/ValRCS/ChatGPT_Tips/commit/1d8562bf174a9dc0e51c02461cb564e7451d876a) used 16 GitHub connector calls, counting each nested call separately.

| Operation | Calls |
| --- | ---: |
| Root listing | 1 |
| Initial README and directory inspection | 4 |
| Reports index and related report reads | 2 |
| Branch HEAD lookup | 1 |
| Repeated README and reports index reads | 2 |
| Tree creation, commit creation and branch update | 3 |
| Verification of three files at the commit | 3 |
| Total | 16 |

The prior discussion stated 15 calls. The visible record supports 16. Two pre-commit reads duplicated information already retrieved. The workflow and configuration directory listings were unnecessary for the final report placement. No account-wide repository search was observed.

A proposed nine-call sequence for this case is one branch lookup, two index reads, three Git write operations and three verification reads. A connector supporting a suitable combined read or verification could reduce the count further. This is a proposed sequence, not a measured usage saving. Tool calls differ in cost and latency.

## Reusable project instruction

> Use the canonical repository URL in project instructions directly. Search for repositories only if the target is unspecified or inaccessible. Inspect the files needed for the requested change and reuse retrieved content during the operation. Check branch state before writing and handle concurrent changes safely. Prefer an atomic commit for related files when supported. Verify committed contents and report the SHA. Describe observable actions accurately. Request a higher reasoning level only when needed and respect the user's escalation preferences.

Instructions can guide behavior but cannot enforce model routing or tool availability.

## Measurement

For future benchmark runs, record tool names, calls and arguments where visible, repeated reads, elapsed time, model selection, escalation, commit result and observable allowance change. Treat internal reasoning tokens, caching, context retrieval and exact cost as unknown unless exposed by the product. Compare equivalent tasks across runs and avoid treating call counts as token or allowance measurements.

## References

- [OpenAI reasoning guide](https://developers.openai.com/api/docs/guides/reasoning) explains reasoning summaries in the API.
- [GitHub Git database API](https://docs.github.com/en/rest/git) documents trees, commits and references.
- [Prior model and tool-access assessment](2026-12-20-github-commits-model-reasoning-and-tool-access.md)
