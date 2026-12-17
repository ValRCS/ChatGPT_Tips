# How to use your ChatGPT Dot effectively

**Snapshot:** 17 December 2026 (Europe/Riga). **Scope:** A personal Dot in ChatGPT, with ChatGPT Plus as the reference plan. Desktop web is the starting point; app, plan, region, account rollout and workspace policy can change what you see. **Evidence:** Official product documentation checked on the snapshot date. The prompts and operating rules below are recommendations, not claims that every example was tested.

## 1. Pick the tool by the kind of work

| Use | Best fit | Example |
| --- | --- | --- |
| Regular ChatGPT | Think together now. Explore, compare, clarify and iterate without creating a standing task. | “Help me decide what counts as good evidence for this pilot.” |
| Dot | Give an outcome to an assistant that can carry context forward, check for changes and bring back results or decisions. | “Track this pilot through Friday. Flag any blocker that would prevent a five-minute demo.” |
| ChatGPT Work | Produce a bounded deliverable in a dedicated task you can open and steer. | “Build a slide deck from this outline and these three approved sources.” |
| Codex | Implement or debug a specific checkout, run tests and inspect the diff. | “Fix issue 42 on a feature branch, run the regression tests and leave a PR draft.” |

**Good default:** Think in Chat, implement in Work or Codex when needed, and use Dot to keep track of the outcome. Don’t move every question into Dot or start a separate task for every step. Ask for a separate, inspectable task when the work needs its own files, progress or review. [Tasks and memory](https://learn.chatgpt.com/docs/dots/tasks-and-memory)

## 2. First setup: start with one safe task

1. Open [chatgpt.com/dots](https://chatgpt.com/dots) in a desktop browser and check that you’re in the intended account and workspace. If you have access, start in the private Dot conversation. The current mobile app and desktop app are also documented; mobile web is not supported. If the Dot appears on web but not in an app, check the sign-in, workspace and app version before assuming a plan restriction. [Getting started](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)
2. Pick a low-risk task with a clear finish line, such as a weekly digest of one repository. Give it public links or one approved source first. Connect a plugin only when it unlocks work you actually want done. Review the selected account and permissions in **Plugins**. A connector may be able to access more than your task asks it to read. [Privacy and permissions](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)
3. Keep **where you talk**, **which apps hold the data**, and **which computer runs the work** separate. A supported Slack connection can be a conversation channel; it isn’t permission to post everywhere. A Dot email address, where offered, isn’t access to your existing inbox. Use the private ChatGPT conversation for source-sensitive work and approvals. Check the channel guide before relying on texting, voice or other optional channels. [Channels](https://learn.chatgpt.com/docs/dots/channels)
4. Give your Dot a few operating preferences. Use its own customization controls where available; do not assume regular ChatGPT custom instructions are the same thing. Start with “cite exact sources, keep routine updates quiet, and report verified outcomes and blockers.” Use separate, narrowly scoped approval rules for actions that change something. [Controls](https://learn.chatgpt.com/docs/dots/controls)

## 3. Write a brief the Dot can finish without you

Give the **outcome, source, permissions, deliverable and finish line**. Add the audience, time zone and what counts as verified whenever they matter. One paragraph beats a long procedural prompt if it settles the actual decisions.

> Use the linked repository and issue to prepare tomorrow’s project brief. Return five bullets: current state, change since last review, blocker, owner and next decision. Link the exact commits or comments. Read only; don’t post, commit or start a separate task. Tell me what you couldn’t verify. Send the brief in this private chat.

Useful phrases to add:

- **“Draft only.”** Specify the intended audience; don’t assume draft approval means permission to send. For important outbound messages, review recipients, attachments and text together.
- **“Use this source first.”** Give the URL, branch, document, date range or account. Ask Dot to say when it had to use a secondary source.
- **“This task only.”** Define the allowed write and target. “Commit these docs to main” is not approval for source changes, deployment or unrelated cleanup.
- **“Stop after X.”** State the budget, date or result that ends the work, and what to do if it cannot be verified.
- **“Report facts separately from proposals.”** A drafted response is not a sent message; a successful build is not a deployed service; a repository commit is not a verified runtime result.

## 4. Choose the right environment

| Situation | Ask the Dot to use | Check before you rely on it |
| --- | --- | --- |
| Public sources, hosted files, or a supported app action | Web sources or the connected app | Correct source, account, workspace and scope. |
| A site needs clicking or a signed-in browser | Its cloud browser, if the site works there | The cloud session has its own sign-ins. Use the private sign-in or takeover flow if offered; return control afterward. |
| Uncommitted files, a local-only system or an existing browser session | The connected computer and named workspace | It is online, the intended account and project are selected, and the required access is enabled. |
| Reproducible coding from an accessible repository | A dedicated Codex task and suitable local or cloud checkout | Branch/commit, environment, dependencies and tests. Do not assume it sees local changes. |

The Dot’s cloud computer can keep working when your device is off, but can’t substitute for files or sessions that only exist on an offline device. Don’t paste credentials, tokens, payment details or verification codes into the conversation. If an account handoff is needed, verify the site and account in the designated sign-in flow. [Computers and apps](https://learn.chatgpt.com/docs/dots/computers-and-apps) · [Cloud browser](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt)

## 5. Turn a watch into a useful notification

Use a one-time reminder for a known date. Use a recurring task for a changing condition. Use an app-event trigger only when the app and event are supported; otherwise choose a reasonable check interval. In all three cases ask for confirmation of what was actually saved.

> Every Friday at 08:00 Europe/Riga for six weeks, check these approved research sources for papers relevant to incremental validation and change-impact analysis. Deduplicate against the previous brief. Send at most five items in this private chat, with a source link and one reason each is worth reading. Skip empty weeks. Don’t add papers to a shared bibliography or contact anyone. Confirm the schedule and last run date.

For an event watch, name the exact trigger and evidence: “If this pull request gets a review requesting changes, send me the permalink and the requested change. Don’t reply or merge. Stop when it closes.” Ask Dot whether it saved an event trigger or a periodic check. For a deadline you can’t miss, confirm the next run in **Scheduled** and keep your own calendar entry if notification delivery is critical. [Tasks and memory](https://learn.chatgpt.com/docs/dots/tasks-and-memory) · [Scheduled tasks](https://learn.chatgpt.com/docs/automations)

## 6. Supervise work and approvals

- **Activity** is for current and completed work, dated progress and blockers. Find it from the Dot’s profile area where available. Open the original task for files, detailed context or delegated work. For a consequential result, verify it in the source service; Activity isn’t a substitute for the GitHub commit, merchant receipt or deployment log.
- **Scheduled** is for future runs. Check scope, next run, time zone, notification behavior and when to stop. Don’t assume a reminder mentioned in another chat is on your Dot’s schedule.
- **Custom instructions** set how the Dot should work. **Custom rules**, where available, constrain when it can take particular actions. Neither replaces app permissions or built-in safeguards.
- **Approvals:** Review the exact action, target, audience and any cost. A request to draft, research or compare is not a request to send, publish or buy. Saving a card or connecting an app does not authorize an action.
- **To stop work:** Pause the Dot for its current main task, stop any delegated Work/Codex job in its original task, and disable or delete the relevant schedule separately. If needed, disconnect the plugin or revoke device access. Verify each affected surface. Stopping doesn’t undo a write already made. [Controls](https://learn.chatgpt.com/docs/dots/controls)

**Suggested standing defaults:**

> Read only the sources relevant to the task. Bring decisions and blockers to my private Dot chat. Draft communications without sending. Don’t start a separate Work or Codex task or modify a repository unless I ask for that action. Ask before changing device settings or installing software. When you finish, give me the result link, how you verified it, and what remains open.

For more granular boundaries, see the [supervision policy and activity ledger](../configuration/2026-12-15-dots-supervision-policy-and-activity-ledger.md). Don’t copy private chat, student records, restricted corpora, personal schedules or credential material into a public repository. Keep durable notes in an approved location rather than relying on memory to reconstruct a decision. Turning off ChatGPT Memory stops future sharing of memory with a personal Dot; it does not erase what the Dot previously received. [Privacy FAQ](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)

## 7. Spend usage where it matters

On Plus, OpenAI documents a daily Dot work limit. If you reach it, the Help Center says you can still chat with your Dot, but it can’t start new tasks in other threads until reset. Work or Codex tasks started by Dot count toward those products’ limits; routing through Dot or using its cloud computer is not a workaround. There is no reliable conversion from a brief, a delegated job or a model name to a fixed number of remaining prompts. [Getting started and limits](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)

Ask for a current Dot balance in the private Dot chat, and use [Settings → Usage](https://chatgpt.com/settings/usage) for Work/Codex where shown. If a balance isn’t available, treat it as unknown, not zero. To reduce surprises, ask Dot to do one narrow read-only check directly; reserve a dedicated Work/Codex task for work that needs its environment, tests or separate review. Batch related requests around one deliverable instead of recreating the same context in several tasks. See the [December 17 usage report](../reports/2026-12-17-chatgpt-plus-shared-usage-and-subagent-control.md) for shared allowances and routing tradeoffs.

## 8. Copyable workflows

### Research and verify

> Find the official source for this claim and one relevant primary paper. Give exact section or figure references. Separate what the sources show from what we might infer. If the article is paywalled, report which part you actually read. No repository changes.

### Write to GitHub without scope creep

> In the named repository, read the root and workflow indexes. Add one dated Markdown guide using the repo conventions and update only those indexes. Use public-safe examples. Commit the documentation only if the diff is within scope. Reopen the result from GitHub and give me its commit SHA and link. If the branch changed or is protected, don’t overwrite anything; report the actual state.

### Follow through after a meeting

> Use this approved meeting note. Extract decisions, owners, dates and unresolved questions, with source references. Prepare a private summary and an unsent follow-up. Don’t post or assign tasks. If a named milestone slips, alert me only if it threatens Friday’s checkpoint; stop watching after Friday.

### Hand off a coding job deliberately

> Start a separate Codex task on the specified checkout and branch. Use the linked issue and acceptance tests. Don’t merge or deploy. Tell me which tests actually ran, which were skipped, and where I can review the patch. If the required checkout is offline, report that instead of using a different one.

## 9. When something goes wrong

| Symptom | First check |
| --- | --- |
| Dot can’t find a file or account | Provide a direct link or exact path, check permissions, and verify cloud versus local and personal versus work. |
| A site asks you to sign in again | Cloud and local browser sessions are distinct. Use the supported private handoff; don’t paste passwords into chat. |
| A schedule didn’t notify you | Inspect its enabled state, time zone, run status, notification settings and source access. A successful quiet run may have found nothing that met your criteria. |
| A result is vague | Ask for the exact artifact, source timestamp, what it changed and how it verified the change. |
| A write returned an uncertain result | Check the target service before retrying. Avoid duplicate sends, orders, edits or commits. |
| A task is taking too long | Ask what’s done, blocked and delegated. Narrow the scope or stop the task in the right place. |

**Start here:** Pick one real task this week, keep it read-only, state when the Dot should stop, and verify the outcome yourself. Expand access only when a specific workflow earns it.
