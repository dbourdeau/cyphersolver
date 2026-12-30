#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Statistical null control for pereyaslavy1945.

Scores the period-7 date key [1, 2, 8, 1, 9, 4, 5] (12.8.1945) across all 48
enciphered letter words (290 unambiguous cipher letters, skipping '?' at S29
pos 6) from the 8 reports of UPA Company "Pereyaslavy I", using a Ukrainian
character bigram log-likelihood model trained strictly on the disjoint
clear-text Ukrainian prose of reading.md (outside ⟦...⟧).

Compares against:
  1. 5,000 random 7-digit Gronsfeld keys (each shift in 0..9)
  2. 5,000 random full-range period-7 keys (each shift in 0..32)
Reports both the two-era model (A33 for Nov 1945 - Feb 1946, A32 for Mar - Apr
1946) and single-alphabet sensitivity checks (pure A33 and pure A32).
"""
import math
import os
import random
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH33 = "абвгґдеєжзиіїйклмнопрстуфхцчшщюяь"
ALPH32 = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
KEY = [1, 2, 8, 1, 9, 4, 5]


def load_clear_corpus():
    with open(os.path.join(HERE, "reading.md"), encoding="utf-8") as fh:
        txt = fh.read()
    txt = txt.split("## Notes")[0]
    txt = re.sub(r"⟦[^⟧]+⟧", " ", txt)
    return "".join(c for c in txt.lower() if c in ALPH33)


def build_bigram_lm(corpus, alph):
    n = len(alph)
    idx = {c: i for i, c in enumerate(alph)}
    counts = [[0.5] * n for _ in range(n)]
    prev = None
    for ch in corpus:
        cur = idx.get(ch)
        if prev is not None and cur is not None:
            counts[prev][cur] += 1.0
        prev = cur
    return [[math.log(c / sum(row)) for c in row] for row in counts]


def load_letter_spans():
    spans = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            sid, loc, off, mode, ct = s.split("\t")
            if mode in ("32", "33"):
                spans.append((sid, int(off), mode, ct.lower()))
    return spans


def score_key(spans, key, lm33, lm32, single_alph=None):
    idx33 = {c: i for i, c in enumerate(ALPH33)}
    idx32 = {c: i for i, c in enumerate(ALPH32)}
    tot = 0.0
    n_bg = 0
    for _, off, mode, ct in spans:
        use33 = (single_alph == "33") or (single_alph is None and mode == "33")
        idx = idx33 if use33 else idx32
        lm = lm33 if use33 else lm32
        n = 33 if use33 else 32
        pt = [
            None if c == "?" else (idx[c] - key[(i + off) % len(key)]) % n
            for i, c in enumerate(ct)
        ]
        for a, b in zip(pt, pt[1:]):
            if a is not None and b is not None:
                tot += lm[a][b]
                n_bg += 1
    return tot / n_bg


def run_control(spans, lm33, lm32, single_alph=None, label="two-era (A33/A32)"):
    real_score = score_key(spans, KEY, lm33, lm32, single_alph=single_alph)
    rng = random.Random(19450812)
    trials = 5000

    c1 = [score_key(spans, [rng.randint(0, 9) for _ in range(7)], lm33, lm32, single_alph=single_alph) for _ in range(trials)]
    m1 = sum(c1) / trials
    sd1 = math.sqrt(sum((x - m1) ** 2 for x in c1) / trials)
    z1 = (real_score - m1) / sd1
    ex1 = sum(1 for x in c1 if x >= real_score)

    hi = 31 if single_alph == "32" else 32
    c2 = [score_key(spans, [rng.randint(0, hi) for _ in range(7)], lm33, lm32, single_alph=single_alph) for _ in range(trials)]
    m2 = sum(c2) / trials
    sd2 = math.sqrt(sum((x - m2) ** 2 for x in c2) / trials)
    z2 = (real_score - m2) / sd2
    ex2 = sum(1 for x in c2 if x >= real_score)

    print(f"[{label}] key={KEY} score={real_score:.4f}")
    print(f"  5,000 random 0..9 keys:  mean={m1:.4f}, sd={sd1:.4f}, max={max(c1):.4f}, z={z1:.2f}, exceed={ex1}/{trials}")
    print(f"  5,000 random 0..{hi} keys: mean={m2:.4f}, sd={sd2:.4f}, max={max(c2):.4f}, z={z2:.2f}, exceed={ex2}/{trials}")
    assert z1 > 5.0 and ex1 == 0, f"Control 1 failed ({label}): z={z1:.2f}, ex={ex1}"
    assert z2 > 5.0 and ex2 == 0, f"Control 2 failed ({label}): z={z2:.2f}, ex={ex2}"
    return real_score, m1, z1, ex1, m2, z2, ex2


def main():
    corpus = load_clear_corpus()
    lm33 = build_bigram_lm(corpus, ALPH33)
    lm32 = build_bigram_lm(corpus, ALPH32)
    spans = load_letter_spans()
    known_letters = sum(sum(1 for c in ct if c != "?") for _, _, _, ct in spans)
    print(f"Disjoint clear-text Ukrainian corpus: {len(corpus)} letters")
    print(f"Enciphered letter spans: {len(spans)} words, {known_letters} unambiguous letters (291 total incl. 1 '?' in S29)")
    run_control(spans, lm33, lm32, single_alph=None, label="two-era (A33/A32)")
    run_control(spans, lm33, lm32, single_alph="33", label="single-alphabet A33")
    run_control(spans, lm33, lm32, single_alph="32", label="single-alphabet A32")
    print("PASS: date key [1,2,8,1,9,4,5] separates decisively under all three models.")


if __name__ == "__main__":
    main()
