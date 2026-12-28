# Weekly usage reset timing: first-use windows and planning impact

Research date: 2026-12-28 (Europe/Riga)

## Findings

Codex has historically used an activity-triggered seven-day usage window rather than a fixed weekday renewal. If the prior window ends and a qualifying request is delayed, the next window can begin with that later request, shifting the following reset. On 16 February 2026, an OpenAI contributor explicitly described this Codex mechanism as working as designed and referred users to a feature request for deterministic resets ([issue #11879](https://github.com/openai/codex/issues/11879)). The request was opened on 20 January 2026 and remained open when checked ([issue #9508](https://github.com/openai/codex/issues/9508)). These dates establish that the issue predates December 2026, but not when the mechanism was introduced.

OpenAI says that Plus accounts covered by the December shared-usage rollout have a shared ChatGPT and Codex allowance, with five-hour and weekly limits ([shared-usage FAQ](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits)). Its current help page explicitly states that **after a paid reset**, the next weekly reset follows the first request using the restored weekly allowance by seven days ([managing usage](https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-chatgpt-and-codex)). That statement alone does not establish the behavior of every ordinary automatic renewal on every account under the new shared arrangement.

**Evidence boundary:** Historical Codex first-use anchoring is confirmed by an OpenAI contributor; its exact application to an individual account's ordinary shared ChatGPT/Codex renewal in December is plausible, but should be verified. A near-seven-day timer and a display of 100% remaining are consistent with a newly started window, but do not alone prove when the prior window ended or what initiated the new one. Percentages may be rounded. Exceptional resets and reporting faults can also affect dates.

## Planning example

Assume a window ends Saturday at 16:00 and the next qualifying request is Monday at 16:00:

| Event | First-use model | Fixed weekly schedule |
| --- | --- | --- |
| Allowance restored | Saturday 16:00 | Saturday 16:00 |
| First use | Monday 16:00 | Monday 16:00 |
| Next reset | Following Monday 16:00 | Following Saturday 16:00 |

The full allowance is available during the idle gap, but the next replenishment occurs later. This can reduce access during a later burst of work. Once a seven-day window is active, a period of inactivity within it does not, by itself, imply its deadline moves. Do not confuse this model with a continuously rolling seven-day sum, where individual usage events expire separately.

## User experience and criticism

A continuously paid subscription described as having a weekly allowance can reasonably create an expectation of a predictable weekly replenishment. First-use anchoring adds planning effort, shifts reset days after a break, and can pressure users to make an otherwise unnecessary request on a day off. It is especially burdensome for intermittent work with sudden intensive periods. It is a reasonable criticism of the policy and its communication, not proof of provider intent or a quantified loss for every user.

Reddit users describe the same problem and suggest prompting immediately after renewal ([early discussion](https://www.reddit.com/r/codex/comments/1rehned/), [later discussion](https://www.reddit.com/r/codex/comments/1wkmxmd/)). These are anecdotal reports, not proof of universal current behavior. A July 2026 [OpenAI community response](https://community.openai.com/t/weekly-limits-reset-date-suddenly-changed/1364615) also describes a next-use anchor following a special reset; that thread separately discusses a rollout issue, so abnormal movements should not automatically be attributed to ordinary idle time.

## Practical verification

1. Record the precise weekly reset time and time zone from Settings → Usage, plus the remaining percentage. Distinguish the weekly meter from the five-hour meter.
2. Allow the reset time to pass and, for a controlled test, avoid requests that consume the shared allowance for a few hours. Scheduled/background work may confound this observation.
3. Observe the weekly display before and after a small qualifying request. Record the exact times, account/workspace, and any exceptional reset.
4. A new reset roughly seven days after the request supports first-use anchoring for that account; a reset remaining at the earlier weekly anchor supports a fixed schedule. One observation does not rule out display issues or rollout differences.

OpenAI says ordinary Instant text chats do not consume the shared allowance, while higher reasoning, Codex, voice and image generation can do so. Therefore an Instant-only message may not start the relevant timer. A small qualifying request can consume included subscription allowance without incurring an additional cash payment; any paid credits or paid reset would be separate. Check current product settings and terms.

## Possible workaround and its limits

If the account is confirmed to use first-use anchoring, perform a small qualifying task shortly after the weekly reset to keep the next anchor close to the desired time. This uses some allowance and requires remembering the reset. A scheduled low-effort task may reduce the effort, but its ability to start the specific weekly window is unverified and depends on task execution, model, quota and account settings. It must run after the reset, not before. Check the resulting timestamp before relying on it; scheduled tasks can fail or consume more than expected.

No task or schedule was created as part of this research.

## Improvements requested

- State explicitly whether ordinary weekly windows begin at the prior expiry or the first qualifying request, separately for each applicable product and plan.
- Offer an account-specific fixed day and time, without requiring users to perform dummy work.
- Show precise local timestamps, reset history and reasons for exceptional changes.
- Ensure exceptional resets do not silently reduce the practical value of deliberately preserved capacity.
- Make the shared allowance and five-hour and weekly windows easy to distinguish.
