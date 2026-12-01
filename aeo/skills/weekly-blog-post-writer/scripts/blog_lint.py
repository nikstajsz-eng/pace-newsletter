#!/usr/bin/env python3
"""blog_lint.py: deterministic checks for blog drafts written with the weekly-blog-post-writer method.

Brand-specific values (the CTA line, the trial link, the expert's byline, banned terms, fixed product
wording, sign-off phrases) live in lint_config.json next to this script. Any value still wrapped in
{braces} or left empty switches its check off, so the script runs before setup is finished.

Usage:
  python3 blog_lint.py DRAFT.md [--config lint_config.json] [--index content-index.md]
                       [--ledger claim-ledger.md] [--target-questions targets.txt] [--json]

Each issue is ERROR or WARN with a line number. Exit code 1 if any ERROR, else 0.
Judgment calls (voice, argument, whether a claim matches its source) are NOT checked here;
those are the gates in SKILL.md. Passing the lint is not passing the review.

Checks:
  dashes          em/en dashes or spaced hyphens used as punctuation (ERROR)
  emoji           any emoji (ERROR)
  banned          the editor's banned words and stock AI phrasings (ERROR; skipped inside References)
  callouts        phrases the editor has called out (ERROR)
  terms           words the brand never uses (ERROR; term_replacements)
  antithesis      "it's not X, it's Y" mirrors (ERROR)
  hedge_leadin    faux-thoughtful, soft-reveal, and summary lead-ins (ERROR)
  adverbs         atmospheric adverbs (ERROR)
  software_actor  software as the grammatical actor (ERROR)
  negative        possible negative statement about the brand's own product (WARN)
  capability_tense role + present-tense product verb; write "can" + verb (WARN)
  cite_missing    a sentence that links a study with no in-text citation "(Author et al., year)" (ERROR)
  cite_in_link    an in-text citation inside the link text (ERROR)
  cite_check      a paragraph with study wording and no citation anywhere in it (WARN)
  cite_repeat     the same citation repeated in one paragraph with no other study between (WARN)
  absence_claim   a sentence about what a page does not say (WARN)
  stacked_questions three or more questions in one paragraph (WARN)
  intro_length    too many words before the first H2 (WARN)
  antithesis_pair negated sentence answered by "They/It <verb> in" (WARN)
  aphorism_run    three or more sentences under nine words in one paragraph (WARN)
  figurative / gesture / in_the_way / scope_list / heading_figurative   vague figures of speech (WARN)
  real_noun       "real" + noun as an intensifier (ERROR)
  triads          rhythmic "X, Y, and Z" in a short sentence (WARN)
  questions       question headings that are not target questions; closing on a question (WARN/ERROR)
  h2_colon        "X: Y" colon-construction headings (ERROR)
  h2_banned       Key Findings / Conclusion / Final thoughts headings (ERROR)
  numbers         every figure within 160 characters of a source marker (ERROR)
  dates           price timestamps, read/retrieval dates, exact calendar dates in the body (ERROR)
  pronoun         gendered pronouns, generic use is banned; keep only for a named person (WARN)
  signoff         technical/security mechanism claims that need the product owner's sign-off (WARN)
  fixed_wording   old product wording the reviewer corrected (WARN)
  paid_only       paid-service-only help described without naming the paid service (WARN)
  oxford          list "A, B and C" without the Oxford comma (WARN)
  bio             About the author missing a required phrase (WARN)
  structure       About the author on the wrong byline, or the Tags line run into the description (ERROR)
  caps            a named method the reviewer wants capitalized, written lowercase (WARN)
  gloss           appositive gloss of a product term, ", the product's name for X," (WARN)
  excerpt         description above the Tags line longer than excerpt_max_chars (ERROR)
  disclaimer      no Disclaimer paragraph with the required words (ERROR); wrong placement (WARN)
  definitive      directive tone drawn from a named authority (WARN)
  absolutes       required/must/always/never/only/every/all with no rule-setting body named (WARN)
  tracked_change  doubled words left by a tracked-change merge (WARN)
  counts          a count stated in the H1, description, or meta, to recount against the body (WARN)
  notes_tone      dates, rule talk, or ledger ids inside the CITATIONS block (WARN)
  trial_link      a trial link without its tracking parameter (ERROR)
  cta             the trial line is not the fixed CTA sentence (WARN)
  references      in-text citations but no References section (ERROR)
  citations       fewer DOI references than the byline's minimum (ERROR)
  quotes          more than two quoted passages (ERROR)
  wordcount       sentence-length stats; low variation (WARN)
  duplicate       title overlap with the content index (WARN; needs --index)
  ledger          a [C<n>] marker with no ledger row (ERROR; needs --ledger)
  links           a link to a weak or banned source domain (ERROR)
  gap_marker      an unresolved [GAP: ...] marker (WARN)

Maintenance: when a run shows a missed phrase, a false positive, or a new editor ban, edit this
script or the config, rerun both fixtures (fixture_bad.md must fail every ERROR check it targets,
fixture_ok.md must pass with zero errors), and note the change in your own change log.
"""
import re, sys, json, argparse, statistics, os

MONTHS = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"

