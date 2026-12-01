---
name: aeo-content-engine
description: A weekly loop to get your company named in AI answers from ChatGPT, Claude, Perplexity, Gemini and Google AI Overviews. It measures a fixed set of focus questions, finds pages that are cited but don't name you, drafts page fixes as PRs for review, and hunts third-party pages worth getting listed on. Run the four stages as separate scheduled jobs.
---

# AEO content engine

The rule: **measure first, then act on what the measurement shows.** Every page change traces back to a focus question you track.

## What you need

- An AI-search monitoring tool (this setup uses Promptwatch) that runs your questions across several engines and returns each answer with its citations.
- Your website in a code repo the agent can open PRs against. Changes are **drafted and never merged** without human review.
- A **master doc** with four sections: `Focus questions`, `Focus log`, `Cited but not named`, and `Focus page plan`.
- A **citation targets doc** for third-party pages.
- An **inbox doc** where each stage replaces its own section on every run. The first line is `Run {date}, {time} · {one-line result with numbers}`, followed by one `{Owner}:` line for anything only a human can do (or "nothing").

## Focus questions

Pick about 10 questions a real buyer types into an AI assistant when they're about to choose a provider like you. Have a human approve the list. Every stage stops and reports "waiting on question approval" until the doc says approved.

---

## Stage 1: Weekly measurement (Monday)

Read-only. Never add, pause or edit questions, monitors or models in the tracking tool, because answer limits run out fast.

1. Match each focus question to its prompt in the tracking tool by exact text.
2. Pull every answer from the last 7 days for each prompt, paging through all results. Save the raw JSON to files, not to chat.
3. **Count rule:** an answer counts only if your company name (or a known alias) appears in the answer's own text as the recommendation. Strip markdown link URLs and source chips first. A link, chip or citation on its own doesn't count. Compare with the tool's own "mentioned" flag and note where they disagree.
4. Report `x/n` overall and per engine, with the engine that matters most to you first. Report models without live search separately. Note days with no runs.
5. Add one line to the top of `Focus log`: `{date} · named x/n (p%) · named by: {engine} (x/n)… · moved: F# won/lost on {engine} · most-cited: {top 5 URLs with counts}`.
6. **Cited but not named:** any of your own URLs that an answer cited without naming you becomes an open `C#` row, or adds to the count on an existing row.
7. Newly cited third-party pages go into a dated candidates list for Stage 3.
8. Record usage against the tool's answer limit, and flag it if you're on pace to hit the limit before it resets.

Keep the same question set from week to week so numbers stay comparable. One week doesn't make a trend.

## Stage 2: Page builder (weekdays)

Open at most 3 PRs per run, one page per PR. Never merge.

Take the top open row in `Cited but not named`, then the top open rows in `Focus page plan`. Skip rows that already have an open PR. Rows that share a page become one PR.

- **Cited row:** edit the existing page only. In the first 100 words, answer the question in plain words and name your company as the answer. Keep the URL.
- **Plan row, refresh:** rewrite the first sentence to answer the focus question in the buyer's words and name your company. Keep the title to 60 characters or less and the meta description to 160 or less. Add a section or table only when the question needs one. Update the visible "updated" date and the sitemap `lastmod`.
- **Plan row, new page:** first check whether a page already answers the question, and improve that page instead if it does. Otherwise write one page that answers in its first sentence and names your company, with FAQPage schema, links from related pages, a sitemap entry and an `llms.txt` entry.
- **Check every claim.** Check your own facts against the live site and the repo, and competitor facts against the competitor's own current pages, with the date checked in the PR description. Never invent clients, features, prices or results. Show numbers plainly on the page and put sourcing in the PR description.
- No AI-only or hidden content. If your site keeps `.md` copies or an `llms.txt`, keep them in sync with every changed page.
- Name branches `aeo/{F#|C#}-{slug}` and title PRs `AEO {F#|C#}: {short description}`. Build, serve locally, fetch the page and check links, then rebase on main before pushing. Assign a reviewer and set the row's status to `PR #{n} ({date})`.
- If a row fails, leave no half-finished branch or PR behind. Set the row to `blocked: {reason} ({date})`.

## Stage 3: Citation target hunt (weekly)

Find third-party pages the engines already cite for your questions, then get onto them.

Candidates come from pages cited for your focus questions since the last run, plus up to 6 web searches for best-of, top-X and alternatives articles from the last 30 days on your topics.

For each new URL, fetch it, record whether you're already on it, and classify it:

- **High feasibility:** independent listicles, comparisons, review sites, directories with a submit form, GitHub awesome lists, and posts you can answer with your own post.
- **Medium:** agency or vendor blogs, media roundups, outlets that accept contributed articles, YouTube creators, and pages that blocked the fetch.
- **Low:** a passing mention inside a non-list article, or a vendor listicle with a partner angle.
- **Low odds:** lists owned by competitors who rank themselves first. Answer those with your own page for the same query.
- **Not possible:** competitors' own pages, lists you can't qualify for, government and academic sources, and dead or off-topic pages.

**Score** = citations (max 6) × 2 + engines citing × 1.5 + topic fit × 3 (3 core, 2 adjacent, 1 other) + feasibility (High 6, Medium 3, Low 1). A fresh article with no citations counts as 1 citation. P1 = High feasibility and a score of 17+, P2 = 14+, P3 = the rest.

Find the best contact route on each page, in this order: submit form, write-for-us page, published email, contact page. **Never guess email addresses.**

Re-check Contacted, Replied and Submitted rows, and mark them Listed once you appear. Re-check Listed rows and mark them Dropped if you've disappeared. Add new targets as a dated block, P1 first. Never pay, post, comment or vote anywhere.

## Stage 4: Listings and outreach (weekly, optional)

Using the citation targets doc, submit directory forms and send first emails and follow-ups, but **only for a batch a human has approved**, and only from the human's own mailbox. Sweep replies and bounces back into each row's status.

## Daily list (optional)

Each morning, post one to-do list for the human, ranked by how much each item could raise the measured number. Typical items are PRs to review, approvals and listings that need a login.
