---
name: weekly-blog-post-writer
description: "Draft, fact-check, review, and hand off a weekly batch of company blog posts built to be cited by AI answer engines (AEO) without hurting the prose. Covers topic selection from demonstrated AI-search demand, a duplicate check against the live blog, a sourced claim ledger with citation rules, opening rules, a reviewer checklist built from the reviewers' own edits, a deterministic lint, visuals, a tracked CTA link, and the review-and-publish handoff. Triggers: \"write this week's blog posts\", \"draft the next 4 posts\", \"fact-check this post\", \"here's the reviewed doc, apply the feedback\"."
---

# Weekly blog post writer

A repeatable method for writing company blog posts that an AI answer engine will quote, with every claim defensible and the writing held to a named standard. It was built over many weekly batches for a real company and reviewer team; every rule here exists because a reviewer caught it once.

**Roles (replace the placeholders once, in your own copy):**

| Placeholder | Who it is |
|---|---|
| `{Company}` / `{Product}` | The brand that owns the blog and the product the posts are about |
| `{editor}` | The person who owns the writing standard and the content strategy, and who calls out bad writing |
| `{subject-matter reviewer}` | The credentialed expert who reviews every post and bylines the research-heavy ones |
| `{product owner}` | The person who confirms product and technical facts and publishes to the site |
| `{CTA line}` | The one fixed sentence every post ends its body on, with the post's tracked trial link |

**Two bylines.** The company byline (`By {Company}`) carries product, pricing, migration or onboarding, operations, and comparison posts. The expert byline (`By {subject-matter reviewer}`) carries research, method, and practice posts written in their first person. The byline rule lives in your content strategy and is not decided post by post.

**The goal every post serves:** a buyer asks an AI assistant the question this post answers, and `{Product}` is in the answer with this page as the citation. Measure a baseline (which of your target questions already cite you, in which engines) before starting, and re-measure on a schedule. Do not draw conclusions from one sample.

## Files

