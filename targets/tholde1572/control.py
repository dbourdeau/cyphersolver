#!/usr/bin/env python3
"""Permutation control test for UB Marburg Mscr. 25 (1572) monoalphabetic substitution."""
import math
import pathlib
import random

HERE = pathlib.Path(__file__).resolve().parent
import decode

# Medieval Latin + Early New High German character/bigram priors
LA_FREQ = {
    'i': 0.115, 'e': 0.114, 'a': 0.095, 'u': 0.085, 't': 0.080, 's': 0.078,
    'r': 0.072, 'n': 0.068, 'o': 0.055, 'm': 0.052, 'c': 0.044, 'l': 0.036,
    'd': 0.030, 'p': 0.028, 'v': 0.020, 'g': 0.015, 'b': 0.014, 'f': 0.010, 'h': 0.008,
}
LA_BG = {
    'in', 'is', 'it', 'us', 'um', 'ur', 'er', 're', 'en', 'ne', 'nt', 'te', 'ti', 'ta', 'at',
    'tu', 'tr', 'ri', 'ar', 'ra', 'al', 'la', 'sa', 'as', 'se', 'es', 'or', 'ro', 'on', 'no',
    'an', 'na', 'ni', 'ci', 'ic', 'ca', 'ac', 'cu', 'uc', 'un', 'nu', 'ul', 'lu', 'ui', 'iu',
    'vi', 'iv', 'ng', 'gu', 'ge', 'pr', 'ru', 'ch', 'sc', 'st', 'et', 'li', 'ol', 'io', 'fe',
}


def score(word_toks, tab):
    total = 0.0
    n_ch = 0
    bg_hits = 0
    bg_tot = 0
    for toks in word_toks:
        chars = [tab[t] for t in toks if t in tab]
        for c in chars:
            total += math.log(LA_FREQ.get(c, 0.002))
            n_ch += 1
        for a, b in zip(chars, chars[1:]):
            bg_tot += 1
            if (a + b) in LA_BG:
                bg_hits += 1
    return (total / n_ch) + 2.0 * (bg_hits / max(1, bg_tot))


def main():
    k = decode.load_key()
    words = [toks for _, _, toks, _ in decode.load_words()]
    used = sorted({t for w in words for t in w if t in k})
    sub = {t: k[t] for t in used}
    real = score(words, sub)

    rng = random.Random(15720025)
    vals = [sub[t] for t in used]
    nulls = []
    for _ in range(1000):
        shuf = vals[:]
        rng.shuffle(shuf)
        nulls.append(score(words, dict(zip(used, shuf))))
    mean = sum(nulls) / len(nulls)
    sd = (sum((x - mean) ** 2 for x in nulls) / len(nulls)) ** 0.5
    z = (real - mean) / sd if sd else 0.0
    p = (1 + sum(1 for x in nulls if x >= real)) / (len(nulls) + 1)
    print(f"Tokens: {sum(len([t for t in w if t in sub]) for w in words)} ({len(used)} distinct signs)")
    print(f"Real: {real:.4f} | Shuffled mean: {mean:.4f} sd: {sd:.4f} max: {max(nulls):.4f} | z={z:.2f} p={p:.4f}")
    assert z > 4.0 and p <= 0.001, (z, p)
    print("CONTROL OK")


if __name__ == "__main__":
    main()
