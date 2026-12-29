#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ciphertext-only key derivation for pereyaslavy1945.

Trains a Ukrainian character bigram model strictly on the disjoint clear-text
Ukrainian prose of the same eight reports (reading.md outside ⟦...⟧), then
searches candidate 7-digit Gronsfeld date keys (all dates 1944-1946 in
DMYYYY/DDMMYYYY formats, plus unconstrained 0..9 period-7 coordinate ascent)
over the 48 enciphered letter words in transcription.txt (skipping the single
ambiguous '?' glyph at S29 pos 6).

Recovers [1, 2, 8, 1, 9, 4, 5] (date 12.8.1945) as the unique #1 key across
both the 33-letter (Nov 1945 - Feb 1946) and 32-letter (Mar - Apr 1946) eras.
Run with --check to verify agreement with key.tsv.
"""
import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH33 = "абвгґдеєжзиіїйклмнопрстуфхцчшщюяь"
ALPH32 = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"


def load_clear_words():
    with open(os.path.join(HERE, "reading.md"), encoding="utf-8") as fh:
        txt = fh.read()
    txt = txt.split("## Notes")[0]
    txt = re.sub(r"⟦[^⟧]+⟧", " ", txt)
    clean = "".join(c if c in ALPH33 else " " for c in txt.lower())
    return [w for w in clean.split() if len(w) >= 2]


def build_bigram_lm(words, alph):
    syms = alph + "^$"
    n = len(syms)
    idx = {c: i for i, c in enumerate(syms)}
    counts = [[0.25] * n for _ in range(n)]
    for w in words:
        ww = "^" + "".join(c for c in w if c in idx) + "$"
        for a, b in zip(ww, ww[1:]):
            counts[idx[a]][idx[b]] += 1.0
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
        seq = [n] + pt + [n + 1]  # ^ + word + $
        for a, b in zip(seq, seq[1:]):
            if a is not None and b is not None:
                tot += lm[a][b]
                n_bg += 1
    return tot / n_bg


def recover_key():
    words = load_clear_words()
    lm33 = build_bigram_lm(words, ALPH33)
    lm32 = build_bigram_lm(words, ALPH32)
    spans = load_letter_spans()

    # 1. Exhaustive scan of all 7-digit calendar dates DD.M.YYYY / D.MM.YYYY in 1944-1946
    date_scores = []
    seen = set()
    for y in (1944, 1945, 1946):
        for m in range(1, 13):
            for d in range(1, 32):
                s = f"{d}{m}{y}"
                if len(s) == 7 and s not in seen:
                    seen.add(s)
                    k = [int(ch) for ch in s]
                    sc = score_key(spans, k, lm33, lm32)
                    date_scores.append((sc, s, k))
    date_scores.sort(reverse=True)

    # 2. Unconstrained 0..9 period-7 coordinate ascent from 60 random restarts
    rng = random.Random(19450812)
    best_ca = (-1e9, None)
    for _ in range(60):
        k = [rng.randint(0, 9) for _ in range(7)]
        cur = score_key(spans, k, lm33, lm32)
        improved = True
        while improved:
            improved = False
            for j in range(7):
                bv, bs = k[j], cur
                for v in range(10):
                    k[j] = v
                    sc = score_key(spans, k, lm33, lm32)
                    if sc > bs:
                        bs, bv = sc, v
                k[j] = bv
                if bs > cur:
                    cur = bs
                    improved = True
        if cur > best_ca[0]:
            best_ca = (cur, list(k))

    return date_scores[:5], best_ca


def main():
    top5, best_ca = recover_key()
    best_date_sc, best_date_str, best_date_key = top5[0]
    print("Top 5 7-digit calendar dates (1944-1946):")
    for sc, ds, dk in top5:
        print(f"  {ds} {dk}: {sc:.4f}")
    print(f"Best unconstrained 0..9 period-7 coordinate ascent: {best_ca[1]} ({best_ca[0]:.4f})")

    if "--check" in sys.argv:
        expected = []
        with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
            for line in fh:
                s = line.strip()
                if not s or s.startswith("#") or s.startswith("pos_mod_7\t"):
                    continue
                expected.append(int(s.split("\t")[2]))
        assert best_date_key == expected, f"Date scan recovered {best_date_key}, expected {expected}"
        assert best_ca[1] == expected, f"Coordinate ascent recovered {best_ca[1]}, expected {expected}"
        print(f"OK: ciphertext-only derivation uniquely recovers {expected} (12.8.1945), matching key.tsv.")


if __name__ == "__main__":
    main()
