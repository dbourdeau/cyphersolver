#!/usr/bin/env python3
"""5,000-permutation statistical control per letter for mariscal1922/beling_date_rule."""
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

    ks = decode.load_keys()
    by_doc = {}
    for doc, _, _, toks, _ in decode.load_runs():
        by_doc.setdefault(doc, []).append(toks)

    rng = random.Random(20261229)
    n_perm = 5000
    for doc, runs in by_doc.items():
        uniq = []
        seen = set()
        for r in runs:
            tr = tuple(r)
            if tr not in seen and len(r) >= 4:
                seen.add(tr)
                uniq.append(r)
        key = ks[doc]
        obs = sorted({t for r in uniq for t in r})
        vals = [key[t] for t in obs]

        def ev(mp):
            tot = 0.0
            n = 0
            for r in uniq:
                s = "".join(mp[t] for t in r)
                tot += lm.score(s)
                n += len(s) - 3
            return tot / n

        real = ev(key)
        nulls = []
        for _ in range(n_perm):
            v = vals[:]
            rng.shuffle(v)
            nulls.append(ev(dict(zip(obs, v))))
        mean = statistics.mean(nulls)
        sd = statistics.stdev(nulls)
        mx = max(nulls)
        z = (real - mean) / sd
        ge = sum(1 for x in nulls if x >= real)
        p = (ge + 1) / (n_perm + 1)
        print(f"{doc}: real={real:.4f}, null_mean={mean:.4f}, sd={sd:.4f}, max={mx:.4f}, z={z:.2f}, p<={p:.5f} (exceed={ge})")


if __name__ == "__main__":
    main()
