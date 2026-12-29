#!/usr/bin/env python3
"""Statistical permutation controls for mundic1912/beling_226 (X-1.3.226.1)."""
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

    es = lm.load("es-modern")
    k = decode.load_key()
    # Single-valued mechanical projection (n -> t) for unbiased null test
    k1 = {c: v.split("|")[0] for c, v in k.items()}
    ct = decode.units()
    used = sorted(set(ct))
    vals = [k1[c] for c in used]

    def score_map(mp):
        s = "".join(mp[c] for c in ct)
        return es.score(s) / len(s)

    real_sc = score_map(k1)
    rng = random.Random(20261229)
    n_trials = 5000
    nulls = []
    exceed = 0
    for _ in range(n_trials):
        perm = list(vals)
        rng.shuffle(perm)
        sc = score_map(dict(zip(used, perm)))
        nulls.append(sc)
        if sc >= real_sc:
            exceed += 1

    mean = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (real_sc - mean) / sd
    p = (exceed + 1) / (n_trials + 1)
    print(f"Real key score (149 letters, single-valued n=t): {real_sc:.4f} log-prob/char")
    print(f"Null ({n_trials} perms): mean={mean:.4f}, sd={sd:.4f}, max={max(nulls):.4f}")
    print(f"z = {z:.2f}, exceedances = {exceed}/{n_trials}, p <= {p:.5f}")


if __name__ == "__main__":
    main()
