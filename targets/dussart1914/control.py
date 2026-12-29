#!/usr/bin/env python3
"""Statistical permutation controls for dussart1914 (CEHM-Carso XXI.9.962.2-2)."""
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
    runs = decode.load_runs()
    # Deduplicate runs so repeated names do not inflate z
    unique_runs = []
    seen = set()
    for _, _, toks, _ in runs:
        t = tuple(toks)
        if t not in seen:
            seen.add(t)
            unique_runs.append(toks)

    codes = sorted(k.keys())
    vals = [k[c] for c in codes]

    def score_map(mp):
        tot = 0.0
        n = 0
        for toks in unique_runs:
            s = "".join(mp[t] for t in toks if t in mp)
            if len(s) >= 4:
                tot += es.score(s)
                n += len(s)
        return tot / n

    real_sc = score_map(k)
    rng = random.Random(20261229)
    n_trials = 5000
    nulls = []
    exceed = 0
    for _ in range(n_trials):
        perm = list(vals)
        rng.shuffle(perm)
        sc = score_map(dict(zip(codes, perm)))
        nulls.append(sc)
        if sc >= real_sc:
            exceed += 1

    mean = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (real_sc - mean) / sd
    p = (exceed + 1) / (n_trials + 1)
    print(f"Real key score (unique runs): {real_sc:.4f} log-prob/char")
    print(f"Null ({n_trials} perms): mean={mean:.4f}, sd={sd:.4f}, max={max(nulls):.4f}")
    print(f"z = {z:.2f}, exceedances = {exceed}/{n_trials}, p <= {p:.5f}")


if __name__ == "__main__":
    main()
