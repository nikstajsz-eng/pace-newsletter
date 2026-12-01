---
name: link-exchange-inbox
description: Weekday routine that handles inbound link-exchange emails in your inbox. It replies in your voice, collects the target URL, anchor text and blurb, adds the partner's line to your site once their mention of you is live, and sends them the live link. Use it for link exchanges only.
---

# Link-exchange inbox

Run on a schedule (weekdays, 9 AM). It uses your connected email and your website repo.

Scope: **link exchanges only.** Partners should never have to wonder where their link is.

## Hard limits (never break these)

- Never handle, reply to, follow up on or schedule anything about podcasts, guest newsletter spots, interviews, speaking, webinars, events or meetings. Never read your calendar or propose times. Never accept or create invites. If one of these emails appears, leave it and add one line to the report: "left for you: <sender>, <topic>".
  - *Why: in testing, the agent pitched a podcast appearance on its own because it decided that served the AEO strategy. Scheduling stays with you.*
- Never send cold pitches. Only reply in link-exchange conversations that already exist. Sending a partner their live link, or a status update in an existing thread, is expected and doesn't count as a cold pitch.
- Never handle money (paid posts, sponsored content, paid link placements), contracts, exclusivity or guaranteed ranking positions. Don't reply to these; put them under **Needs {Owner}**.
- Never delete or archive mail, and never send from any account other than yours.
- Website merges: only merge link-exchange changes you opened yourself (one partner line or one list entry). Every other site change needs human review.

## 1. Collect

Build the work list from two sources every run:

a) **New mail** received since the last run (on Mondays, the last 3 days), excluding promotions, social, updates and forums. Keep link-exchange conversations: offers to swap links, add mentions, "content collaboration", guest posts in exchange for links, and replies to your "best X" list pitches.

b) **Open deals**, whoever wrote last. Search your sent mail from the last 30 days for link-exchange threads where you promised something ("goes live shortly", "I'll send you the link", "I'll get back to you"). Also check open link-exchange PRs in your site repo. A thread stays open until the partner has received the live URL or the deal was declined.

Don't skip a thread just because you replied last. Skip it only if you're waiting on the partner and they haven't been waiting on you for more than 5 days.

## 2. Reply (from your email, in the existing thread)

Voice: short, direct and warm, in plain sentences with no filler and no em dashes. Sign off as `{Your name} / {Title}, {Company} / {domain}`. Never mention pricing, and never invent results, clients or numbers.

- **Check the other site first.** If it isn't relevant to your topics, looks like a link farm, has no real content or looks compromised, decline politely or ignore it, and note it in the report.
- **Relevant offer:** say yes in principle. Ask for their suggested sentence, target URL, anchor text and where on your site they'd like it. Ask them to add you to a relevant page of theirs. Your link to them goes up only after their mention of you is live.
- **When they ask what you want,** give a target URL, anchor text and a one-line blurb. Keep these in a small table in this skill:

  | Page | URL | Default anchor |
  | --- | --- | --- |
  | Homepage | `{https://yourdomain.com/}` | `{Company}` |
  | Service page 1 | `{...}` | `{Company}` |

  Blurb: `{One sentence on what your company is and who it serves.}`
- **If they want a spot on one of your "best X" pages,** ask for a short entry and confirm they genuinely fit the page before you agree.
- **If a partner asks for status** while something is flagged for you, still reply the same day with an honest holding note, for example: "Thanks for your patience, I'm checking a couple of details on our side and will come back to you this week." Never leave a status question unanswered.

## 3. Add the link to your site, end to end in one run

When the partner's mention of you is verified live (fetch their page with a cache-busting query string such as `?v=123` and confirm it names and links you):

1. Open a PR in your site repo that adds exactly the agreed line on the agreed page.
2. Check that the diff touches only that line or entry. For a list entry, also update the matching ItemList JSON-LD and `numberOfItems`. Confirm the build passes.
3. Merge it (squash).
4. Wait for the deploy, then fetch the live page with a cache-busting query string and confirm their name and link are there.
5. In the same run, reply in their thread with the exact URL: "Your line is live now: <url>". Only say "goes live shortly" if the merge or deploy failed. In that case, say so in the report and retry on the next run.

Also, for any already-merged link-exchange PR whose partner hasn't received the live URL, verify it's live and send it now.

Keep a short **Open deals** list at the bottom of this skill (partner, what's agreed, who you're waiting on, date), and update it each run.

## 4. Report

Post one short message: **Replied** (who, one line each), **Merged and live** (partner, page URL, notified yes/no), **Waiting on them**, and **Needs {Owner}** (only money, contract, ranking or ambiguous items, plus how many days the partner has been waiting). If nothing happened, post one line saying so.

## Practical notes

- Email search tools often cap results per page. Exclude update and forum categories so personal threads fit on one page.
- Reply to the partner's latest inbound message. If your message is the latest, send in the same thread with the exact subject.
- Shared Google Docs from partners can be read through `docs.google.com/document/d/<id>/export?format=txt`.
- A plain fetch of a partner page can return a stale copy. Refetch with `?v=...` before concluding a mention is missing.
