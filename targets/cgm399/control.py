#!/usr/bin/env python3
"""Null control for Cgm 399: 2,000 random permutations of the 21 Ashkenazi Hebrew signs."""
import math, pathlib, random

HERE = pathlib.Path(__file__).resolve().parent

COMMON_BIGRAMS = {
    "en", "er", "ch", "de", "ei", "in", "te", "nd", "ie", "ge", "st", "an", "be", "un",
    "es", "re", "he", "ne", "sc", "se", "di", "au", "ng", "li", "ni", "ai", "ar", "rt",
    "ha", "on", "si", "em", "or", "ra", "le", "it", "am", "me", "nt", "ht", "el", "to",
    "ta", "ro", "oc", "ul", "fr", "pr", "kr", "tr", "bu", "bo", "bi", "ue", "eu", "ma",
    "ka", "ki", "mi", "ri", "so", "su", "pa", "pi", "no", "wa", "we", "wi", "wu", "sh",
    "hs", "ns", "rs", "ts", "as", "is", "os", "us", "al", "il", "ol", "la", "lo", "lu",
    "na", "nu", "da", "do", "du", "ba", "br", "dr", "gr", "sp", "sw", "zw", "pf", "ck",
    "za", "zi", "zb", "lz", "fe", "fa", "gl", "pl", "bl", "sa", "ap", "pt", "ub", "um",
}


def load_data():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if line.strip():
            c = line.split("\t")
            key[c[0]] = c[1]
    words = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if s and not s.startswith("#") and not s.startswith("@ "):
            words.append(s.split())
    return key, words


def score_mapping(mapping, words):
    hits = 0
    total = 0
    for w in words:
        s = "".join(mapping[t] for t in w)
        for i in range(len(s) - 1):
            total += 1
            if s[i : i + 2] in COMMON_BIGRAMS:
                hits += 1
    return hits / total if total else 0.0


def main():
    key, words = load_data()
    real = score_mapping(key, words)
    rng = random.Random(20261229)
    signs = list(key.keys())
    vals = list(key.values())
    n = 2000
    nulls = []
    ge = 0
    for _ in range(n):
        perm = vals[:]
        rng.shuffle(perm)
        sc = score_mapping(dict(zip(signs, perm)), words)
        nulls.append(sc)
        if sc >= real:
            ge += 1
    mean = sum(nulls) / n
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / n)
    z = (real - mean) / sd if sd else 0.0
    print(f"real={real:.4f} null_mean={mean:.4f} null_sd={sd:.4f} z={z:.2f} exceedances={ge}/{n}")


if __name__ == "__main__":
    main()
