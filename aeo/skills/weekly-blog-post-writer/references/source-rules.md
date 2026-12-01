# Sources: what may carry a fact, what may not, and how a claim is recorded

A fact goes into a post only if it has a row in the claim ledger pointing at a source on this list, read on the day, with a verbatim excerpt.

## Tier 1: Primary. `{Company}`'s own words and the expert's recorded words

| Source | What it carries | Caution |
|---|---|---|
| `{Company}`'s live site: home, features, pricing, onboarding or migration, about | Feature names and what they do, prices, add-ons, trial terms, service packages | Open live on the day; prices change without notice. A sales page for a paid service describes that service only. |
| `{Company}`'s published blog posts | Facts already published, research citations with DOIs, the expert's published positions | Reopen the DOI for any citation reused. |
| The expert's own published writing and public talks (full transcripts) | Their positions, anecdotes, the company's origin | Quote with a timestamp. Clean filler, never change meaning. |
| Private calls, emails, and documents from the expert or `{product owner}` | What they think, what they want said, product claims | **Private.** A product claim made only privately is marked "unverified in product" and needs sign-off before publication. Never quote a call as if it were public. |
| The expert's and `{product owner}`'s edits to delivered drafts | Corrected product wording and product behavior | Their word on how the product behaves outranks a marketing page. Their comments on law or regulation are still checked against the rule-setting body. |
| The signed agreement with the client | Contract limits | A constraint, not a content source. |

## Tier 2: Peer-reviewed research

- Journals only, read in **full text**, never from the abstract alone. Routes: the DOI page, open-access indexes for an author manuscript or open copy, the publisher's HTML. Record in the ledger where the full text was read.
- At the research stage, check open-access status first and prefer open papers of equal standing. Never assume a paper is open; verify it.
- A paper whose full text cannot be reached is not cited unless the reviewer supplies it. As a last resort, a claim may rest on the abstract only if the row says "abstract only" and the delivery lists it for the reviewer to accept or cut. When the full text was read, it has contradicted abstract-based sentences more than once (an effect that held only for a subgroup; a scale that was never analyzed; a finding that predicted severity, not the outcome named).
- Quote the statistic the paper gives with its population and qualifier. "3% lower odds of the outcome per one-point improvement, in a national sample of {population} (Author et al., year)" is a claim. "Studies show X causes Y" is not.
- **Minimums:** three peer-reviewed citations in every post, five or more on research-led posts. They bear on the question or they do not go in. For a product, pricing, or operations post, look for research on what the task costs the reader's business in time and money, and what the people doing it report.
- Every study must support its section's point about the reader. On a cost post, research about the end customer's ability to pay is off topic; research on what the business pays is on topic.
- Preprints, press releases about studies, and vendor-funded surveys are not Tier 2. If used at all, they are named as what they are.

## Tier 3: Named third parties

| Source | Why it counts | Caution |
|---|---|---|
| A named review with an editorial policy that tested the product | Engines already cite it; corroboration inside your page | It may earn commissions. Its praise and neutral findings may be used; its negative verdicts on `{Product}` do not go on the brand's surfaces. Name any award with its year; reopen the award page before use. |
| Competitor pricing and feature pages | Their own published figures | Open on the day. Compare like for like: check what each price bundles before computing a difference. |
| Government and professional bodies | Regulatory facts | Link the body's own page. |

## Not sources. Never carry a fact

- Software listicles and comparison aggregators.
- Review-site aggregates as fact (a single named review may be quoted as one user's opinion, labelled).
- Forums, social groups, Q&A sites. Their questions may be paraphrased as the kind of thing buyers ask; never quoted or attributed.
- Encyclopedias, blogging platforms, other vendors' blogs, AI-engine answers.
- Old company copy with unsourced numbers (put them in the do-not-publish queue).
- Anything the expert labelled a belief.

## The claim ledger

Built before drafting, delivered with the post. Format in `templates/claim-ledger.md`. Rules:

1. One row per fact. A sentence with two facts has two rows.
2. The excerpt is copied, not typed from memory.
3. "Date read" is the day the source was opened for this post.
4. Gate A fills the last column: supported / overstated (then fixed) / unsupported (then cut).
5. Write it so the reviewer could check it in five minutes.
6. A note in a row such as "already used in <post>" is an instruction, checked at Gate A.

## Citation style in the post

- **Research claims, both bylines:** an APA 7 in-text citation, "(Author et al., year)", "(Author & Author, year)", "(A et al., year; B et al., year)", before the period and **outside** the link text, in addition to the hyperlink on the finding. Every cited paper has a References entry, alphabetical, with DOI.
- **Balance (APA 7, section 8.1):** cite each study where it first comes up in a paragraph, on every sentence that links it, and again only when the text returns to it after a different study or quotes it. Sentences that carry on from the same study ("the trial", "the authors") do not repeat it. Each FAQ answer cites each study it uses once. The description cites its study once. Too few (a study link with no citation) and too many (a citation every sentence) are both failures.
- A sentence that states a study finding without a link still gets the citation; short lead-ins ("X did not help in one trial") and short FAQ answers that restate a finding count. A sentence that only qualifies the finding just cited ("The survey shows an association, not a cause.") needs none. Never put a citation on your own inference: it puts your words in the authors' mouths.
- An accurate claim without a source gets a citation found, never silently deleted.
- **Company, competitor, government facts:** attribution in words with the link.
- **Prices and competitor figures:** stated plainly with the source page linked; no "as of" dates and no read dates anywhere in the published text. The read date lives in the ledger.
- **Talk and call quotes:** name the show and the month; a private call is paraphrased as the person's position and marked for sign-off.
- Never narrate a study's mechanics before its finding ("In {year}, researchers published a survey of..."). Say what it found, link the finding.

## What to do when the fact is not there

1. Write the post from what is sourced.
2. Do not imply the missing fact. Do not write around it, and do not write a sentence about what a page does not say.
3. Put one question per missing fact in the delivery's open items, phrased so a one-line answer closes it.
4. When the answer arrives, add the row with "<person>, email, <date>" as the source and update the post.
