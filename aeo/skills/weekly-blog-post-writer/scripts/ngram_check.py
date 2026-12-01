#!/usr/bin/env python3
"""ngram_check.py: Gate E helper. Reports runs of N or more words shared between a draft and one or
more reference texts (the approved example posts, the live blog posts, the expert's own writing, a
source excerpt, a competitor page).

Why: approved posts are models for the moves, never a quarry for sentences. A batch that reuses
sentences from the examples (an anecdote word for word, a stock close) reads as generated.

Rule of thumb: any run of 7 or more words outside product names, prices, named instruments, quotes,
and the fixed blocks (Disclaimer, About the author, CTA line) is rewritten in fresh words. Short price
boilerplate may stay. Add allowed phrases to "ngram_allow" in lint_config.json.

Usage: python3 ngram_check.py DRAFT.md ref1.txt [ref2.txt ...] [--n 5] [--config lint_config.json]
Reference texts: the saved live pages with tags stripped, or the approved posts pasted to files.
The draft's References section is skipped."""
import re, sys, os, json


def words(text):
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"\[C\d+\]", " ", text)
    text = re.sub(r"[^A-Za-z0-9$%'.]+", " ", text)
    return [w.lower().strip(".'") for w in text.split() if w.strip(".'")]


def body(text):
    i = text.find("## References")
    return text[:i] if i > 0 else text


def main():
    argv = sys.argv[1:]
    n = 5
    cfg_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lint_config.json")
    if "--n" in argv:
        i = argv.index("--n"); n = int(argv[i + 1]); del argv[i:i + 2]
    if "--config" in argv:
        i = argv.index("--config"); cfg_path = argv[i + 1]; del argv[i:i + 2]
    if len(argv) < 2:
        print(__doc__); sys.exit(2)
    allow = {"frequently asked questions", "this post is for general information only", "min read by"}
    if os.path.exists(cfg_path):
        cfg = json.load(open(cfg_path, encoding="utf-8"))
        allow |= {a.lower() for a in cfg.get("ngram_allow", []) if a and not a.startswith("{")}
        cta = cfg.get("cta_line", "")
        if cta and not cta.startswith("{"):
            allow.add(" ".join(words(cta)))
    dw = words(body(open(argv[0], encoding="utf-8").read()))
    total = 0
    for p in argv[1:]:
        rw = words(open(p, encoding="utf-8", errors="ignore").read())
        grams = {}
        for i in range(len(rw) - n + 1):
            grams.setdefault(tuple(rw[i:i + n]), i)
        hits, i = [], 0
        while i <= len(dw) - n:
            g = tuple(dw[i:i + n])
            if g in grams:
                j, k = i + n, grams[g] + n
                while j < len(dw) and k < len(rw) and dw[j] == rw[k]:
                    j += 1; k += 1
                run = " ".join(dw[i:j])
                if not any(a in run and j - i <= len(a.split()) + 1 for a in allow):
                    hits.append((j - i, run))
                i = j
            else:
                i += 1
        total += len(hits)
        print(f"== {p}: {len(hits)} runs of {n}+ words")
        for m, run in sorted(hits, reverse=True):
            print(f"  [{m}] {run}")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
