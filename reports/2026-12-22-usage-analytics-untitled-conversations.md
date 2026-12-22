# ChatGPT Plus Usage Analytics: Untitled Conversations

**Observed:** 2026-12-22 (Europe/Riga)  
**Surface:** ChatGPT Web, Plus, Settings → Usage → Analytics  
**Evidence:** User observation, public community reports and OpenAI Help Center guidance. No access to account-level usage records.

## Observation

Most entries in the user's Top chats view, including the five highest-usage entries, appear as “Untitled” even though conversations have titles in the sidebar and projects. This prevents reliable identification of expensive conversations. The observation does not establish that the entries correspond to active tasks or that usage was counted incorrectly.

## Corroboration

- [Untitled chats, what are they?](https://community.openai.com/t/untitled-chats-what-are-they/1429033) includes a December 11 Support response acknowledging web Analytics entries. Support says listed entries do not continue consuming allowance merely by remaining listed.
- [Unpredictable usage consumption](https://community.openai.com/t/chatgpt-plus-unpredictable-usage-consumption-high-reasoning-and-lack-of-user-control/1428157) reports five untitled top conversations. The reporter's figures are third-party observations and cannot be independently audited here.
- [Support for ChatGPT and Codex usage on personal plans](https://help.openai.com/en/articles/20001730-support-for-chatgpt-and-codex-usage-on-personal-plans) states that Support cannot explain individual task consumption or verify whether a task used more than it should have.

Support acknowledgement establishes the symptom in those reports. No backend root cause or repair date was established by the sources reviewed.

## Possible causes

Title metadata synchronization, stale snapshots, unavailable conversations, or task records without a user-facing chat are plausible hypotheses. Project or Chat/Work integration issues are also possible. None is confirmed for this account.

## Practical checks

1. Expand an entry and check whether an Open chat link is available.
2. Compare the same view in Desktop if available. A different result can help narrow the issue.
3. Record the date, model, reasoning level and displayed usage alongside screenshots. Check again later for changes.
4. Report the discrepancy through [OpenAI Help](https://help.openai.com/), keeping private conversation links and account identifiers out of public posts.

## Product improvements

Each usage entry should expose a stable identifier, title and direct link when available, plus project, timestamp, model and reasoning effort. Where a title cannot be resolved, explain the entry type and provide a safe way to identify it. Exportable usage records and attribution of automatic escalation would improve independent analysis.

## Measurement limitations

Top chats can show lifetime usage for recent chats according to the Support response. Cumulative percentages should not be interpreted as consumption within one five-hour window. The [shared usage guide](https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt) explains that higher reasoning can consume shared allowance and that percentage balances do not translate into a fixed number of tasks.

For comparisons with API benchmarks, record before/after balances and reset times, avoid concurrent tasks during the observation, and treat differences as approximate. This does not yield exact per-message token counts or costs.
