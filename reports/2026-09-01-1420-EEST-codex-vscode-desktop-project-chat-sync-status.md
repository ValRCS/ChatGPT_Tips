# Codex VS Code ↔ Desktop project-chat synchronization status

**Research timestamp:** 2026-09-01 14:20 EEST (UTC+03:00)  
**Scope:** ChatGPT desktop app / Codex on Windows, Codex VS Code extension, local Git repositories, historical chat discovery, and assignment of chats to local projects.

## Executive summary

As of September 1, 2026, the practical behavior is more capable than it was earlier in the year, but it is still not fully reliable.

The key conclusions are:

- Codex is now integrated into the unified **ChatGPT desktop app** on Windows and macOS. The Codex view retains local projects, repository-aware work, and task/chat history.
- A local Codex project is folder-based. For independent repositories, one project per Git repository remains the cleanest organizational model.
- In real use, creating a Desktop project for an existing repository can cause historical Codex VS Code-extension conversations whose working directory matches that repository to become associated with the project. This was observed directly in our workflow on July 29, 2026: most or all older VS Code Codex chats for a repository became grouped under the newly created Desktop project automatically.
- That automatic association is **not guaranteed**. The exact failure mode where a VS Code-created chat is visible under **Recents**, has the correct repository `cwd`, can be opened normally, but is not grouped under the matching Desktop project is still an **open OpenAI Codex bug** (#37465).
- Restarting VS Code or the Desktop app can clear a stale UI/catalog state, but it should **not be treated as a synchronization mechanism**. A confirmed reproduction of the same class of problem reports that reopening the project, changing filters, performing a full Desktop restart, and even rebuilding a local catalog did not restore project association.
- Recent Windows reports also show that the Desktop sidebar/index can lose visibility of conversations while the underlying JSONL sessions still remain on disk. Therefore a missing sidebar entry does not necessarily mean that the conversation itself has been deleted.
- The official September 1 changelog includes Codex CLI 0.152.0, including a fix for restoring a resumed thread's saved working directory, but it does **not** document a fix for VS Code-created threads being assigned to the correct Desktop project.

The most accurate model today is therefore:

> **Codex surfaces share enough local session metadata for cross-surface discovery and sometimes automatic repository/project grouping, but the Desktop project's sidebar/catalog is still a distinct indexing/association layer and can become stale or fail to reconcile a valid thread with its matching project.**

---

## 1. Product state as of September 1, 2026

### Codex is part of the ChatGPT desktop app

OpenAI's July 9, 2026 desktop release (`26.707`) merged Codex into the ChatGPT desktop app on both Windows and macOS. Existing Codex app users could update while retaining projects, settings, and workflows.

This means that references to "Codex Desktop" in older discussions now effectively mean the **Codex view / Codex local-project workflow inside the ChatGPT desktop application**.

### Local projects are still the organizing unit for repository work

OpenAI's July 23 multi-folder project update (`26.715`) made local projects capable of containing multiple related folders. A project has a **primary folder**; new chats, Git operations, and automatic discovery of `AGENTS.md`, skills, and `config.toml` use that primary folder. Secondary folders remain available for reading, editing, and search.

For unrelated repositories, this does not change the recommended organization: use **one local project per Git repository**. Multi-folder projects are better suited to tightly coupled repositories or repository-plus-related-folder arrangements.

### The VS Code extension remains project/workspace oriented

Current IDE documentation tells users to open a project and start a Codex chat from that codebase. In practice, the working directory recorded for the session is important because the Desktop app uses repository/folder information when discovering or displaying local threads.

For deterministic project matching, open the actual repository root in VS Code rather than a broad parent folder containing many repositories.

---

## 2. What we observed in July and how it should now be interpreted

On July 29, 2026, after creating a new Codex Desktop project and attaching the folder for an existing Git repository, historical chats created in the Codex VS Code extension were automatically grouped into the corresponding Desktop project.

That observation is important because it demonstrates that automatic reconciliation **does exist** in at least some normal configurations. It would be incorrect to describe VS Code and Desktop history as completely separate silos.

However, one newest VS Code conversation was not initially visible under the project. Current evidence suggests that this should not automatically be interpreted as "the newest chat has not synced yet." There are at least three possible states:

1. **Normal catalog delay / stale UI** — the thread exists and Desktop has not refreshed its local task list yet.
2. **Thread is discoverable but ungrouped** — it appears under Recents/search and Desktop knows its repository, but project association failed.
3. **Sidebar/index visibility failure** — the local session exists on disk but is absent from the Desktop UI or project list.

The second state is now explicitly documented by an open upstream bug.

---

## 3. Current upstream evidence

### Issue #37465 — exact VS Code → Desktop project-association failure

**Status on 2026-09-01: OPEN**  
**Opened:** 2026-08-07  
**Title:** `VS Code Codex threads appear in Recents but are not associated with the matching Codex App project`

The report describes the exact workflow relevant here:

- a conversation is created in the Codex VS Code extension;
- its `cwd` points to a local Git repository;
- the same repository is registered as a Desktop project;
- the conversation appears under **Recents** and opens normally;
- Desktop displays the correct associated repository/folder;
- nevertheless, the conversation does not appear under that repository's project in the Projects sidebar;
- a new conversation created directly from Desktop for the same repository is grouped correctly.

The reporter also confirmed that the affected thread was present in local Codex persistence (`~/.codex/sessions`, SQLite state, and the session index). This strongly suggests a **project grouping/catalog problem rather than missing conversation data**.

An August 17 commenter reproduced the same broader class of behavior on Linux with CLI-created threads. In that reproduction, opening the project, using the chronological filter, fully restarting Desktop, and rebuilding the local thread catalog did not repair the project association. New Desktop-created chats associated correctly.

**Interpretation:** Desktop can discover a valid local thread without successfully attaching it to the saved Desktop project that refers to the same repository.

### Issue #36304 — cross-surface continuity is still not a finished contract

**Status on 2026-09-01: OPEN**  
**Opened:** 2026-07-31  
**Title:** `Feature request: sync local Codex CLI conversations with the matching Codex App project`

This request asks OpenAI for explicit cross-surface behavior: show CLI conversations under matching local projects, make them resumable from Desktop, show source/repository/branch metadata, and allow clean handoff.

Although this issue is about CLI rather than VS Code specifically, it demonstrates that **repository-matched cross-surface task/project continuity is still an evolving product capability rather than a documented guarantee**.

### Issue #40935 — Desktop project identity can differ from App Server project identity

**Status on 2026-09-01: OPEN**  
**Opened:** 2026-08-26

A custom client can create a thread through the same App Server used by Desktop and supply a valid `projectId`; the thread is visible in Desktop but appears under **Recents**, while Desktop reports its project ID as null. Restarting Desktop did not correct the grouping.

This issue is useful architecturally because it suggests that **Desktop's saved-project/sidebar catalog and the App Server's project/thread metadata are not yet one fully unified identity system**.

That helps explain why correct repository metadata is not always sufficient to make a thread appear under the expected Desktop project.

### Issue #40779 — Windows UI can lose conversations while JSONL sessions remain

**Status on 2026-09-01: OPEN**  
**Updated:** 2026-09-01

This Windows-specific report describes conversations disappearing from the Desktop sidebar/history even though their JSONL session files still exist under `%USERPROFILE%\.codex\sessions`.

The report asks OpenAI for a first-party **Recover conversations / Rebuild conversation index / Rescan local sessions** function. As of this research date, that request remains open.

**Operational consequence:** do not equate "not visible in the sidebar" with "conversation deleted." Preserve the local `.codex` state before undertaking recovery or reinstall steps.

---

## 4. What the September 1 release does — and does not — change

OpenAI's official changelog lists **Codex CLI 0.152.0** for September 1, 2026.

One relevant bug fix says that resumed threads restore their saved working directory when no working directory is supplied, and client metadata updates preserve filesystem permissions. That improves session continuity around `cwd`.

However, the September 1 release notes do **not** list a fix for:

- VS Code-created threads appearing only under Recents;
- automatic reassignment of an existing VS Code thread to a matching Desktop project;
- Desktop project/sidebar reindexing;
- moving an existing thread between saved Desktop projects.

Issue #37465 is also still open. Therefore there is no basis today for treating this problem as resolved by the latest release.

---

## 5. Corrected interpretation of the earlier restart advice

The July recommendation to reload VS Code and restart Codex Desktop was reasonable as a first diagnostic step, but it was too optimistic to describe this as "syncing."

### A restart can help when

- the Desktop task list is stale;
- a just-finished VS Code chat has not yet appeared in Recents;
- the extension or Desktop app has not refreshed its local catalog after a thread update;
- a transient process or file watcher state is stale.

### A restart does not guarantee

- assigning an existing thread to a matching Desktop project;
- reconciling two different project identity/catalog layers;
- rebuilding missing Desktop sidebar metadata;
- restoring all sessions that still exist on disk.

The best practical rule is:

> **Try one non-destructive refresh/restart cycle. If the chat is visible under Recents but still not under the matching project, stop treating the problem as a refresh issue and regard it as a project-association defect.**

Repeated restarts are unlikely to add value in that state.

---

## 6. Recommended workflow going forward

### Step 1 — make repository identity deterministic in VS Code

For each independent Git repository:

- open the **repository root** directly in VS Code;
- avoid starting Codex chats from a generic parent such as `C:\Users\<user>\GitHub`;
- avoid unnecessary multi-root workspaces when the task belongs to one repository;
- be consistent about Windows path vs WSL path for the same repository.

This gives the session an unambiguous `cwd` that can match the Desktop project's folder.

### Step 2 — create the corresponding Desktop local project

Create/open a local project for the same repository root in the ChatGPT desktop app's Codex view.

For independent repositories, use one project per repository. Use a multi-folder project only when the folders genuinely belong to one working context.

### Step 3 — let Desktop perform its normal discovery first

After the project exists:

1. inspect the project's chat/task list;
2. inspect **Recents**;
3. use chat/task search if needed;
4. open a historical VS Code chat from Recents and verify which repository/folder Desktop displays.

If historical chats automatically move/group under the project, that is the preferred outcome and requires no manual intervention.

### Step 4 — for a newly missing VS Code chat, perform one refresh cycle

If a just-used VS Code chat does not appear in Desktop:

1. ensure the Codex response in VS Code is finished and the thread is idle;
2. confirm VS Code is opened at the intended repository root;
3. run **Developer: Reload Window** in VS Code or restart VS Code once;
4. reopen the missing thread in the extension;
5. fully quit and restart the ChatGPT desktop app once;
6. check **Recents/search before checking only the project list**.

This is a refresh test, not a guaranteed synchronization procedure.

### Step 5 — distinguish "missing" from "ungrouped"

If the thread appears under **Recents** but not under the matching project:

- the conversation is not missing;
- its repository metadata may still be correct;
- further restarts are unlikely to solve a #37465-style association failure;
- continue the thread from Recents if practical;
- if clean project organization matters, start a new Desktop chat inside the proper project and carry over a concise handoff summary.

### Step 6 — protect local history before advanced troubleshooting

Before reinstalling, deleting caches, manipulating SQLite, or modifying Codex state files, back up:

```text
%USERPROFILE%\.codex
```

The current Windows issue reports make clear that valid local session JSONL files can survive even when the Desktop sidebar/index loses them.

Directly editing `state_*.sqlite`, session indexes, or internal project metadata should remain a **recovery-only technique**, not the normal organization workflow.

---

## 7. Troubleshooting decision table

| Symptom | Most likely interpretation | Recommended action |
|---|---|---|
| VS Code chat appears under the matching Desktop project | Normal automatic association | Do nothing; continue using the project |
| VS Code chat appears under Recents and opens, but not under project | Project-association/catalog defect, consistent with #37465 | One restart cycle at most; then use Recents or create a project-scoped continuation |
| New VS Code chat is absent from Desktop entirely | Possible stale extension/Desktop catalog or session not yet observed | Finish the turn, reload VS Code, open the thread, restart Desktop once, search Recents |
| Chat disappears from Desktop UI but was previously present | Possible sidebar/index failure | Do not assume deletion; back up `.codex` and verify local sessions before destructive recovery |
| Desktop-created chats group correctly but VS Code-created chats do not | Cross-surface association failure | Treat as upstream product limitation/bug, not repository misconfiguration alone |
| Same repo is opened through different Windows/WSL paths | Repository identity mismatch is plausible | Standardize the path used by VS Code and Desktop |
| Repeated restarts do not change grouping | Not a refresh problem | Stop restarting; preserve state and use a handoff/new project-scoped thread if necessary |

---

## 8. Recommended organizational policy

For a long-term Windows + VS Code workflow, use the following conventions:

1. **One independent Git repository = one Desktop local project.**
2. **Open that exact repository root in VS Code before starting Codex work.**
3. Keep durable repository instructions in `AGENTS.md` and checked-in documentation rather than relying on chat placement alone.
4. Use chats/tasks for bounded work units rather than one indefinite repository-wide conversation.
5. Treat the Desktop project's chat list as an **index/view over persisted work**, not as the sole evidence that a session exists.
6. Use Recents/search as the first recovery path for ungrouped VS Code chats.
7. Back up `.codex` periodically if historical Codex conversations are valuable working records.

---

## 9. Bottom line

As of **September 1, 2026**, automatic assignment of Codex VS Code chats to matching ChatGPT Desktop/Codex projects is **real but inconsistent**.

The July observation — creating a project for a Git repository automatically grouped many historical VS Code chats — represents legitimate supported-product behavior in practice. But the newest chat failing to join the project is also consistent with an active class of upstream bugs.

The correct operational stance is therefore:

> **Use exact repository roots and Desktop local projects so automatic grouping has the best chance to work. Use one reload/restart cycle for a genuinely stale UI. If a conversation is already visible in Recents but not under its matching project, treat it as an association/indexing problem rather than something that repeated restarts will "sync."**

Until OpenAI closes the relevant association/indexing issues or documents a supported move/reindex operation, manual database editing should not be part of the normal workflow.

---

## Sources

### Official OpenAI documentation and changelog

- ChatGPT desktop app: https://learn.chatgpt.com/docs/app
- Codex IDE extension: https://learn.chatgpt.com/docs/codex/ide
- ChatGPT & Codex changelog: https://learn.chatgpt.com/docs/changelog
- July 9, 2026 — `Codex joins the ChatGPT desktop app 26.707` (within the changelog)
- July 23, 2026 — `ChatGPT Voice and multi-folder projects 26.715` (within the changelog)
- September 1, 2026 — `Codex CLI 0.152.0` (within the changelog)

### OpenAI Codex GitHub issue tracker

- #37465 — VS Code Codex threads appear in Recents but are not associated with the matching Codex App project  
  https://github.com/openai/codex/issues/37465
- #36304 — Feature request: sync local Codex CLI conversations with the matching Codex App project  
  https://github.com/openai/codex/issues/36304
- #40779 — Windows Desktop: conversations disappear from UI even though JSONL sessions still exist; add first-party recovery/reindex tool  
  https://github.com/openai/codex/issues/40779
- #40935 — Codex Desktop ignores `thread.projectId` created through its own App Server and places task in Recents  
  https://github.com/openai/codex/issues/40935

### Evidence classification

- **Official product behavior:** OpenAI documentation and changelog.
- **Current defect status:** OpenAI's public `openai/codex` issue tracker; issue states checked on 2026-09-01.
- **Local observed behavior:** our July 29, 2026 Windows workflow in which creating a repository-backed Desktop project caused many historical VS Code Codex chats to be grouped automatically.

Because project/thread association behavior is actively changing, this note should be treated as a dated snapshot rather than permanent product documentation.
