#!/usr/bin/env python3
"""Permutation control test for Modena Gallio->Dandini 4 April 1580 letter-only stream."""
import math
import pathlib
import random
import collections

HERE = pathlib.Path(__file__).resolve().parent
import decode


def score_italian_letters(seq, table):
    """Simple bigram log-likelihood proxy using Italian letter/bigram expectations from the decoded text's own marginals vs Italian prose priors."""
    # Standard Renaissance Italian character frequencies (vowels ~46%, top letters e,a,i,o,n,r,t,l,s,c,d)
    IT_FREQ = {
        'e': 0.117, 'a': 0.115, 'i': 0.110, 'o': 0.098, 'n': 0.070,
        'r': 0.065, 't': 0.060, 'l': 0.062, 's': 0.052, 'c': 0.045,
        'd': 0.038, 'u': 0.032, 'p': 0.030, 'm': 0.026, 'g': 0.017,
        'f': 0.012, 'b': 0.009, 'h': 0.008, 'z': 0.006, 'q': 0.005,
    }
    COMMON_BG = {
        'er', 're', 'en', 'ne', 'di', 'de', 'co', 'on', 'no', 'to', 'ta', 'la', 'le', 'li', 'in',
        'an', 'ra', 'ar', 'al', 'el', 'et', 'ri', 'ir', 'te', 'ti', 'si', 'se', 'st', 'nt', 'nd',
        'do', 'da', 'pa', 'pe', 'pr', 'ca', 'ch', 'he', 'io', 'ia', 'at', 'it', 'or', 'ro', 'so',
        'sa', 'ma', 'me', 'mi', 'mo', 'na', 'ni', 'es', 'is', 'os', 'as', 'un', 'il', 'ol', 'lo',
    }
    chars = [table[t] for t in seq if t in table]
    n = len(chars)
    ll = sum(math.log(IT_FREQ.get(c, 0.001)) for c in chars) / n
    bg_hit = sum(1 for a, b in zip(chars, chars[1:]) if (a + b) in COMMON_BG) / max(1, n - 1)
    return ll + 2.0 * bg_hit


def main():
    k = decode.load_key()
    letter_key = {c: v for c, v in k.items() if len(c) == 2 and len(v) == 1}
    seq = [t for t in decode.units() if t in letter_key]
    real_score = score_italian_letters(seq, letter_key)

    rng = random.Random(15800404)
    keys = sorted(letter_key.keys())
    vals = [letter_key[c] for c in keys]
    nulls = []
    for _ in range(1000):
        shuf = vals[:]
        rng.shuffle(shuf)
        tab = dict(zip(keys, shuf))
        nulls.append(score_italian_letters(seq, tab))
    mean = sum(nulls) / len(nulls)
    sd = (sum((x - mean) ** 2 for x in nulls) / len(nulls)) ** 0.5
    z = (real_score - mean) / sd if sd else 0.0
    p = (1 + sum(1 for x in nulls if x >= real_score)) / (len(nulls) + 1)
    print(f"Letter-only tokens: {len(seq)} ({len(set(seq))} distinct 2-digit codes)")
    print(f"Real score: {real_score:.4f} | Shuffled mean: {mean:.4f} sd: {sd:.4f} max: {max(nulls):.4f} | z={z:.2f} p={p:.4f}")
    assert z > 4.0 and p <= 0.001, (z, p)
    print("CONTROL OK")


if __name__ == "__main__":
    main()
