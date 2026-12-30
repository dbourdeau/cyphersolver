#!/usr/bin/env python3
"""5,000-permutation statistical control for mina1922/beling_10_991_2."""
import os
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent


def find_repo_root() -> pathlib.Path:
    env = os.environ.get("CYPHERSOLVER_ROOT")
    if env:
        p = pathlib.Path(env).resolve()
        if (p / "lang" / "lm.py").exists():
            return p
    for p in [HERE, *HERE.parents]:
        if (p / "lang" / "lm.py").exists():
            return p
    raise FileNotFoundError("Cannot locate repo lang/lm.py; set CYPHERSOLVER_ROOT if outside repo")


def main():
    repo = find_repo_root()
    sys.path.insert(0, str(repo))
    from lang import lm as lm_mod
    lm = lm_mod.load("es-modern", order=4)
    sys.path.insert(0, str(HERE))
    import decode
    key = decode.load_key()
    runs = decode.load_runs()

    seen = set()
    uniq = []
    for _, _, toks, _ in runs:
        clean = [t for t in toks if t in key]
        tt = tuple(clean)
        if tt not in seen and len(clean) >= 4:
            seen.add(tt)
            uniq.append(clean)

    def eval_key(mp):
        tot = 0.0
        n = 0
        for toks in uniq:
            s = "".join(mp[t] for t in toks)
            tot += lm.score(s)
            n += len(s) - 3
        return tot / n

    real_sc = eval_key(key)
    obs = sorted({t for toks in uniq for t in toks})
    vals = [key[t] for t in obs]
    rng = random.Random(20261229)
    n_perm = 5000
    nulls = []
    for _ in range(n_perm):
        v = vals[:]
        rng.shuffle(v)
        nulls.append(eval_key(dict(zip(obs, v))))
    mean = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    mx = max(nulls)
    z = (real_sc - mean) / sd
    ge = sum(1 for x in nulls if x >= real_sc)
    p = (ge + 1) / (n_perm + 1)
    print(f"Real score (dedup, {len(uniq)} runs): {real_sc:.4f}")
    print(f"Null ({n_perm} perms): mean={mean:.4f}, sd={sd:.4f}, max={mx:.4f}, z={z:.2f}, p<={p:.5f} (exceed={ge})")


if __name__ == "__main__":
    main()
