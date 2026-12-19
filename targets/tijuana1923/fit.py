"""Reproduce the search. Pass the directory containing pg67676.txt and pg68444.txt."""
from pathlib import Path
import hashlib
import math
import random
import re
import sys
import unicodedata

import numpy as np
import replay


def larra(directory):
    # Mariano José de Larra, Project Gutenberg 67676 and 68444. Each volume
    # starts a new sequence. Back off to shorter contexts with pseudocounts.
    counts = [np.zeros(26**k, dtype=np.int64) for k in range(1, 5)]
    for book in [67676, 68444]:
        s = (directory / f"pg{book}.txt").read_text(encoding="utf-8-sig")
        start = re.search(r"\*\*\* START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK[^\n]*\n", s, re.I)
        end = re.search(r"\*\*\* END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK", s, re.I)
        text = re.sub("[^a-z]", "", unicodedata.normalize("NFKD", s[start.end():end.start()].lower()))
        a = np.frombuffer(text.encode(), dtype=np.uint8).astype(np.int32) - 97
        for k, row in enumerate(counts, 1):
            idx = np.zeros(len(a) - k + 1, dtype=np.int32)
            for j in range(k):
                idx = idx * 26 + a[j:j+len(idx)]
            row += np.bincount(idx, minlength=len(row))
    p = (counts[0] + 1) / (counts[0].sum() + 26)
    levels = [p]
    for k, weight in enumerate([16., 12., 8.], 1):
        x = counts[k].reshape(-1, 26)
        back = np.tile(p.reshape(-1, 26), (26, 1))
        p = ((x + weight * back) / (x.sum(axis=1, keepdims=True) + weight)).ravel()
        levels.append(p)
    lm = {k: np.log(.85 * p + .15 / 26).astype("<f4") for k, p in enumerate(levels, 1)}
    assert hashlib.sha256(lm[4].tobytes()).hexdigest() == "0c873e260b00290d49a5555fb67dd921c6da17c836cf797a438fe84ca7006496"
    return lm


def score_seq(seq, perm, lm4):
    # perm[cipher_idx] = plain_idx (0..25)
    p = [perm[c] for c in seq]
    s = 0.0
    for i in range(len(p) - 3):
        idx = ((p[i] * 26 + p[i+1]) * 26 + p[i+2]) * 26 + p[i+3]
        s += lm4[idx]
    return s / (len(p) - 3)

def solve_sa(seq, lm4, restarts=25, steps=12000, seed=20261213):
    rng = random.Random(seed)
    best_global_sc = -1e9
    best_global_perm = None
    # Frequency-initialized start + random restarts
    from collections import Counter
    cnt = Counter(seq)
    es_order = [ord(c) - 97 for c in "eaosrnidlctumpbgvyqhfzjxkw"]
    ciph_order = [c for c, _ in cnt.most_common()] + [c for c in range(26) if c not in cnt]

    for r in range(restarts):
        if r == 0:
            perm = [0] * 26
            for ci, pi in zip(ciph_order, es_order):
                perm[ci] = pi
        else:
            perm = list(range(26))
            rng.shuffle(perm)
        cur_sc = score_seq(seq, perm, lm4)
        t0, t1 = 1.2, 0.005
        for st in range(steps):
            T = t0 * ((t1 / t0) ** (st / steps))
            i = rng.randrange(26)
            j = rng.randrange(26)
            if i == j: continue
            perm[i], perm[j] = perm[j], perm[i]
            nsc = score_seq(seq, perm, lm4)
            if nsc >= cur_sc or rng.random() < math.exp((nsc - cur_sc) / T):
                cur_sc = nsc
            else:
                perm[i], perm[j] = perm[j], perm[i]
        # Deterministic 2-opt polish
        improved = True
        while improved:
            improved = False
            for i in range(26):
                for j in range(i + 1, 26):
                    perm[i], perm[j] = perm[j], perm[i]
                    nsc = score_seq(seq, perm, lm4)
                    if nsc > cur_sc + 1e-9:
                        cur_sc = nsc
                        improved = True
                    else:
                        perm[i], perm[j] = perm[j], perm[i]
        if cur_sc > best_global_sc:
            best_global_sc = cur_sc
            best_global_perm = list(perm)
    return best_global_sc, best_global_perm


def score(cipher, key, lm):
    ctx = score = 0
    order = 1
    for x in cipher:
        if x not in key:
            score -= math.log(26)
            ctx, order = 0, 1
        else:
            idx = ctx * 26 + ord(key[x]) - 97
            score += float(lm[order][idx])
            ctx, order = idx % 26**3, min(4, order + 1)
    return score / len(cipher)


if __name__ == "__main__":
    lm = larra(Path(sys.argv[1]))
    train = replay.CIPHER[160:545]
    reserve = replay.CIPHER[545:]
    assert len(train) == 385 and len(reserve) == 868
    seq = [ord(c) - 65 for c in train]
    sc, perm = solve_sa(seq, lm[4].tolist())
    key = {chr(c + 65): chr(perm[c] + 97) for c in set(seq)}
    assert key == replay.FIT
    real = score(reserve, key, lm)
    assert round(real, 5) == -2.26018
    print("Training fit, initial prediction, later completion:", sc, real, score(reserve, replay.KEY, lm))
    if "--refit" in sys.argv:
        rng = random.Random(6701)
        trials = []
        for i in range(5):
            _, perm = solve_sa(rng.sample(seq, len(seq)), lm[4].tolist())
            shuffled = {chr(c + 65): chr(perm[c] + 97) for c in set(seq)}
            trials.append(score(rng.sample(reserve, len(reserve)), shuffled, lm))
        print("Five shuffled refits:", trials)
        assert max(trials) < real
