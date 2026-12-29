#!/usr/bin/env python3
"""Statistical controls for estrada1932 (UNM 8336 p. 27, catalogue 11829).

Tests the key output against 1,000 random keys on the 85 tokenized units and 1,000 letter-shuffles
using a Spanish 4-gram model built solely from the repository's committed lang/lexicons/es.json.gz.
"""
import gzip
import json
import math
import random
import sys
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import decode  # noqa: E402


def build_q4():
    lex = json.load(gzip.open(ROOT / "lang/lexicons/es.json.gz", "rt", encoding="utf-8"))
    words, weights = [], []
    for w, f in lex.items():
        n = "".join(ch for ch in unicodedata.normalize("NFD", w.upper()) if "A" <= ch <= "Z")
        if n and f > 3:
            words.append(n)
            weights.append(f)
    rnd = random.Random(1)
    sample = "".join(rnd.choices(words, weights, k=250000))
    q4 = Counter(sample[i : i + 4] for i in range(len(sample) - 3))
    tot = sum(q4.values())
    fl = math.log(0.01 / tot)
    l4 = {k: math.log(v / tot) for k, v in q4.items()}
    return l4, fl


def score4(s, l4, fl):
    return sum(l4.get(s[i : i + 4], fl) for i in range(len(s) - 3)) / (len(s) - 3)


def main():
    l4, fl = build_q4()
    per_group, stream = decode.decode_all()
    toks = [t for _, ts, _ in per_group for t in ts]
    uniq = sorted(set(toks))
    sc_real = score4(stream, l4, fl)

    rnd = random.Random(1932)
    alpha = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    rand_keys = []
    for _ in range(1000):
        arr = alpha[:]
        rnd.shuffle(arr)
        mp = dict(zip(uniq, arr))
        rand_keys.append(score4("".join(mp[t] for t in toks), l4, fl))

    shuf_text = []
    key = decode.load_key()
    for _ in range(1000):
        st = toks[:]
        rnd.shuffle(st)
        shuf_text.append(score4("".join(key[t] for t in st), l4, fl))

    print(f"estrada1932 strict key output ({len(stream)} letters): 4-gram score = {sc_real:.4f}")
    print(f"1,000 random keys on same 85 tokens: max = {max(rand_keys):.4f}, mean = {sum(rand_keys)/len(rand_keys):.4f}")
    print(f"1,000 shuffles of ciphertext under same key: max = {max(shuf_text):.4f}, mean = {sum(shuf_text)/len(shuf_text):.4f}")
    assert sc_real > max(rand_keys) + 2.0
    assert sc_real > max(shuf_text) + 2.0
    print("PASS: key output clears both 1,000-trial nulls by > 2.0 log-prob/letter.")


if __name__ == "__main__":
    main()