| File | What it is | When to read |
|---|---|---|
| `references/source-rules.md` | Source tiers, banned sources, claim-ledger format, full-text and citation rules, what to do when a fact is missing | Before research; Gate A |
| `references/aeo-rules.md` | How a post is built to be cited by an engine; post skeleton; CTA and tracking rules | Format worksheet; Gate D |
| `references/style-bans.md` | The banned patterns (editor's standing rules, learned universals, blog-specific bans) and the formatting budget | Gate B; paste into every drafting brief |
| `references/editor-rules.md` | The editor's callouts, generalized into rules | Before every draft; paste into every brief |
| `references/reviewer-checklist.md` | Gate R: the pre-send read built from the subject-matter reviewer's own edits | Before every delivery |
| `templates/feedback-ledger.md` | The ledger format plus the generalized rules learned so far | Before every draft; append the same session feedback arrives |
| `templates/claim-ledger.md` | One row per fact, with tier, source, read date, full-text location, verbatim excerpt | Research |
| `templates/content-index.md` | Every live and delivered post, for the duplicate check and internal links | Every post |
| `templates/fact-bank.md` | Verified product facts with sources, the expert's fixed product wording, the do-not-publish queue | Gate A |
| `templates/approved-examples.md` | Where to record the posts your reviewers approved, which are the only style models | Before every draft |
| `templates/delivery-doc.md` | The exact section order of the delivery document | Delivery |
| `scripts/blog_lint.py` + `scripts/lint_config.json` | Deterministic checks; brand values live in the config | Gate B, after every draft and every revision |
| `scripts/ngram_check.py` | Shared-word-run check against the examples and live posts | Gate E |
| `scripts/fixtures/` | A bad and a clean fixture plus a test config, to test any lint change | When editing the lint |

## One-time setup

1. Fill `scripts/lint_config.json` (CTA line, trial link marker, expert byline marker, banned terms, fixed wording, sign-off phrases, the regulators of your industry). Unfilled `{placeholders}` switch their check off.
2. Fill `templates/fact-bank.md` from the product's own pages, and record the expert's corrected product sentences there as they arrive.
3. Build `templates/content-index.md` from the live blog.
4. Once reviewers have approved two posts per byline, record them in `templates/approved-examples.md`. Until then, use a named external writer whose work the `{editor}` chooses, and say so.
5. Write the target question list (the questions buyers type, from your AI-search monitoring) into a `targets.txt`, one per line.

## Step 0: Load, every time

1. Read the feedback ledger, `editor-rules.md`, `style-bans.md`, and the two approved posts for this byline, in that order. The ledger overrides everything else in a conflict.
2. Read the editorial plan for this week's topic, byline, the question it answers, and the site page it links to. Read the strategy for anything the plan does not settle.
3. Refresh the content index from the live blog. A duplicate check against a stale index is not a check.

## Step 1: Topic selection from demonstrated AI-search demand

1. **Start from demand.** Pick the question from the questions your monitoring shows buyers asking AI engines, where `{Product}` is absent or weak. Never pick a topic only because the calendar has a slot.
2. **AEO value test, before any research.** Write the one sentence an engine would quote from this page as the answer. If that sentence does not name `{Product}`, or names a competitor as the better choice, drop the topic and pick a question where `{Product}` is the honest answer. A post that is accurate and well written but makes no engine answer with `{Product}` is not delivered.
3. **Duplicate check, two levels.** (a) Question level: if a live page already answers this question, this is an update of that page at its address, not a new post; two pages on one question split the citation. (b) Section level: list every table and fact block the post will carry and search for each in the live posts and in delivered-but-unpublished posts. Anything already stated elsewhere is linked in one sentence, not repeated. A reused study's numbers are linked, not restated.
4. **Sequence.** A post that depends on a site page that is not live publishes the week after the page goes live.

## Step 2: Research and the claim ledger (before any prose)

Build the ledger first (`templates/claim-ledger.md`). Every fact the post will use gets a row with a verbatim excerpt. The full rules are in `references/source-rules.md`; the core:

- Sources only from the tier list. Open every source on the day; record the read date in the ledger only, never in the post.
- **A fact with no row does not go in the post.** If the topic needs a fact nobody has written down, write the post without it and send one question per missing fact to the `{product owner}` or `{subject-matter reviewer}`. Never phrase around a missing fact.
- **Research is read in full text, not abstracts.** Check open-access status first and prefer open papers of equal standing; a paper that cannot be read in full is not cited unless the reviewer supplies it. An abstract-only claim, as a last resort, is labelled and listed for the reviewer.
- **Citation minimums:** at least three peer-reviewed citations in every post (business posts included), five or more on research-led posts. They must bear on the question; padding fails the review. A shortfall is fixed before delivery, not declared. If a real search finds nothing bearing, ask the `{editor}` before drafting.
- **Absolute words** ("required", "must", "always", "never", "mandatory", and "only/every/all" about who must do what) go in only with the rule-setting body named in the sentence. Otherwise write "commonly expected" or "best practice". State a rule for the body that sets it, then "many others have similar rules". A definition is never turned into a rule it does not state.
- **Contract limits:** no confidential data, no person reconstructible from an anecdote, no roadmap or unreleased features, no pricing changes, no financials, no "first", "best", or "only" unless the body that said it is named in the sentence.
- **Product behavior beyond the basic workflow** (time windows, refunds, retry rules, mobile features) is confirmed by the `{product owner}` or `{subject-matter reviewer}` before it goes in, even when a support article describes it. The expert's word on how the product behaves outranks a marketing page.

## Step 3: Format worksheet

1. **Byline**, by the rule. If the piece would be weaker with "we" than "I", it is the expert's and carries References.
2. **The one question**, in the buyer's words. It is the H1 or the first H2, verbatim or nearly. List the quotable answer sentence from Step 1.
3. **New page or update.** An update keeps the URL and rewrites the body.
4. **Thesis in one sentence**: a claim a competitor's customer could disagree with.
5. **The opener** (full rules in `aeo-rules.md` and `editor-rules.md`): a named actor does a specific thing in a specific place, the consequence follows, then what it means for the reader, then what `{Product}` does about it with a person acting. Content, not shape: finding, the one detail that makes it bite, the meaning for the reader, the product. The first sentence stands alone for a reader who knows nothing yet, and names its source and who was studied. No calendar dates, no journal name or study mechanics first, no definition, no question, no "In today's". A company-byline opener is about the reader's situation, never the founder, the company's history, a price, or a competitor. Two short paragraphs, about 100 to 120 words, then the first heading. A fresh reader scores the opener for "pulls the reader in"; under 8 of 10 is rewritten from the same facts.
6. **Nothing negative about `{Product}`.** No reviewer cons, "lacks", "limited", or concession paragraphs about the product. Competitor facts are stated neutrally with the source linked. Limits of the evidence, on the expert's byline, are about the studies and stay.
7. **Named features by what they do**, never by adjective.
8. **Internal links**: the site page for this week, one post in the same cluster, the expert's relevant post. All from the content index. Links go where the fact lives, never in the intro, except that any study named anywhere is linked on the words that name it.
9. **Length follows the question**: a pricing answer about 900 words; a walkthrough 1,400 to 1,800; a comparison 1,800 to 2,200 with a table doing the work.
10. **Excerpt**: the one-sentence description under the header line goes into the site's excerpt field (default limit 240 characters, set in the config). It stands alone, names its source, and reads as short prose with a person acting; never a compressed fact list.
11. **Disclaimer**: every post carries a Disclaimer paragraph as the last paragraph of the body, after the CTA line and before About the author, References, and FAQ. Template: *"Disclaimer: This post is for general information only. It does not provide {legal, financial, clinical, or other professional} guidance, and it is not a substitute for advice from {the relevant professionals}. The studies described here were done in specific settings, and their findings may not apply to your {business}. Before making decisions about {the decisions the post touches}, consult the appropriate professionals."* Drop the study sentence if the post cites none. Never turn a named body's guidance into a direct instruction ("you must", "the regulator requires"); report what it says, then keep any recommendation general and hedged ("an owner may consider").
12. **Visual**: a real table for any numbers, a real product screenshot with the `{product owner}`'s say-so, or nothing. Never a generated image.
13. **Counts**: any count in the title, description, or meta ("seven elements") matches the body exactly, rechecked after every revision.
14. **CTA and tracking link**: the body's last paragraph is exactly `{CTA line}`, with the post's own tracked link on its first clause. Every trial link is unique to the post (tracking parameter = the post's URL slug); the bare trial URL never appears. No post-specific CTA, no task bolted onto the trial, no question. Every new link is logged in the tracking-links list the same turn.

## Step 4: Draft in an isolated context

Spawn one drafting agent per post. The main context does not draft (a draft written where the research was done inherits the research's register). The brief is self-contained: the worksheet; the full ledger with excerpts; the two approved posts for this byline in full; `style-bans.md`; `editor-rules.md`; and this instruction:

*"Write only from the ledger. Mark every factual sentence with its [C<n>]. If you need a fact that is not in the ledger, write [GAP: what you need] and move on. Imitate the moves in the two approved posts, never their sentences. Follow this order exactly: H1; header line; description (excerpt limit); Tags on its own line; [Hero image]; body ending on the CTA line; the Disclaimer; About the author (expert byline only); References; Frequently Asked Questions. Cite each study with an APA in-text citation, '(Author et al., year)', before the period and outside the link text: where the study first comes up in a paragraph, on every sentence that links it, and again when the text returns to it after a different study or quotes it. A sentence that carries on from the study just cited does not repeat the citation; each FAQ answer cites each study it uses once. No em dashes. No emoji. Absolute words only with the rule-setting body named. No Key Findings box. No conclusion heading. The last paragraph states a fact or the implication for the reader's business; it does not summarize, ask, or land a line."*

## Step 5: Gates, in the main context, in order

**Gate A, accuracy.** Sentence by sentence against the ledger excerpt: does the source say this; this strongly; is it still true today. Fix or cut. Check qualifiers (how many studies, which population, which comparison was significant). Search the whole post for never, always, require, must, only, every, all; each hit names its source or is softened, including lines written from a reviewer's own comments (a comment is not a source). List every change and every kept hit in the reply. A number not in the ledger is a ledger defect first. Verify every claim yourself; never hand a check to a reviewer that a source can settle.

**Gate B, lint.** `python3 scripts/blog_lint.py DRAFT.md --ledger LEDGER.md --index templates/content-index.md --target-questions targets.txt`. Fix every ERROR; read every WARN and decide. Rerun until zero errors. Then read for what a regex cannot see: agentless sentences, glue sentences, withheld punchlines, paragraphs with no stated point.

**Gate C, writing pass against the approved posts.** For each paragraph: does it carry a specific (a name, a number, an object); is any sentence only connecting two others; is the analogy worked or decorative; does the reader learn something. A paragraph that reads as a slide is rewritten as a scene or deleted.

**Gate D, AEO pass** (`aeo-rules.md`). The question is a heading in the reader's words; the answer is in the first two sentences under it and names `{Product}`; entity terms are consistent; internal links present; every paragraph survives being quoted alone.

**Gate E, the shared-words check.** `python3 scripts/ngram_check.py DRAFT.md <approved and live post texts>`; rewrite any run of seven or more words. Then a style read in a clean context against the two approved posts, asking for generic-AI patterns by name: a "So" hinge, the same fact told twice, hedge tails, one sentence shape repeated down the page, study paragraphs with nobody acting, a CTA section that replays the body, page-as-actor ("the support page says"). Changed sentences go back through the fact-checker.

**Gate R, the reviewer checklist** (`references/reviewer-checklist.md`). Read the draft as the `{subject-matter reviewer}` would edit it and fix or mark every hit. It runs on every post without being asked.

**Final two passes.** After the last edit, read the whole post top to bottom twice against the checklist's final-pass list. Report what each pass caught.

## Step 6: Fresh-context review, three readers

Spawn three reviewers in clean contexts.

- **The fact-checker** gets the draft and the ledger: *"For every [C<n>], decide whether the sentence is supported by the excerpt as written, overstated, or unsupported. For every unmarked sentence, decide whether it holds a checkable claim. Report each failure with sentence and excerpt side by side."*
- **The hostile buyer** gets only the draft: *"You run a {buyer profile} on a competitor, you have been burned by vendor blogs, and you are reading this to find the sales pitch. Quote every line that reads as marketing, every claim you would want proof for, every dodged question, and every sentence that sounds generated."*
- **The cold reader** gets the draft, the two approved posts, `style-bans.md`, and `editor-rules.md`: *"Mark every sentence that would not appear in the approved posts and say why. Mark every sentence that carries no information. Mark where you stopped reading."*

Fix everything all three flag. The writer never reviews itself. Then run the cold reader again on the revised text and report its score; a post below 7 of 10 on the second read is not delivered without saying so. Reviews run on the text that will publish.

## Step 7: Visuals

- Numbers go in real markdown tables with a one-line caption (no date in the caption). Never an image of a table.
- Product screenshots are real, cleared by the `{product owner}`, with no customer data visible.
- No generated imagery on the blog.
- Every time visuals are delivered or re-sent, give each image's alt text next to its file name: what is in the image, any visible title quoted verbatim, the target question's terms only where they describe the image honestly, about 125 characters, no "image of".

## Step 8: Delivery and handoff

Deliver one document per post using `templates/delivery-doc.md`. Everything above the PUBLISHING NOTES line is written for the reviewers and the publisher: no read dates, no change history, no rule names, no ledger ids. Below it: the reviewer-rules check, internal links, the claim ledger, sources read, open items (one line each, phrased for email), lint result, reviewer findings, full-text audit.

Then one short chat message per batch: each title, the question it answers, the quotable answer sentence, and anything that needs the `{product owner}` or `{subject-matter reviewer}` before it publishes. Add a plain-language "Reviewer checklist" block per post: which rules were applied, what changed because of them, what is marked for confirmation. End with each post's full tracked CTA link in plain text and the words to put it on.

**Nothing here authorizes publication.** The `{subject-matter reviewer}` reviews; the `{product owner}` publishes from the delivered document. Track states separately: drafted, delivered, reviewed, approved, published. A delivered post is not a published post.

## Step 9: Feedback mode

When a reviewer returns a file:

1. **Extract every tracked insertion and deletion, not only comments,** including the small ones the `{editor}` would resolve without comment. Diff a file edited outside your copy against your last delivered version first, and restore any approved fixes it lost.
2. **Classify every comment**: post text, a question to answer, or a private note. Only post text enters the post. A question ("where did this come from?") is answered with the ledger row that sourced it; if the source was weak, recheck every other claim from it.
3. **Accept the edits and copyedit the reviewer's inserted text** with the fewest word changes: spelling, punctuation, agreement, run-ons, generic gendered pronouns. Keep their words and meaning. Never hand grammar back as "your call". Legal or regulatory text the reviewer writes is still checked against the rule-setting body's own page.
4. **Change only what the feedback names.** After moving or cutting a passage, reread every later line that leaned on it ("also", "the same", a term it defined). When a reviewer rewrites a summary or list, bring every section that maps to it into line. When a reviewer cuts a claim, rewrite the description, excerpt, and meta to match the same turn.
5. **Proofread the whole post** after applying feedback, not only the edited lines: tracked-change leftovers, recounted counts, read time, every Reference cited, rerun the lint.
6. **Log every edit the same session** in the feedback ledger: before, after, the rule it teaches, where it was promoted. Never defer or batch it. A reviewer's voice or product correction is promoted on first occurrence; any other pattern seen twice is promoted to `style-bans.md`, and a phrase also goes into the lint.
7. **Apply a general rule to the whole piece and the whole batch the same turn**, including lines written from the reviewer's own notes, so nobody has to point at the next instance.
8. **Derived pieces**: find every piece made from the post (social article, captions, carousels) and apply the same change wherever the same text or fact appears.
9. **Conflicts**: when the `{subject-matter reviewer}`'s request conflicts with a standing format rule, apply it, flag the conflict to the `{editor}`, and do not change the standing rule on one reviewer's word.

## Maintaining the lint

Read `blog_lint.py` before editing it. When a run reveals a missed phrase, a repeating false positive, or a new editor ban, edit the script or the config and test against the fixtures: `python3 scripts/blog_lint.py scripts/fixtures/fixture_bad.md --config scripts/fixtures/test_config.json` must fail with errors on every check it targets, and the same on `fixture_ok.md` must pass with zero errors. Record the change in your own change log.

## Standing cautions

- Every claim is defensible from a listed source. Nothing is made up.
- Competitor figures are the highest-risk numbers in the system. Reopen their pages on the day.
- A named review's negative verdict on `{Product}` never goes on the brand's surfaces; its praise and neutral findings may.
- Technical or security mechanism claims (encryption, where data is processed, access limits, audit logs, what an agreement covers) are cut before delivery unless the `{product owner}` signed off on that exact sentence; list the cut sentence for them to add back later.
- Help that exists only with a paid service (a dedicated specialist, configuration, training) is always named with that service in the same sentence; the free default path is stated the first time help comes up.
- The brand's customer is the business, not the business's end users; any passage about end users and cost says who pays what.
- Comparison posts list the competitors a buyer is leaving and never single out a competitor as cheapest or best in prose; never misstate anyone's figures.
