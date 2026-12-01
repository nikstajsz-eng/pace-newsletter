# AEO system for ICONS and PACE

A copy of Barbara's (StartupCookie) AI-search content system, from the skills she shared on Rob Hoffman's show ("Meet The Woman Who Built a $1M Agency With 0 Employees", Nov 2026). Her files are in `skills/`, unchanged. Brand files are in `icons/` and `pace/`.

## What's here

| Path | What |
|---|---|
| `skills/PLAYBOOK.md` | Her strategy playbook (anonymized B2B client) |
| `skills/aeo-content-engine/` | 4 stages: measure, page builder (PRs), citation hunt, outreach |
| `skills/weekly-blog-post-writer/` | Weekly posts: claim ledger, drafting agent, gates, 3 reviewers, lint |
| `skills/knowledge-base-to-content/` | Turns transcripts and calls into a sourced brief |
| `skills/link-exchange-inbox/` | Weekday inbox agent for link exchanges |
| `{icons,pace}/strategy.md` | Her playbook filled in per brand |
| `{icons,pace}/master.md` | Focus questions, focus log (baseline), cited-but-not-named, page plan |
| `{icons,pace}/citation-targets.md` | Stage 3 output, scored |
| `icons/fact-bank.md` | Verified ICONS facts + do-not-publish queue |
| `icons/content-index.md` | Every live ICONS page, for the duplicate check |
| `{icons,pace}/lint_config.json` | Her lint config filled per brand |
| `inbox.md` | One section per stage, replaced each run; owner to-dos |

When a skill says `{Company}`, `templates/fact-bank.md` or `scripts/lint_config.json`, use the brand folder's file instead. Run the lint with `--config aeo/<brand>/lint_config.json`.

## Where we are (2026-12-01)

Done: question lists, baseline (proxy), citation hunt, ICONS fact bank and content index, strategy per brand.

Her rule: **nothing publishes until the focus questions are approved.** Both lists say WAITING ON APPROVAL.

## What changed from her version, and why

- Peer-reviewed citation minimum (3 per post) set to 0 for company-byline posts. Her client was medical; ICONS and PACE are not.
- PACE: the B2B playbook is adapted for a local consumer app (6-week test, cross-listing, host stories, App Store copy).
- Baseline is a web-search proxy. She uses Promptwatch, which runs the questions in ChatGPT, Claude, Perplexity and Gemini and returns citations. Stage 1 and "cited but not named" need a tracker like that.
- The link-exchange inbox agent needs email access. Not set up.

## Scheduled prompts (her cadence)

Paste into Claude Code and say "schedule this". Each one first reads `aeo/<brand>/master.md` and stops if questions are not approved.

- **Mon 8am, measure:** "Run Stage 1 of aeo/skills/aeo-content-engine for ICONS and PACE. Log one line per brand in Focus log. Update aeo/inbox.md."
- **Mon and Wed 9am, write:** "Using aeo/skills/weekly-blog-post-writer, write the next 2 ICONS posts from focus questions where ICONS is absent. Check aeo/icons/content-index.md so there's no overlap. Facts only from aeo/icons/fact-bank.md. Deliver as drafts; do not publish."
- **Weekdays 10am, page builder:** "Run Stage 2 for ICONS: up to 3 PRs from Focus page plan. Never merge."
- **Fri 9am, citation hunt:** "Run Stage 3 for ICONS and PACE. Add a dated block to each citation-targets.md. Do not contact anyone."
