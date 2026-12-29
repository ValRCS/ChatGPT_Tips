# Restoring the Projects sidebar in ChatGPT / Codex desktop

**Observed and workaround confirmed:** 2026-12-29, approximately 12:01–12:05 EET (Europe/Riga, UTC+02:00)  
**Platform:** Windows desktop app  
**App version:** 26.1218.102019 (release date shown by the app: 2026-12-28)  
**Surface:** Codex, selected in the upper-left product selector  
**Plan:** ChatGPT Plus  
**Status:** Workaround confirmed on this installation; other builds or account configurations may differ.

## Symptom

The left sidebar displayed a chronological history grouped under Priority (when enabled), Today, Yesterday and earlier dates, rather than a Projects tree. Switching to Codex did not restore project navigation. The sidebar's More menu exposed Sites and Schedule, with no Projects entry.

The small sliders/options button beside the chat-list heading was also misleading: its menu offered visibility options for Priority, Pinned and Scheduled, plus chat-management actions. It did not offer a project grouping control. Turning off Priority did not restore the project list.

## Verified remedy

1. Keep Codex selected in the upper-left product selector.
2. Locate the **three horizontal lines at the top of the left sidebar, immediately left of the magnifying-glass Search icon**. In the chronological view, this button was highlighted blue.
3. Click that button once. It toggles the sidebar display mode; it is not a filter dropdown.
4. The project-based sidebar reappears. This was explicitly tested and confirmed by the user on December 29, 2026.

| Toggle state | Sidebar presentation |
| --- | --- |
| Blue / active | Activity view, with date-grouped chats |
| Not highlighted | Traditional project navigation |

This is a display-mode change. No project recreation, chat movement, archive operation, account sign-out or reinstall was needed.

### Optional: focus the Codex sidebar on local projects

Once the Projects header is visible, other Windows users have reported that hovering over the header and opening **Options → Filter by → Local projects** restores local-project visibility. They also report that deselecting ChatGPT projects can hide cloud project entries where desired. These extra filtering steps were not independently tested during this December 29 observation; they are separate from the confirmed toggle.

## Usability assessment

The interface has a serious discoverability problem. The three-line control looks like a filter or generic list control; the adjacent sliders control actually opens a different options menu. Neither the chronological headings nor the More menu provides an obvious route back to Projects. The mode switch is easy to overlook, and the absence of a persistent Projects label can make users believe their projects are missing.

The app should provide an explicit, consistently labeled Projects/Activity selector, a visible Projects navigation entry in both modes, and an accessible tooltip explaining the three-line button. A project-first preference should persist across sessions. These are design recommendations, not claims about available settings.

The Android app provides a different navigation route: the user reports finding Projects under the four-dot More menu there. That route did not exist in the Windows desktop More menu in this test. Navigation advice should be specific to platform and version.

## Evidence and limits

- Direct observation: the user's desktop screenshots showed the active three-line button, chronological grouping and the sliders menu; the user then confirmed clicking the three-line button restored project navigation.
- A December 11 report in the official Codex issue tracker independently describes the three-line toggle and blue activity state. It also discusses mixed ChatGPT/Codex histories; that is a related but distinct issue.
- December 13–14 Windows reports describe an additional Local projects visibility filter.
- Other missing-project reports concern individual absent projects despite an existing Projects list. They should not be confused with the activity-view toggle.
- No release note specifically for the full build 26.1218.102019 was located during the investigation. The remedy is based on the directly confirmed test, not an assertion that the release introduced the change.
- Screenshots are omitted from this public repository because they contain personal chat titles.

## Sources consulted on 2026-12-29

- [OpenAI ChatGPT Learn — Projects and chats](https://learn.chatgpt.com/docs/projects?surface=app): official description of the desktop Projects view and local source folders.
- [openai/codex #67099 — ChatGPT projects and chats appear in the Codex sidebar on Windows](https://github.com/openai/codex/issues/67099): December reports describing the activity toggle, project grouping, and mixed histories.
- [openai/codex #63042 — Windows Work Local/Cloud selector disappears when online](https://github.com/openai/codex/issues/63042): December 13–14 comments confirm Local projects filtering as a separate workaround.
- [openai/codex #70382 — Project missing from both sidebar and project search](https://github.com/openai/codex/issues/70382): related December 23 report of a different navigation defect.
- [OpenAI ChatGPT & Codex changelog](https://learn.chatgpt.com/docs/changelog): general desktop release notes.
