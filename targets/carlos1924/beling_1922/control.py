#!/usr/bin/env python3
"""5,000-permutation statistical control for charles1922b."""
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

    # Deduplicate identical runs
    seen = set()
    uniq = []
    for _, _, _, toks, _ in runs:
        tt = tuple(toks)
        if tt not in seen:
            seen.add(tt)
            uniq.append(toks)

    def eval_key(mp):
        tot = 0.0
        n = 0
        for toks in uniq:
            s = "".join(mp[t] for t in toks).replace("ñ", "n")
            if len(s) >= 4:
                tot += lm.score(s)
                n += len(s) - 3
        return tot / n

    real_sc = eval_key(key)

    # Permute values among observed symbols of same output length (1-letter vs 2-letter digraphs)
    obs = sorted({t for toks in uniq for t in toks})
    singles = [t for t in obs if len(key[t]) == 1]
    digraphs = [t for t in obs if len(key[t]) == 2]
    s_vals = [key[t] for t in singles]
    d_vals = [key[t] for t in digraphs]

    rng = random.Random(20261229)
    n_perm = 5000
    nulls = []
    for _ in range(n_perm):
        sv = s_vals[:]
        dv = d_vals[:]
        rng.shuffle(sv)
        rng.shuffle(dv)
        mp = dict(zip(singles, sv))
        mp.update(zip(digraphs, dv))
        nulls.append(eval_key(mp))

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
