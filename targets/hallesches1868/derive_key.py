"""Find the key from the cipher text alone: simulated annealing over all one-to-one alphabets of 25 letters (no j),
scored with the German letter model de-modern of lang/ (order 4, with word spaces). The solver knows the word
divisions and nothing else: no order of the alphabet, no word.

    python derive_key.py           prints the best texts and how many letters of the key file they give
    python derive_key.py --check   also fails if fewer than 0.90 of the signs agree with the key"""
import math
import random
import sys

import numpy as np

import decode as d

sys.path.insert(0, str(d.H.parents[1]))
from lang import lm  # noqa: E402

M = lm.load("de-modern", order=4, spaces=True)
AL = "abcdefghiklmnopqrstuvwxyz"
CODE = {c: int(M.encode(c)[0]) for c in AL + " "}
STARTS, STEPS = 200, 6000


def solve(words, seed=1):
    types = sorted({t for w in words for t in w})
    ix = {t: i for i, t in enumerate(types)}
    seq = np.array([-1] + [x for w in words for x in [ix[t] for t in w] + [-1]])
    rng, found = random.Random(seed), {}

    def score(p):
        return float(M.score_idx(np.array([CODE[c] for c in p[:len(types)]] + [CODE[" "]])[seq]))

    for _ in range(STARTS):
        p = list(AL)
        rng.shuffle(p)
        cur = best = score(p)
        keep = p[:]
        for it in range(STEPS):
            temp = 6 * (1 - it / STEPS) + 0.15
            i, j = rng.randrange(len(types)), rng.randrange(25)
            p[i], p[j] = p[j], p[i]
            new = score(p)
            if new >= cur or rng.random() < math.exp((new - cur) / temp):
                cur = new
                if new > best:
                    best, keep = new, p[:]
            else:
                p[i], p[j] = p[j], p[i]
        k = tuple(keep[:len(types)])
        found[k] = (best, found.get(k, (0, 0))[1] + 1)
    return sorted(((s, n, dict(zip(types, k))) for k, (s, n) in found.items()), key=lambda x: -x[0])


if __name__ == "__main__":
    low = 1.0
    for kf in dict.fromkeys(d.DOCS.values()):
        docs = [x for x in d.DOCS if d.DOCS[x] == kf]
        words = [[t for t in w if t in d.KEYS[x]] for x in docs for w in d.cipher_words(x)]
        res = solve([w for w in words if w])
        print(f"{kf}: {STARTS} starts, {len(words)} words")
        for rank, (s, n, key) in enumerate(res[:3]):
            toks = [t for w in words for t in w]
            share = sum(key[t] == d.KEYS[docs[0]][t] for t in toks) / len(toks)
            if rank == 0:
                low = min(low, share)
            wrong = " ".join(f"{t}={key[t]}(key {d.KEYS[docs[0]][t]})" for t in key if key[t] != d.KEYS[docs[0]][t])
            print(f"  {s:8.1f}  {n:3d} starts  {100 * share:5.1f}% of signs as in the key  {wrong if share > 0.6 else ''}")
            print("           ", " ".join("".join(key[t] for t in w) for w in words)[:150])
    if "--check" in sys.argv and low < 0.90:
        sys.exit("the best text does not agree with the key file")
