# Feedback ledger

Every edit from the `{subject-matter reviewer}`, the `{product owner}`, or the `{editor}` on a post, with the before, the after, and the rule it teaches. Appended in the same session the feedback arrives, never batched. Overrides every other file in a conflict. A reviewer's voice or product correction is promoted on first occurrence; any other pattern seen twice is promoted to `references/style-bans.md`, and a phrase also goes into `scripts/blog_lint.py` or its config.

## Entry format

```
### Entry NN · <date> · <post title> · <who> (<how: tracked changes, comments, chat>)
Comments classified: <post text / question / private note, one line each>
Before: "<verbatim>"
After: "<verbatim>"
Copyedit of their inserted text: <the fewest-word fixes made>
Rule: <one line, general enough to apply to the next post>
Derived pieces updated: <social article, caption, or none>
Promoted to: <style-bans / editor-rules / reviewer-checklist / fact-bank / lint / none>
```

Log every tracked change, however small, including the ones the editor would resolve without comment. Private notes are logged here and never pasted into a document.

## Principles carried in at build

- P01. **Accuracy before anything.** Every sentence can be defended from a listed source. Nothing is made up.
- P02. **Sources are the listed ones**, and they are listed in the delivery.
- P03. **The strategy is the anchor.** Every post moves the brand one step closer to being the cited answer.
- P04. **Optimization never costs prose.**
- P05. **The writing bar is the approved examples**, and only those.
- P06. **The brand's vocabulary** (words it never uses) is fixed by the reviewer.
- P07. **The reviewer reviews before anything publishes**; the publisher publishes from the delivered document.
- P08. **The expert's name is on the line.** Their writing must never read as generated or salesy, and always carries scientific citations.
- P09. **One page per question.**
- P10. **No generated imagery.**

## Rules learned (generalized from the original ledger; the logged sentences are not included)

### Titles, headings, structure
- A title the reviewer writes stands as theirs, even when it breaks a heading rule we apply to our own drafts. Likewise a signpost they write ("In this post, we'll explore") stays; we never generate one.
- A post that depends on a site page publishes the week after the page is live.
- Every delivery follows one fixed section order; everything of ours goes below a PUBLISHING NOTES line.
- About the author goes only on the expert's byline. When the reviewer asks for something that conflicts with a standing format rule, the editor decides.
- The CITATIONS block is built from this post's own References, never copied from another post's delivery document, and carries no dates or access history.
- Never rebuild a word-processor document body to accept changes; edit in place, then confirm every table survived.

### Accuracy and sources
- Nothing that reads as a limit on the expert's own competence, even when it paraphrases their own words.
- Competitor comparisons are like for like on what each price includes.
- Competitor pricing is reopened on the day; older posts that used a changed figure need the same check before they are linked again.
- An ownership or funding claim publishes only in the expert's written words.
- Every cited paper is read in full; full texts contradicted abstract-based sentences several times. Choose open-access research before drafting rather than retrofitting.
- A research section added to a product post reads as a bolt-on unless it sits directly before the section whose work it explains.
- When a cited result raises an obvious "why", the next sentence says what the source says about the reason; if it offers none, say so. Never supply your own hypothesis.
- Never write a vague containment claim ("does not leave", "stays inside") without naming exactly what stays where and a source; a claim about where data goes is security language.
- The expert's product statements in their edits are the source of truth for product behavior; a narrower marketing page is not a contradiction, only a page to update.
- A support article or feature page is not proof that a feature works as described; confirm behavior beyond the basic workflow before publishing it.
- Legal or regulatory text the reviewer writes is checked against the rule-setting body's own page; keep the body's own hedges ("usually") and its own name for a process.
- Never imply the product produces legally compliant documents when it offers a general template; add a disclaimer sentence on simplified summaries, local law, and professional review.
- An absolute word without a named rule-setting body is reworded, and the rule is applied to the whole post the same turn, including lines written from the reviewer's notes.
- A first-person sentence under the expert's byline needs a source that is the expert (their posts, calls, edits), never a study.

### Voice and writing
- The reviewer adds benefit language in their own edits; it stays as theirs, but we never generate that register.
- An opener, research paragraph, or FAQ answer that is "dry" is fixed by stating what it means for the reader first, then the numbers; never by adding flourishes the author would not write.
- In a case study under the expert's byline, the expert is the narrator: every section has a first-person sentence from their recorded positions or a marker for them to fill.
- When a reviewer cuts a worked example, cut the setup that only served it.
- When a reviewer's addition breaks a length limit, cut our words, not theirs.
- A banned word inside the reviewer's insertion is still cut, and the editor is told.
- Every product term the reviewer corrects (feature names, menu names, where a thing lives) goes into the fact bank and is the only wording from then on.
- A plan or contract line states flexibility the way the reviewer does (month to month, start or cancel any month).
- Feature lists carry counts and capacities, not security adjectives.

### Process
- A callout on one post in a batch is applied to every post in the batch the same day.
- Re-read each feedback message clause by clause and tick every clause off, including side requests ("check other claims", "many of these posts").
- When a correction redefines a term, search the post for every other use of that term.
- After applying feedback, proofread the whole post, recompute the read time, and check every Reference is cited.
- Passing the lint is not the opener, voice, and reviewer-rule check; run that sentence by sentence before the first delivery.
- Report cold-reader scores as they are; do not round up or bury them.
- When a returned file was edited outside your copy, diff it against your last delivered version and restore lost approved fixes.
- When the editor keeps a post, fix only the section named; offer other spots in the reply.
- Do not offer to drop a post already drafted and reviewed unless the editor asks.
- Every piece derived from a post gets the same feedback where the same text or fact appears.
