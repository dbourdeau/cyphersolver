#!/usr/bin/env python3
"""Unbiased offline statistical control for wardept1872 using lang/corpora/en-gutenberg.txt and lang/lm.py.

Scores the raw routed words (with ZERO codebook substitutions and ZERO hardcoded target words)
using two external English scorers from the repository's lang/ package:
  1. Word-bigram log-probability built directly from lang/corpora/en-gutenberg.txt (~2.94M words).
  2. Character 5-gram score from lang/lm.py (en-modern, order 5, spaces=True).

Tests all 41 telegrams' recovered routes combined (and individually) against:
  - Test 1 (column route & direction null): 1,000 random column permutations and up/down directions
    at each telegram's exact grid dimensions (R x K).
  - Test 2 (whole-word permutation null): 1,000 random permutations of each telegram's grid words.

Run from repository root:
    python3 targets/wardept1872/control.py
"""
import collections
import importlib.util
import math
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import corpora, lm  # noqa: E402

_spec = importlib.util.spec_from_file_location("wardept1872_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def build_word_bigram_lm():
    raw = corpora.text(["en-gutenberg"])
    words = re.findall(r"[a-z]+", raw.lower())
    unigrams = collections.Counter(words)
    bigrams = collections.Counter(zip(words, words[1:]))
    total = len(words)
    vocab = len(unigrams)

    def logp(w1, w2):
        p2 = (unigrams[w2] + 0.5) / (total + 0.5 * vocab)
        c1 = unigrams[w1]
        if c1 == 0:
            return math.log(p2)
        c12 = bigrams.get((w1, w2), 0)
        return math.log((c12 + p2) / (c1 + 1.0))

    return logp, total, vocab, len(bigrams)


def apply_simple_route(body, ncols, route):
    rows = [body[i : i + ncols] for i in range(0, len(body), ncols)]
    out = []
    for col1, direction in route:
        col = [r[col1 - 1] for r in rows]
        out.extend(col if direction == "d" else col[::-1])
    return out


def score_word_bg(seq, logp):
    ws = [w.lower() for w in seq if w.isalpha()]
    return sum(logp(a, b) for a, b in zip(ws, ws[1:])) / max(1, len(ws) - 1)


def score_char_lm(seq, model, scheme):
    return model.per_char(lm.norm(" ".join(seq), scheme, spaces=True))


def zscore(val, sample):
    mu = sum(sample) / len(sample)
    sd = math.sqrt(sum((x - mu) ** 2 for x in sample) / len(sample))
    z = (val - mu) / sd if sd > 0 else float("inf")
    beats = sum(1 for x in sample if x >= val)
    return mu, sd, z, beats


def main():
    logp, n_words, n_vocab, n_bigrams = build_word_bigram_lm()
    spec = lm.registry()[0]["en-modern"]
    scheme = spec["norm"]
    char_lm = lm.load("en-modern", order=5, spaces=True)

    routes, _ = _d.load_key()
    rng = random.Random(18741029)

    print(f"External word-bigram LM: en-gutenberg ({n_words:,} words, {n_vocab:,} types, {n_bigrams:,} bigrams)")
    print("Companion character LM:  en-modern (order 5, spaces=True, lang/lm.py)")
    print("Note: raw routed cipher words scored directly with zero codebook substitutions.")
    print()

    tot_real_bg = 0.0
    tot_real_ch = 0.0
    null_col_bg = [0.0] * 1000
    null_col_ch = [0.0] * 1000
    null_wrd_bg = [0.0] * 1000
    null_wrd_ch = [0.0] * 1000

    for doc_id in _d.DOCS:
        toks = _d.load_tokens(doc_id)
        indicator = toks[0]
        body = toks[1:]
        ncols, rstr = routes[indicator]
        nrows, _, real_seq = _d.apply_route_spec(body, ncols, rstr)
        r_bg = score_word_bg(real_seq, logp)
        r_ch = score_char_lm(real_seq, char_lm, scheme)
        tot_real_bg += r_bg
        tot_real_ch += r_ch

        c_bg, c_ch = [], []
        cols = list(range(1, ncols + 1))
        for i in range(1000):
            perm = cols[:]
            rng.shuffle(perm)
            dirs = [rng.choice(("d", "u")) for _ in range(ncols)]
            seq = apply_simple_route(body, ncols, list(zip(perm, dirs)))
            sb = score_word_bg(seq, logp)
            sc = score_char_lm(seq, char_lm, scheme)
            c_bg.append(sb)
            c_ch.append(sc)
            null_col_bg[i] += sb
            null_col_ch[i] += sc

        w_bg, w_ch = [], []
        for i in range(1000):
            shuf = body[:]
            rng.shuffle(shuf)
            sb = score_word_bg(shuf, logp)
            sc = score_char_lm(shuf, char_lm, scheme)
            w_bg.append(sb)
            w_ch.append(sc)
            null_wrd_bg[i] += sb
            null_wrd_ch[i] += sc

        _, _, zcb, bcb = zscore(r_bg, c_bg)
        _, _, zwb, bwb = zscore(r_bg, w_bg)
        print(
            f"{doc_id:8s} ({indicator:9s} {nrows:2d}x{ncols:2d}) | "
            f"col-null bg z={zcb:5.2f} ({bcb:3d}/1000) | word-perm bg z={zwb:5.2f} ({bwb:3d}/1000)"
        )

    print()
    _, _, zcb, bcb = zscore(tot_real_bg, null_col_bg)
    _, _, zcc, bcc = zscore(tot_real_ch, null_col_ch)
    _, _, zwb, bwb = zscore(tot_real_bg, null_wrd_bg)
    _, _, zwc, bwc = zscore(tot_real_ch, null_wrd_ch)
    print(f"COMBINED ({len(_d.DOCS)} telegrams):")
    print(f"  Test 1 (fixed-grid random column routes, 1,000 trials): word-bigram z = {zcb:.2f} (beats {bcb}/1000); char 5-gram z = {zcc:.2f} (beats {bcc}/1000)")
    print(f"  Test 2 (whole-word permutations, 1,000 trials):         word-bigram z = {zwb:.2f} (beats {bwb}/1000); char 5-gram z = {zwc:.2f} (beats {bwc}/1000)")


if __name__ == "__main__":
    main()