BANNED_WORDS = [
    r"\bshift(s|ed|ing)?\b", r"\bgap(s)?\b", r"\bleap(s)?\b", r"\bgains\b", r"\bsolid\b",
    r"\bpractical\b", r"\bclicked\b", r"the result was clear", r"\bactually matter",
    r"\bgame[- ]changer", r"\bseamless(ly)?\b", r"\brobust\b", r"\bstreamlined?\b", r"\bpurpose-built\b",
    r"\bintuitive\b", r"\bpowerful\b", r"\bcomprehensive\b", r"\ball-in-one\b", r"\bunlock\b",
    r"\bleverage\b", r"\belevate\b", r"\bempower(s|ing|ed)?\b", r"\bnavigate the\b", r"\bdelve\b",
    r"\bin today's\b", r"\bfast-paced\b", r"\bever-evolving\b", r"\blandscape\b", r"\btapestry\b",
    r"\bat the end of the day\b", r"\bthe bottom line\b", r"\bthe short version\b",
    r"\bsits at the intersection\b", r"\bthe future of\b", r"\bnobody is talking about\b",
    r"\beveryone knows\b", r"\bthe focus is simple\b", r"\bno speeches\b",
    r"\bunveil(ed|s)?\b", r"\bearmarked\b", r"\bslated\b", r"\bthrilled to\b", r"\bexcited to\b", r"\bdelighted to\b",
    r"\bresults like that\b", r"\bthis kind of thinking\b", r"\bworth a closer look\b",
    r"\byou're not alone\b", r"\blet's start a conversation\b",
]
CALLOUTS = [
    (r"\bwhat I (?:appreciated|loved|liked|valued|enjoyed) most\b|\b(?:nobody|no one) claimed\b|\b(?:had|has|have) (?:the whole|all the) answers?\b", "naming a virtue as the takeaway; state what the people did"),
    (r"\b(?:has|have|does|do|with) (?:two|three|four|\d+) jobs\b|\bthe job of (?:a|an|the|this|that)(?: \w+){1,3} is\b|\btwo things matter\b|\bcomes down to (?:two|three)\b", "count-and-list setup; state the requirement with a person as the actor"),
    (r"\bcomes? out of\b|\bcame out of\b", "never 'comes out of' for 'is based on'; name the source"),
    (r"\bhoping to hear from\b", "corporate 'hoping to hear from' register"),
    (r"\bshows? up\b|\bshowing up\b|\bshowed up\b", "never 'X shows up' for an emotion, problem, or topic; say what happens"),
    (r"\bwhat gets in the way of\b|\bwhat matters most to\b|\bthe challenges they face\b", "vague purpose clause"),
    (r"\bfirst build\b|\bthe first version\b", "internal shorthand the reader cannot decode; name the thing in full"),
    (r"\bIn this (?:article|post|piece|guide|blog)\b|\b(?:we|I)(?:'ll| will) (?:cover|explore|walk (?:you )?through|look at|dive into|break down)\b|\bread on\b|\bline-by-line\b", "no signposting; the headings say what the piece covers"),
    (r"\b(?:two|three|one) of (?:its|the|their) (?:four|three|five|six) (?:parts|modes|components|elements)\b|\bthe other (?:two|three)\b", "a subset of a set the reader has not been shown; name the whole set once"),
    (r"\b(?:that|which|what) (?:came|comes|come) up\b|\b(?:came|comes|come) up (?:most|again|repeatedly|often)\b|\b(?:themes?|answers?|findings?|reasons?) (?:that )?came back\b", "'came up' for findings is filler; name who said or found what"),
    (r"\bgets? quieter\b|\bgo(?:es|t)? quiet\b|\bfalls? silent\b|\bfell silent\b|\ba longer pause\b|\bthe (?:answer|room|line|silence) (?:gets|goes|grows|becomes|falls)\b", "atmospheric personification; say the plain thing"),
    (r"\bhas stayed with me\b|\bstayed with me\b|\bwhat stays with me\b|\bhas stuck with me\b", "memory-lingering lead-in; state the observation"),
    (r"\bwrote up\b|\bwrite-up\b|\blays? out\b", "do not describe the act of writing; use a plain verb"),
    (r"\bwe have no reason to dispute\b|\bmarked (it|us) down\b|\bcons list\b", "nothing negative about the brand's own product"),
    (r"\bin the words of\b|\bwe have not yet\b|\band we should\b|\bour (features|pricing) page (lists|says|adds|gives|describes)\b|\bthe features page (lists|says|adds|gives|describes)\b", "on the brand's own blog, describe the product plainly; never quote its own pages back at the reader"),
]
ANTITHESIS = [
    r"\bit'?s not (about )?[^.,;]{2,60},? it'?s\b", r"\bisn'?t (about )?[^.,;]{2,60},? it'?s\b",
    r"\bnot just [^.,;]{2,60},? but\b", r"\bnot (simply|merely|only) [^.,;]{2,60}\. It is\b",
    r"\bless about [^.,;]{2,60} and more about\b", r"\brather than [^.,;]{2,40}, it\b",
]
LEADINS = [
    r"\bhere'?s what'?s interesting\b", r"\bthe part i keep coming back to\b", r"\bthe thing is\b",
    r"\bwhat'?s interesting is\b", r"\bhere'?s the thing\b", r"\bthe truth is\b", r"\blet'?s be honest\b",
    r"\bthe reality is\b", r"\bsimply put\b", r"\bput simply\b", r"\bto be clear\b",
    r"\bthe key takeaway\b", r"\bkey findings\b", r"\bin summary\b", r"\bin conclusion\b",
]
ADVERBS = [r"\bquietly\b", r"\bsimply\b", r"\bgenuinely\b", r"\bmerely\b", r"\btruly\b", r"\bdeeply\b",
           r"\bremarkably\b", r"\bincredibly\b", r"\bprofoundly\b", r"\beffortlessly\b"]
