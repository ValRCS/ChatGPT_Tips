# ChatGPT Plus: Last-used model as an implicit default

**Date:** 2026-12-29 (Europe/Riga)  
**Surface:** ChatGPT web (chatgpt.com), unified Chat/Work UI  
**Plan:** Plus  
**Evidence:** First-hand user observation; not an independently replicated or controlled experiment.

## Observed behavior

1. After using GPT-6.1 Terra at High reasoning in several conversations, newly opened web chats started with Terra High selected.
2. After changing to GPT-6.2 Sol at Medium reasoning and using it in a conversation, a subsequent new web chat started with Sol Medium.
3. No explicit account-wide default-model control was needed.

**Working interpretation:** On this account and web UI, the last-used model **and reasoning level** appear to act as the implicit starting preference for new conversations, even when the previous model was used in a different chat.

This qualifies the earlier conclusion that the lack of a documented global default necessarily requires reselecting the model for every new chat. At least on the tested web UI, manual selection may persist across conversations. It does not establish how the preference is stored or whether all users, devices, browsers, and projects behave identically.

## Settings and practical recommendation

- For a general-purpose default, select GPT-6.2 Sol explicitly and set reasoning to Medium, then use it and check the picker in a new chat.
- The model picker option called Default is a model/reasoning selection mode, not necessarily a user-configurable startup preference.
- Available reasoning levels in Settings → General affect choices shown in the picker; they do not explicitly set a startup level.
- Automatic Higher Intelligence is enabled in the observed setup; it can escalate work to higher reasoning. Sol Medium consumes the shared ChatGPT/Codex allowance.
- Persistent mode was disabled; that control enables longer-running work, not preference persistence.

Last-used behavior is a passable workaround, but poorly discoverable. It may also overwrite the preferred starting model after a one-off expensive task. An explicit stable default, separate from the most recent selection, would provide better cost control and usability.

## Follow-up verification (pending)

Perform the following without submitting a message where possible; actual model execution is only necessary for a separate test of whether sending a message is required to save the preference.

| Test | Expected if preference persists | Status |
| --- | --- | --- |
| New web chat after using Terra High | Terra High | Observed |
| New web chat after using Sol Medium | Sol Medium | Observed |
| Refresh or close and reopen browser | Sol Medium | Pending |
| New chat in another browser or web session | Sol Medium | Pending |
| Restart Android and open a new chat | Sol Medium | Pending |
| Open a new chat in Windows desktop app | Sol Medium | Pending |
| Choose a different model in one client and check a new chat in another | Latest model/effort if account-wide | Pending |
| Verify behavior in project chats versus ordinary chats | Record any differences | Pending |

Record timestamp, app version, account/workspace, whether a prompt was sent, and starting model/effort. These tests are needed to distinguish account-wide synchronization from client-, session-, or project-local persistence.

## Documentation context

Official documentation describes Instant as the initial default of the unified experience and manual model/effort selection. It does not establish a guaranteed user-configurable cross-device startup preference on Plus. The empirical web observation above is compatible with a last-used preference overriding the initial product default.

References consulted on 2026-12-29:

- [Choosing a model in ChatGPT](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt)
- [Bringing Chat and Work together in ChatGPT](https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt)
- [Long-running work / Persistent mode](https://learn.chatgpt.com/docs/long-running-work)
- [Model and reasoning task matrices](../reports/2026-12-23-plus-model-and-reasoning-task-matrices.md)
- [Automatic model routing](../reports/2026-12-23-automatic-model-routing-chatgpt-and-codex.md)

**Conclusion:** Last-used model and effort persistence appears to work on the web as of December 29. Cross-device behavior remains unverified, and a stable explicit global default is still not established.
