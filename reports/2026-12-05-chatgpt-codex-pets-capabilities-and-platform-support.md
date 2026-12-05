# ChatGPT and Codex Pets: capabilities and platform support

**Initial observation:** 2026-12-04 21:47 EET (Europe/Riga, UTC+02:00).  
**Research update:** 2026-12-05 (Europe/Riga).  
**Scope:** ChatGPT Plus, Android plugin visibility, Windows/macOS desktop, web, Codex CLI, custom pets and professional workflows.

## 1. Executive summary

Pets is OpenAI's optional animated companion feature, originally associated with Codex. Its practical value is presenting agent activity and convenient chat controls rather than adding another autonomous agent or enhancing model intelligence. The character is replaceable; Mini mode retains the desktop controls without the animation.

A Pets entry was observed under Plugins in the native Android application on December 4, 2026. The user did not recall installing it. This establishes visibility on one account, not the date of rollout, installation mechanism, or mobile feature parity. OpenAI's documentation confirms the first-party Pets capability but does not explain that specific Android entry. A plugin-directory search did not return a Pets listing; absence from search is not proof of installation or non-installation.

## 2. History and evidence

| Date | Finding | Evidence |
| --- | --- | --- |
| 2026-05-01 | Codex desktop Pets introduced | Contemporary reporting [2, 3], including reproduction of an OpenAI Developers announcement |
| 2026-07-20 | Custom pets were actively being shared | OpenAI Developer Community thread [4] |
| 2026-12-04 | Pets visible under Android Plugins for one Plus user in Latvia | User observation |
| 2026-12-05 | Desktop, web and CLI controls rechecked | Official documentation [1] |

The feature therefore predates the December 2026 Dots expansion. An exact release date for the Android plugin entry remains unknown. Earlier discussion mentioned September Quick Chat changes; the specific release date was not reverified here and should not be treated as established.

## 3. Platform capabilities

| Interface | Documented capabilities | Limitations |
| --- | --- | --- |
| Windows desktop | Floating overlay, activity tray, text/voice Quick Chat, Mini, custom characters | Appshots open in main window |
| macOS desktop | Same core capabilities, plus Appshot routing and Computer Use picture-in-picture attachment | Requires applicable permissions |
| Web | Character within supported Work chats; custom sprite upload | No floating overlay or multi-chat tray |
| Android | Plugin entry observed | Actual mobile controls, activation and synchronization untested |
| iOS | Not verified in this investigation | Do not assume Android or desktop parity |
| Codex CLI | Session-specific activity indicator and pet selection | Requires compatible graphics terminal; no multi-chat tray |
| Codex IDE extension | No dedicated pet picker or overlay | Use desktop or CLI instead |

Availability depends on account, client version and workspace policy [1].

## 4. Practical desktop workflow

- Open Settings > Pets to select a character or Mini.
- On Windows, use Win+Alt+P; on macOS, use Option+Space (default bindings).
- Use the bell control to inspect active conversations, and select a thread to return to its full chat.
- Use the pencil or voice control to start a new conversation.
- Hide the overlay through its menu or the desktop `/pet` command.
- Quick Chat started through the overlay is outside a Project. For repository-specific instructions and project context, start in the relevant Project instead.

The indicator distinguishes four states: Running (active), Needs input (decision required), Ready (completed with unread activity), and Blocked (failure). The priority order across simultaneous chats is Needs input > Blocked > Ready > Running. The activity tray does not replace system notifications [1].

For development work, Mini may be the most useful configuration: monitor ongoing tasks while editing code or reading documentation without occupying the main ChatGPT window. This is a proposed workflow, not a measured productivity improvement.

## 5. Custom pets

The desktop Settings > Pets > Create pet flow uses OpenAI's bundled `hatch-pet` skill. Describe the desired character, allow the creation task to complete, then refresh the picker. Desktop-created pets are local and do not automatically synchronize to web.

Web upload requirements:

| Property | Specification |
| --- | --- |
| File type | PNG or WebP |
| Atlas size | 1536 × 1872 pixels |
| Transparency | Required |
| Maximum size | 20 MiB |
| Frame cell | 192 × 208 pixels (8 columns × 9 rows; see official skill [5]) |

The official skill includes creation, validation and visual quality assurance. Use its current instructions for animation-state mapping and packaging; do not assume arbitrary sprite sheets are compatible. Avoid executing third-party pet installers without inspecting their code.

CLI commands: `/pets` or `/pet` opens selection; `/pets <name>` selects directly; `/pets off` disables the feature. Graphics support requires iTerm2 3.6+ or a terminal supporting Kitty graphics or Sixel; tmux and Zellij are excluded by current documentation [1]. Operating-system reduced-motion preferences are respected by desktop pets.

## 6. Pets versus Dots and connectors

| Feature | Pets | Dots |
| --- | --- | --- |
| Primary purpose | Interaction and status display | Persistent personal agent |
| Independent objectives | No | Yes |
| Background research | No independent execution | Supported |
| Dedicated cloud computer | No | Supported |
| Task delegation | Not an independent orchestrator | Supported |
| External accounts | Character selection is not connector authorization | May use authorized apps |
| Durable technical record | No | Use Git alongside agent notes |

Pets should not be treated as a security boundary or a way to bypass approval requirements. Selecting a character does not establish access to Gmail, Google Drive, GitHub or local computers. The precise permissions of the observed Android plugin entry were not inspected.

See the companion [Dots report](2026-12-03-chatgpt-dots-plus-capabilities-and-agent-orchestration.md), including its dated December 5 follow-up.

## 7. Verification checklist for future testing

- [ ] Inspect Pets entry in Android: publisher, description, enable/disable controls and permissions.
- [ ] Test Windows overlay and Mini mode while two or more Work/Codex tasks are active.
- [ ] Verify keyboard shortcuts, notification behavior and project boundaries.
- [ ] Test web/desktop character synchronization with a non-sensitive custom sprite.
- [ ] Record app versions, account plan, date/time, screenshots and observed differences.

No device tests or account-setting changes were performed for this report. The findings combine user observation, current official documentation and contemporary reporting. Platform availability and UI labels may change.

## References

Reviewed 2026-12-05 unless otherwise noted.

1. OpenAI, [Pets — ChatGPT Learn](https://learn.chatgpt.com/docs/pets). Primary source for current functionality.
2. TestingCatalog, [OpenAI adds animated Pets and config imports to Codex](https://www.testingcatalog.com/openai-adds-animated-pets-and-config-imports-to-codex/), May 1, 2026.
3. GIGAZINE, [Codex Pets has been released](https://gigazine.net/gsc_news/en/20260507-openai-codex-pets/), May 7, 2026. Reproduces the May 1 announcement.
4. OpenAI Developer Community, [Show us your custom Codex Pet](https://community.openai.com/t/show-us-your-custom-codex-pet/1387591/1), thread started July 20, 2026. Community evidence, not official product policy.
5. OpenAI, [hatch-pet skill](https://github.com/openai/skills/blob/main/skills/.curated/hatch-pet/SKILL.md). Technical reference.