REAL_NOUN = r"\breal (results|reviews|people|customers|teams|work|impact|change|difference|value)\b"
NUMBER = re.compile(r"(?<![A-Za-z#])(\$\s?\d[\d,]*(?:\.\d+)?|\d+(?:\.\d+)?\s?%|\b\d{1,3}(?:,\d{3})+\b|\b\d+(?:\.\d+)?\b)")
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F1E6-\U0001F1FF⭐⬆✅❌✔✨]")
APA = r"\((?:e\.g\., )?(?:(?:de|van|von|van der|van den|du|da|di|le|la) )?[A-Z][A-Za-z'\-]+(?: et al\.| (?:and|&) [A-Z][A-Za-z'\-]+)?, \d{4}[a-z]?(?:; [^)]*)?\)|\b[A-Z][A-Za-z'\-]+(?: et al\.| (?:and|&) [A-Z][A-Za-z'\-]+)? \(\d{4}[a-z]?\)"


def set_(v):
    """True when a config value is filled in (not empty, not a {placeholder})."""
    if v is None:
        return False
    if isinstance(v, str):
        return bool(v.strip()) and not (v.strip().startswith("{") and v.strip().endswith("}"))
    return bool(v)


def find(pattern, text, flags=re.I):
    return [(m.start(), m.group(0)) for m in re.finditer(pattern, text, flags)]


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def sentences(text):
    body = re.sub(r"^#.*$", "", text, flags=re.M)
    body = re.sub(r"\[[^\]]*\]\([^)]*\)", lambda m: m.group(0).split("]")[0][1:], body)
    body = re.sub(r"\s*\[[CD]\d+\]", "", body)
    body = re.sub(r"^\|.*$", "", body, flags=re.M)
    parts = re.split(r"(?:(?<=[.!?])|(?<=[.!?][\"”’)]))\s+(?=[A-Z\"“(])", body)
    return [p.strip() for p in parts if len(p.strip().split()) >= 3]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("draft")
    ap.add_argument("--config", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "lint_config.json"))
    ap.add_argument("--index")
    ap.add_argument("--ledger")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--target-questions", help="one target question per line; matching H2s are exempt from the question check")
    a = ap.parse_args()
    cfg = json.load(open(a.config, encoding="utf-8")) if os.path.exists(a.config) else {}
    text = open(a.draft, encoding="utf-8").read()
    issues = []

    def add(level, check, pos, snippet, note=""):
        issues.append({"level": level, "check": check, "line": line_of(text, pos) if pos is not None else None,
                       "snippet": snippet.strip()[:120], "note": note})

    def idx(*heads):
        return min([k for k in (text.find(h) for h in heads) if k >= 0] or [len(text)])

    refs0 = idx("## Sources", "## References")
    faq0 = text.find("## Frequently Asked Questions")
    refs1 = text.find("## Frequently Asked Questions", refs0) if refs0 < len(text) else len(text)
    if refs1 < 0:
        refs1 = len(text)
    notes_at = text.find("PUBLISHING NOTES")
    pub_end = notes_at if notes_at > 0 else len(text)
    body_only = text[:refs0]
    h2_at = text.find("\n## ")
    heading_spans = [(m.start(), m.end()) for m in re.finditer(r"^#{1,6} .*$", text, re.M)]
    expert = set_(cfg.get("expert_byline_marker")) and bool(re.search(re.escape(cfg["expert_byline_marker"]), text, re.I))

    # style bans
    for pos, s in find(r"[—–]|(?<!\n)(?<!^)[ \t]-[ \t]|\s--\s", text, 0):
        add("ERROR", "dashes", pos, text[max(0, pos-40):pos+40], "no em/en dashes or spaced hyphens as punctuation")
    for m in EMOJI.finditer(text):
        add("ERROR", "emoji", m.start(), text[max(0, m.start()-30):m.start()+30])
    for pat in BANNED_WORDS + [re.escape(w) for w in cfg.get("banned_words_extra", [])]:
        for pos, s in find(pat, text):
            if s.lower() == "gap" and text[pos-1:pos] == "[":
                continue
            if refs0 <= pos < refs1 or pos >= pub_end:
                continue
            add("ERROR", "banned", pos, text[max(0, pos-50):pos+60], f"banned: '{s}'")
    for pos, s in find(r"\[GAP:[^\]]*\]", text):
        add("WARN", "gap_marker", pos, s, "unresolved [GAP]; the post cannot publish until the fact is supplied and the line rewritten, or the line is removed")
    for pat, note in CALLOUTS:
        for pos, s in find(pat, text[:pub_end]):
            add("ERROR", "callouts", pos, text[max(0, pos-50):pos+60], note)
    for bad, good in (cfg.get("term_replacements") or {}).items():
        for pos, s in find(r"\b" + re.escape(bad) + r"\b", body_only):
            add("ERROR", "terms", pos, text[max(0, pos-50):pos+60], f"the brand says '{good}', not '{bad}' (quotes and reference titles excepted)")
    for pat in ANTITHESIS:
        for pos, s in find(pat, text[:pub_end]):
            add("ERROR", "antithesis", pos, text[max(0, pos-20):pos+90], "it's-not-X-it's-Y mirror")
    for pat in LEADINS:
        for pos, s in find(pat, text[:pub_end]):
            add("ERROR", "hedge_leadin", pos, text[max(0, pos-30):pos+70], "faux-thoughtful / soft-reveal / summary lead-in")
    for pat in ADVERBS:
        for pos, s in find(pat, text[:pub_end]):
            add("ERROR", "adverbs", pos, text[max(0, pos-40):pos+50], "atmospheric adverb")
    for pos, s in find(r"\b(the system|the software|the platform|the tool|the app)\s+(sends|scores|charts|handles|generates|reminds|tracks|lets|allows|automates|takes|does|carries|puts|shows|keeps)\b", text[:pub_end]):
        add("ERROR", "software_actor", pos, text[max(0, pos-40):pos+70], "software is never the actor; a person does the verb")
    for pos, s in find(r"\b(lacks|limited|utilitarian|not as deep|less customizable|falls short|weaker|missing from our)\b", body_only):
        add("WARN", "negative", pos, text[max(0, pos-60):pos+60], "possible negative statement about the brand's product; allowed only about a competitor or a study")
    for pos, s in find(r"\b(an?|the|each|every) (owner|manager|admin|administrator|user|member|customer|team lead|supervisor) (runs|reads|keeps|sets|sorts|views|syncs|opens|adds|builds|sends|schedules|assigns|manages)\b", body_only):
        add("WARN", "capability_tense", pos, text[max(0, pos-40):pos+70], "a product capability is what a person can do; write 'can' + verb unless this is history or a study finding")

    # citations
    study_link = r"\]\((?:https?://)?(?:dx\.)?[^)]*(?:" + cfg.get("study_link_pattern", r"doi\.org") + r")[^)]*\)"
    cite_end = idx("## References", "## Sources", "PUBLISHING NOTES")
    zones = [(0, cite_end)]
    if faq0 >= 0:
        zones.append((faq0, pub_end if pub_end > faq0 else len(text)))
    for z0, z1 in zones:
        zone = text[z0:z1]
        mask = re.sub(r"\[(?:[^\[\]\n]|\[[^\]\n]*\])*\]\([^)\n]*\)|\([^)\n]*\)|\b(?:e\.g|i\.e|et al|U\.S|vs|No|Dr|Ph\.D)\.|\d\.\d", lambda m: "x" * len(m.group(0)), zone)
        for sm in re.finditer(r"[^\n.!?]+[.!?]?", mask):
            sent = zone[sm.start():sm.end()]
            if not sent.strip() or sent.lstrip().startswith(("#", "|", "Tags:", "Target question", "URL slug", "**Disclaimer", "Disclaimer")):
                continue
            pos = z0 + sm.start()
            for lm in re.finditer(r"\[([^\]]*)\]\(", sent):
                if re.search(APA, lm.group(1)):
                    add("ERROR", "cite_in_link", pos + lm.start(), lm.group(0)[:90], "the in-text citation sits outside the link text, before the period")
            line_s = zone.rfind("\n", 0, sm.start()) + 1
            line_e = zone.find("\n", sm.end())
            para = zone[line_s:(line_e if line_e != -1 else len(zone))]
            if re.search(study_link, sent) and not re.search(APA, sent):
                add("ERROR", "cite_missing", pos, sent.strip()[:140], "every sentence that links a study carries '(Author et al., year)' before the period, outside the link text")
            elif not re.search(APA, para) and re.search(r"\b(?:study|studies|survey|surveyed|review of \d+|meta-analys\w+|researchers|respondents|cohort|odds of|were (?:more|less) likely)\b", sent, re.I):
                add("WARN", "cite_check", pos, sent.strip()[:140], "this paragraph has study wording and no citation anywhere; cite the study once where it first comes up, or confirm no sentence states a finding")
        for pm in re.finditer(r"[^\n]+", zone):
            p = pm.group(0)
            if p.lstrip().startswith(("#", "|", "- ", "Tags:", "**Disclaimer", "Disclaimer")):
                continue
            cits = list(re.finditer(r"\((?:e\.g\., )?[A-Za-z][^()\n]*?, \d{4}[a-z]?(?:; [^()\n]*?, \d{4}[a-z]?)*\)", p))
            for i in range(1, len(cits)):
                if cits[i].group(0) != cits[i - 1].group(0):
                    continue
                carry = re.split(r"(?<=[.!?])\s+", p[cits[i - 1].end():cits[i].start()])[-1]
                if re.search(study_link, carry) or re.search(r"[\"“]", carry):
                    continue
                add("WARN", "cite_repeat", z0 + pm.start() + cits[i].start(), carry.strip()[-110:] + " " + cits[i].group(0), "same study already cited earlier in this paragraph with no other study between; a sentence that carries on from it does not repeat the citation (APA 7, section 8.1)")

    # vague and generated patterns
    for pos, s in find(r"\bfree or otherwise\b|\b(lists|has|carries|offers|mentions) no \w+( \w+)? (seat|line|tier|plan|fee)\b|\bdoes not (list|mention)\b", body_only):
        add("WARN", "absence_claim", pos, text[max(0, pos-60):pos+60], "a sentence about what a page does not say is not information; cut it and send the question to the product owner")
    for pm in re.finditer(r"(?:^|\n\n)(?![#|>-])([^\n]+)", text[:pub_end]):
        if pm.group(1).count("?") >= 3 and pm.start(1) < (faq0 if faq0 > 0 else len(text)):
            add("WARN", "stacked_questions", pm.start(1), pm.group(1)[:100], "three or more questions in one paragraph; state the claim in one plain sentence")
    if h2_at > 0:
        hero = text.find("[Hero image]")
        start = hero + len("[Hero image]") if 0 <= hero < h2_at else 0
        intro = re.sub(r"^#.*$|^By .*$|^Tags:.*$|^.*" + re.escape(cfg.get("header_line_marker", "MIN READ")) + r".*$|\[[CD]\d+\]", "", text[start:h2_at], flags=re.M)
        n = len(intro.split())
        if n > int(cfg.get("intro_max_words", 160)):
            add("WARN", "intro_length", 0, intro[:80], f"{n} words before the first H2; the introduction is the scene and the thesis, about 100 to 120 words")
    for pos, s in find(r"\b(?:rarely|never|not|seldom|don't|doesn't|do not|does not)\b[^.!?]*[.!?]\s+(?:They|It|We|You|That|This) \w+ (?:in|at|on|with|because)\b", body_only):
        add("WARN", "antithesis_pair", pos, text[max(0, pos-40):pos+90], "negated sentence answered by 'They/It <verb> in'; state the claim once, attached to a fact")
    for pm in re.finditer(r"(?:^|\n\n)(?![#|>-])([^\n]+)", body_only):
        sents = [x for x in re.split(r"(?<=[.!?])\s+", re.sub(r"\s*\[[CD]\d+\]", "", pm.group(1))) if x.strip()]
        if sum(1 for x in sents if len(x.split()) < 9) >= 3:
            add("WARN", "aphorism_run", pm.start(1), pm.group(1)[:100], "three or more sentences under nine words in one paragraph reads as generated")
    for pos, s in find(r"\bI (?:practise|practice|do|use|run) \w+ myself\b|\bI do this every day\b", body_only):
        add("WARN", "invented_credential", pos, text[max(0, pos-40):pos+60], "invented personal framing; state the expert's standing the way their sourced bio does")
    for pos, s in find(r"\b(?:got|get|gets|getting|stood|stand|stands) in the way\b", body_only):
        add("WARN", "in_the_way", pos, text[max(0, pos-40):pos+60], "'got in the way' is filler; say what the obstacle was")
    for pos, s in find(r"\b(?:keep|kept|stay|stays|stayed|live|lives) (?:on|in) the calendar\b|\bat the table\b|\bon the ground\b|\bin the room where\b", body_only):
        add("WARN", "figurative", pos, text[max(0, pos-50):pos+60], "figure of speech standing in for a plain fact; say the literal thing")
    for pos, s in find(r"\bsomewhere to (?:ask|go|turn|look|start)\b|\bhas a \w+ behind it\b|\bnot \w+ing nothing\b|\bbelongs? next to\b|\bthe standing of\b|\b[A-Z]{2,}-shaped\b", body_only):
        add("WARN", "gesture", pos, text[max(0, pos-50):pos+60], "the sentence gestures at a fact instead of stating it; write the fact")
    for hm in re.finditer(r"^## (.+)$", text, flags=re.M):
        if re.search(r"\bis where \w+ lives\b|\bgets? booked\b|\bthe dangerous one\b|\bwhat one \w+ learned\b", hm.group(1), flags=re.I):
            add("WARN", "heading_figurative", hm.start(), hm.group(1), "an H2 is the reader's question or a plain claim, with the entity term in it")
    for pos, s in find(r":\s*(?:who|how|what|where|when|which)\b[^.!?\n]*,\s*(?:and )?(?:who|how|what|where|when|which)\b", body_only):
        add("WARN", "scope_list", pos, text[max(0, pos-60):pos+90], "agentless scope list after a colon; give the sentence an actor and a verb")
    for pos, s in find(REAL_NOUN, body_only):
        add("ERROR", "real_noun", pos, text[max(0, pos-30):pos+50], "'real' + noun intensifier")
    for sent in sentences(body_only):
        if re.search(r"\b(\w+(?: \w+){0,2}), (\w+(?: \w+){0,2}), and (\w+(?: \w+){0,2})\b", sent) and sent.count(",") == 2 and len(sent.split()) < 22:
            p = text.find(sent[:40])
            add("WARN", "triads", p if p >= 0 else None, sent, "possible triadic build; named lists are fine, rhythm triads are not")

    # headings
    targets = set()
    if a.target_questions:
        targets = {l.strip().lower().rstrip("?") for l in open(a.target_questions, encoding="utf-8") if l.strip()}
    for m in re.finditer(r"^(#{2,3})\s+(.+)$", text, re.M):
        h = m.group(2).strip()
        in_faq = faq0 >= 0 and m.start() > faq0
        if h.endswith("?") and h.lower().rstrip("?") not in targets and not in_faq:
            add("WARN", "questions", m.start(), h, "question heading that is not a target question; make it the reader's question or a plain claim")
        if (": " in h or h.endswith(":")) and m.start() < pub_end:
            add("ERROR", "h2_colon", m.start(), h, "colon-construction heading; write a plain claim or the reader's question")
        if re.match(r"(?i)^(key findings|conclusion|final thoughts|wrapping up|the bottom line|key takeaways)", h):
            add("ERROR", "h2_banned", m.start(), h, "no key-findings boxes and no conclusion headings")
    body = text.split("## References")[0]
    paras = [p for p in body.strip().split("\n\n") if p.strip() and not p.strip().startswith("#") and not p.strip().startswith("_") and not re.match(r"\**Disclaimer", p.strip())]
    if paras:
        last = paras[-1].strip()
        if last.endswith("?"):
            add("ERROR", "questions", text.find(last), last, "closes on a question")

    # numbers near sources
    trusted = "|".join(re.escape(d) for d in cfg.get("trusted_source_markers", []) if set_(d))
    src_marker = re.compile(r"(\[[CD]\d+\]|" + APA + r"|\[\d+\]|doi\.org|https?://" + ("|" + trusted if trusted else "") + ")")
    exempt_terms = "|".join(re.escape(t) for t in cfg.get("num_exempt_terms", []) if set_(t))
    num_exempt = re.compile(r"(H[1-6]|\b(?:19|20)\d\d\b|\b\d{1,2}:\d{2}\b|\d+ MIN RE" + ("|" + exempt_terms if exempt_terms else "") + ")")
    ref_start = max(text.find("## References"), text.find("## Sources"))
    for m in NUMBER.finditer(text[:pub_end]):
        if num_exempt.search(text[max(0, m.start()-8):m.end()+8]):
            continue
        if any(x <= m.start() <= y for x, y in heading_spans):
            continue
        if ref_start >= 0 and ref_start < m.start() < refs1:
            continue
        if not src_marker.search(text[max(0, m.start()-160):m.end()+160]):
            add("ERROR", "numbers", m.start(), text[max(0, m.start()-60):m.end()+60], f"figure '{m.group(0)}' has no source marker within 160 chars ([Cn], (Author, year), or a link)")

    # dates
    for m in re.finditer(r"\$\s?\d", body_only):
        ps = body_only.rfind("\n\n", 0, m.start()) + 2
        pe = body_only.find("\n\n", m.end())
        para = body_only[ps: pe if pe > 0 else len(body_only)]
        dm = re.search(r"(?i)\bas of\b|\bread (on |in full )?" + MONTHS + r" \d{1,2},? \d{4}|\bon " + MONTHS + r" \d{1,2},? \d{4}|\d{1,2}[-/]\d{1,2}[-/]\d{2,4}", para)
        if dm:
            add("ERROR", "dates", ps + dm.start(), para[max(0, dm.start()-50):dm.start()+60], "no price timestamps in the body; state the list price plainly and keep the read date in the claim ledger")
    for rm in re.finditer(r"(?:\bread (?:in full |on )?|\bRetrieved |\baccessed )" + MONTHS + r" \d{1,2},? \d{4}", text[refs0:pub_end], re.I):
        add("ERROR", "dates", refs0 + rm.start(), rm.group(0), "no read or retrieval dates in Sources or References; the read date lives in the claim ledger only")
    for cm in re.finditer(r"\b" + MONTHS + r" \d{1,2},? \d{4}", body_only):
        if any(x <= cm.start() <= y for x, y in heading_spans):
            continue
        add("ERROR", "dates", cm.start(), body_only[max(0, cm.start()-40):cm.end()+40], "no exact calendar dates in the body; name the source and the finding, drop the day")

    # pronouns, sign-off, fixed wording, paid-only
    for pm in re.finditer(r"\b(?:s?he|her(?:s|self)?|h(?:im|is)(?:self)?)\b", body_only, re.I):
        add("WARN", "pronoun", pm.start(), body_only[max(0, pm.start()-50):pm.end()+40], "no gendered pronoun for a generic person; use 'you', 'they', the plural, or repeat the noun. Keep only for a named person")
    for pat in cfg.get("signoff_patterns", []):
        for sm in re.finditer(pat, body_only, re.I):
            add("WARN", "signoff", sm.start(), body_only[max(0, sm.start()-50):sm.end()+40], "technical or security mechanism claim: cut before delivery unless the {product owner} has signed off on this exact sentence; list it for them to confirm and add back")
    for fw in cfg.get("fixed_wording", []):
        if isinstance(fw, dict) and set_(fw.get("pattern")):
            for fm in re.finditer(fw["pattern"], body_only, re.I):
                add("WARN", "fixed_wording", fm.start(), body_only[max(0, fm.start()-50):fm.end()+40], fw.get("note", "use the reviewer's corrected wording"))
    pname = cfg.get("paid_only_name")
    for pat in cfg.get("paid_only_patterns", []):
        if not set_(pat):
            continue
        for wm in re.finditer(r"[^.!?\n]*(?:" + pat + r")[^.!?\n]*[.!?]?", body_only, re.I):
            if set_(pname) and re.search(re.escape(pname), wm.group(0), re.I):
                continue
            add("WARN", "paid_only", wm.start(), wm.group(0).strip()[:160], "this help exists only with the paid service; name it in this sentence, or rewrite for the free default path")

    # Oxford comma
    stop = r"(?:the|a|an|i|we|you|they|s?he|it|this|that|these|those|while|from|then|so|but|which|who|when|where|if|on|in|at|to|for|of|with|by|as|is|are|was|were|be|any|their|our|h(?:is|er)|its|and|or|not|no)"
    for om in re.finditer(r"\b([\w'()-]+(?: [\w'()-]+)?), (?!" + stop + r"\b)([\w'()-]+(?: (?!and\b|or\b)[\w'()-]+)?) (and|or) (?!" + stop + r"\b)[\w'(]", body_only, re.I):
        if re.search(r"\b(?:and|or)\b", om.group(1), re.I) or om.group(1).endswith(")"):
            continue
        add("WARN", "oxford", om.start(), om.group(0)[:120], "Oxford comma always: 'A, B, and C'. Ignore if this is two clauses, not a list")

    # structure: About the author, Tags line, bio
    am = re.search(r"^#{1,3}\s*\**\s*About the author[^\n]*\n(.*?)(?=^#{1,3}\s|\Z)", text, re.I | re.M | re.S)
    if set_(cfg.get("expert_byline_marker")):
        if expert and not am:
            add("ERROR", "structure", None, "About the author", "expert byline: the post carries the expert's About the author block after the Disclaimer and before References")
        if am and not expert:
            add("ERROR", "structure", None, "About the author", "About the author goes only on posts under the expert's byline")
    if am:
        for ph in cfg.get("about_author_required_phrases", []):
            if set_(ph) and ph.lower() not in am.group(1).lower():
                add("WARN", "bio", am.start(), am.group(1).strip()[:100], f"About the author must include '{ph}'; paste the current block from the fact bank")
    for tm in re.finditer(r"Tags:", text[:pub_end]):
        ls = text.rfind("\n", 0, tm.start()) + 1
        if text[ls:tm.start()].strip(" *#>-"):
            add("ERROR", "structure", tm.start(), text[max(0, tm.start()-60):tm.end()+20], "the Tags line has run into the paragraph above it; Tags goes on its own line")
    rs = re.search(r"^#{1,3}\s*\**\s*References", body_only, re.I | re.M)
    for term in cfg.get("capitalized_terms", []):
        if not set_(term):
            continue
        for cm in re.finditer(r"\b" + re.escape(term.lower()) + r"\b", body_only):
            if cm.group(0) != term:
                add("WARN", "caps", cm.start(), cm.group(0), f"capitalize: '{term}' (reference titles keep their own case)")
    for gm in re.finditer(r",\s*(?:the|our) (?:product|software|platform|system|app)'s (?:name|term|word) for [^,.]+[,.]", body_only, re.I):
        add("WARN", "gloss", gm.start(), body_only[max(0, gm.start()-60):gm.end()+10], "state a product term in its own plain sentence, never as an appositive gloss")
    lines = text.splitlines()
    desc = ""
    for i, ln in enumerate(lines):
        if re.match(r"^\**Tags:", ln.strip(), re.I):
            prev = [l.strip() for l in lines[:i] if l.strip()]
            desc = prev[-1] if prev else ""
            lim = int(cfg.get("excerpt_max_chars", 240))
            if len(desc) > lim:
                add("ERROR", "excerpt", None, desc[:80], f"description/Excerpt is {len(desc)} characters; the limit is {lim}")
            break

    # disclaimer
    disc = re.search(r"^\**Disclaimer:?\**:?(.*)$", text, re.M | re.I)
    kws = [k for k in cfg.get("disclaimer_keywords", ["legal"]) if set_(k)]
    if not disc or not all(w.lower() in disc.group(1).lower() for w in kws):
        add("ERROR", "disclaimer", None, "", f"every post needs a paragraph starting 'Disclaimer:' that names {', '.join(kws)} guidance it does not provide")
    elif h2_at > 0 and disc.start() < h2_at:
        add("WARN", "placement", disc.start(), disc.group(0)[:80], "the Disclaimer is the last paragraph of the body, after the CTA line, not at the top")
    elif any(0 < text.find(h) < disc.start() for h in ("## References", "## Frequently Asked Questions", "## About the author")):
        add("WARN", "placement", disc.start(), disc.group(0)[:80], "the Disclaimer sits after the body's last paragraph, before About the author, References, and the FAQ")

    # tone and absolutes
    auth = "|".join(re.escape(x) for x in cfg.get("authority_names", []) if set_(x))
    pat = (r"\b(?:" + auth + r")\b[^.\n]{0,60}\b(?:requires?|mandates?|says you must|you must|you should|you need to)\b|" if auth else "") + r"\b(?:you|owners?|managers?|teams?|companies|businesses) (?:must|should|need to|are required to)\b"
    for m in re.finditer(pat, body_only, re.I):
        add("WARN", "definitive", m.start(), body_only[max(0, m.start()-50):m.end()+60], "soften definitive recommendations: report what the source says, then 'an owner may consider'")
    prose = re.sub(r"## References.*?(?=\n## |\Z)", "", text[:pub_end], flags=re.S)
    prose = re.sub(r"^(?:\||#).*$", "", prose, flags=re.M)
    bodies = [b for b in cfg.get("rule_setting_bodies", []) + cfg.get("authority_names", []) if set_(b)]
    named_rule = re.compile(r"\b(?:" + "|".join(re.escape(b) for b in bodies) + r")", re.I) if bodies else re.compile(r"(?!x)x")
    for sm in re.finditer(r"[^.!?\n]*\b(?:required|requires?|must|always|never|mandatory)\b[^.!?\n]*[.!?]?", prose, re.I):
        s = sm.group(0).strip()
        if s and not named_rule.search(s) and not s.lstrip("*").lower().startswith("disclaimer"):
            add("WARN", "absolutes", max(text.find(s[:40]), 0), s, "'required', 'must', 'always', 'never' need the rule-setting body named in the sentence; otherwise 'commonly expected' or 'best practice'. A sourced product fact or a finding attributed to its study may stay")
    for sm in re.finditer(r"[^.!?\n]*\b(?:only|every|all)\b[^.!?\n]*[.!?]?", prose, re.I):
        s = sm.group(0).strip()
        if s and not named_rule.search(s) and re.search(r"\b(?:need|needs|needed|requires?|required|should|has to|have to)\b", s, re.I):
            add("WARN", "absolutes", max(text.find(s[:40]), 0), s, "'only', 'every', 'all' in a sentence about who must do what is an absolute; name the source or soften")
    for m in re.finditer(r"\b([A-Za-z]+) \1\b", prose, re.I):
        add("WARN", "tracked_change", max(text.find(m.group(0)), 0), prose[max(0, m.start()-40):m.end()+40], "doubled word, likely a tracked-change leftover")
    h1 = next((l for l in lines if l.startswith("# ")), "")
    meta = [l for l in lines if re.match(r"\s*(?:\*\*)?Meta (?:title|description)", l, re.I)]
    for lab, s in [("H1", h1), ("description", desc)] + [("meta", l) for l in meta]:
        for m in re.finditer(r"\b(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\d{1,2}) [a-z]+s\b", s, re.I):
            add("WARN", "counts", None, f"{lab}: {m.group(0)}", "a count in the title, description, or meta is recounted against the body after every revision")
    c0 = text.find("### CITATIONS")
    if c0 > 0:
        c1 = text.find("PUBLISHING NOTES", c0)
        cb = text[c0:c1 if c1 > 0 else len(text)]
        for m in re.finditer(r"\bminimum\b|\bmeets?\b|\b" + MONTHS + r" \d{1,2}\b|\brule\b|\bledger\b|\bC\d{1,3}\b|\breplaced\b|\badded\b|\bcold read\b|\bunused\b|\brows?\b", cb, re.I):
            add("WARN", "notes_tone", c0 + m.start(), cb[max(0, m.start()-50):m.end()+50], "the CITATIONS block is read by the reviewers: list the papers that ended up in the post and nothing about dates, rules, or what changed")

    # CTA and tracking
    tmark = cfg.get("trial_link_marker")
    if set_(tmark):
        for m in re.finditer(re.escape(tmark) + r"[^)\s\"']*", text[:pub_end]):
            if cfg.get("tracking_param", "utm_content=") not in m.group(0):
                add("ERROR", "trial_link", m.start(), m.group(0), "every trial link is unique to its post and carries its tracking parameter; never the bare URL")
        cta = cfg.get("cta_line")
        if set_(cta):
            for ln in text[:pub_end].splitlines():
                if tmark not in ln:
                    continue
                plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", ln).strip().strip("*").strip()
                if plain != cta.strip():
                    add("WARN", "cta", text.find(ln), plain[:160], "the CTA line is always the fixed sentence in lint_config.json, word for word; no post-specific CTA")

    # references, citation minimums, quotes
    if re.search(r"\((?!" + MONTHS + r")[A-Z][A-Za-z'\-]+(?: et al\.)?,? \d{4}\)", text) and "## References" not in text and "## Sources" not in text:
        add("ERROR", "references", None, "", "in-text citations present but no '## References' section")
    refs = text[ref_start:refs1] if ref_start >= 0 else ""
    dois = set(re.findall(r"10\.\d{4,9}/[^\s\]\)>]+", refs))
    need = int(cfg.get("citation_min_expert" if expert else "citation_min_company", 3))
    if len(dois) < need:
        add("ERROR", "citations", None, "", f"{len(dois)} peer-reviewed reference(s) with a DOI; minimum {need} for this byline, each bearing on the question and read in full text")
    qcount = len(re.findall(r"[\"“][^\"”]{3,}[\"”]", body))
    if qcount > 2:
        add("ERROR", "quotes", None, "", f"{qcount} quoted passages; paraphrase, at most two quotations per post, only where the exact words are the point")

    # stats
    sents = sentences(body)
    lens = [len(s.split()) for s in sents]
    words = len(re.findall(r"\b\w+\b", body))
    stats = {"words": words, "sentences": len(sents),
             "mean_len": round(statistics.mean(lens), 1) if lens else 0,
             "stdev_len": round(statistics.pstdev(lens), 1) if lens else 0,
             "longest": max(lens) if lens else 0}
    if lens and stats["stdev_len"] < 6:
        add("WARN", "wordcount", None, "", f"low sentence-length variation (stdev {stats['stdev_len']}); reads machine-made")

    # duplicate, ledger, links
    if a.index:
        ix = open(a.index, encoding="utf-8").read().lower()
        t = re.search(r"^#\s+(.+)$", text, re.M)
        if t:
            toks = [w for w in re.findall(r"[a-z0-9]+", t.group(1).lower()) if len(w) > 3 and w not in {"with", "that", "from", "your", "what", "this", "best", "does", "which"}]
            for line in ix.splitlines():
                if line.startswith("|"):
                    hit = sum(1 for w in toks if w in line)
                    if toks and hit / len(toks) >= 0.6:
                        add("WARN", "duplicate", None, line.strip()[:120], f"title shares {hit}/{len(toks)} key words with an existing piece; update that page or pick a different question")
    markers = sorted(set(re.findall(r"\[[CD](\d+)\]", text)), key=int)
    if a.ledger:
        led = open(a.ledger, encoding="utf-8").read()
        for n in markers:
            if not re.search(rf"^\|\s*[CD]{n}\s*\|", led, re.M):
                add("ERROR", "ledger", None, f"[C{n}]", "claim marker has no ledger row")
    elif markers:
        add("WARN", "ledger", None, "", f"{len(markers)} claim markers present; run with --ledger to verify")
    weak = [d for d in cfg.get("weak_domains", []) if set_(d)]
    for m in re.finditer(r"https?://[^\s)\]]+", text):
        if any(d.lower() in m.group(0).lower() for d in weak):
            add("ERROR", "links", m.start(), m.group(0), "link to a weak or banned source domain")

    errors = [i for i in issues if i["level"] == "ERROR"]
    out = {"file": a.draft, "stats": stats, "errors": len(errors), "warnings": len(issues) - len(errors), "issues": issues}
    if a.json:
        print(json.dumps(out, indent=1))
    else:
        print(f"{a.draft}: {words} words, {len(sents)} sentences, mean {stats['mean_len']} / stdev {stats['stdev_len']} / longest {stats['longest']}")
        print(f"ERRORS {len(errors)}  WARNINGS {len(issues)-len(errors)}")
        for i in issues:
            ln = f"L{i['line']}" if i["line"] else "--"
            print(f"  [{i['level']}] {i['check']:14} {ln:>5}  {i['snippet']!r}  {i['note']}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
