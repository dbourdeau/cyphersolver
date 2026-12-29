#!/usr/bin/env python3
"""Non-circular ciphertext-only shift/modulus solver for mariscal1922/beling_date_rule.

For each letter independently, exhaustively tests all starting numbers A=1..wrap_max across
candidate alphabets (24-letter without K,Ñ,W and 23-letter without K,Ñ,W,X) and wrap bounds
(23..31) using es-modern 4-grams (zero cribs, zero period slips). Verifies that the date-rule
shift (A = day if day <= 24 else sum of digits of day) ranks #1 on every single letter.
"""
import argparse
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ALPHAS = {
    "24_noKNW": "abcdefghijlmnopqrstuvxyz",
    "23_noKNWX": "abcdefghijlmnopqrstuvyz",
}
EXPECTED = {
    "DCXXI.5.452.2": (15, 23, "23_noKNWX"),
    "DCXXI.5.466.2": (11, 29, "24_noKNW"),
    "DCXXI.5.488.2": (21, 24, "24_noKNW"),
    "DCXXI.6.539.2": (17, 24, "24_noKNW"),
}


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


def make_table(sa, wm, alpha):
    mp = {}
    n = sa
    for ch in alpha:
        mp[str(n)] = ch
        n = 1 if n == wm else n + 1
    return mp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    repo = find_repo_root()
    sys.path.insert(0, str(repo))
    from lang import lm as lm_mod
    lm = lm_mod.load("es-modern", order=4)
    sys.path.insert(0, str(HERE))
    import decode

    by_doc = {}
    for doc, _, _, toks, _ in decode.load_runs():
        by_doc.setdefault(doc, []).append(toks)

    all_ok = True
    for doc, runs in by_doc.items():
        # Deduplicate identical runs per letter
        uniq = []
        seen = set()
        for r in runs:
            tr = tuple(r)
            if tr not in seen:
                seen.add(tr)
                uniq.append(r)
        max_obs = max(int(t) for r in uniq for t in r)
        cands = []
        for aname, alpha in ALPHAS.items():
            for wm in range(max(len(alpha), max_obs), 32):
                for sa in range(1, wm + 1):
                    mp = make_table(sa, wm, alpha)
                    if any(t not in mp for r in uniq for t in r):
                        continue
                    tot = 0.0
                    n = 0
                    for r in uniq:
                        s = "".join(mp[t] for t in r)
                        if len(s) >= 4:
                            tot += lm.score(s)
                            n += len(s) - 3
                    if n > 0:
                        cands.append((tot / n, sa, wm, aname))
        cands.sort(reverse=True)
        b = cands[0]
        exp = EXPECTED[doc]
        ok = (b[1], b[2], b[3]) == exp
        all_ok = all_ok and ok
        if len(cands) > 1:
            r2 = cands[1]
            r_str = f"runner=(A={r2[1]}, wrap={r2[2]}, {r2[3]}) {r2[0]:.4f} (margin={b[0]-r2[0]:+.4f})"
        else:
            r_str = "uniquely admissible by observed number set (no other shift covers all observed codes)"
        print(f"{doc}: best=(A={b[1]}, wrap={b[2]}, {b[3]}) score={b[0]:.4f} vs {r_str} [{'OK' if ok else 'DIFF'}]")
    if args.check and not all_ok:
        sys.exit(1)
    if args.check:
        print("OK: zero-crib shift/wrap search recovers exact date-rule key #1 on all 4 letters")


if __name__ == "__main__":
    main()
