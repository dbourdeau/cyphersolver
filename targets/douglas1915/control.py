#!/usr/bin/env python3
"""Statistical permutation controls for douglas1915 (XXI.152.17415.1-4 & .3-4)."""
import math
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode


def find_repo_root():
    for p in [HERE, *HERE.parents]:
        if (p / "lang" / "lm.py").exists():
            return p
        return alt
    raise FileNotFoundError("Cannot locate repo lang/lm.py")


def main():
    root = find_repo_root()
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    from lang import lm

    model = lm.load("en-modern")
    k = decode.load_key()
    words = [w for _, _, w, _ in decode.load_runs()]
    ciph_syms = sorted(k.keys())
    plain_vals = [k[c] for c in ciph_syms]

    def score_key(mp):
        s = " ".join("".join(mp[c] for c in w) for w in words)
        return model.score(s) / len(s)

    real_score = score_key(k)
    rng = random.Random(20261229)

    n_trials = 5000
    rand_scores = []
    exceed = 0
    for _ in range(n_trials):
        perm = list(plain_vals)
        rng.shuffle(perm)
        sc = score_key(dict(zip(ciph_syms, perm)))
        rand_scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = statistics.mean(rand_scores)
    sd = statistics.stdev(rand_scores)
    best_null = max(rand_scores)
    z = (real_score - mean) / sd
    p = (exceed + 1) / (n_trials + 1)
    print(f"Real key score : {real_score:.4f} log-prob/char (257 cipher letters, 36 words)")
    print(f"Null ({n_trials} perms): mean={mean:.4f}, sd={sd:.4f}, max={best_null:.4f}")
    print(f"z = {z:.2f}, exceedances = {exceed}/{n_trials}, p <= {p:.5f}")


if __name__ == "__main__":
    main()
