#!/usr/bin/env python3
"""Non-circular ciphertext-only solver for escudero1921 (DCXXI.3.247.2).

Independently searches all 27-letter reversed/forward shifts for the letter layer (A..W + 9,8,7)
and all A-offsets 10..16 for the two-digit numeric layer using es-modern 4-grams (zero cribs).
"""
import argparse
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ALPHA27 = "abcdefghijklmnñopqrstuvwxyz"
REV_SIGNS = list("WVUTSRQPOÑNMLKJIHGFEDCBA") + ["9", "8", "7"]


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
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    repo = find_repo_root()
    sys.path.insert(0, str(repo))
    from lang import lm as lm_mod
    lm = lm_mod.load("es-modern", order=4)
    sys.path.insert(0, str(HERE))
    import decode
    runs = [toks for _, toks, _, _ in decode.load_runs()]

    results = []
    for direction in ("rev", "fwd"):
        signs = REV_SIGNS if direction == "rev" else list(reversed(REV_SIGNS))
        for l_shift in range(27):
            l_map = {signs[i]: ALPHA27[(i + l_shift) % 27] for i in range(27)}
            for n_start in range(10, 17):
                n_map = {str(n_start + i): ALPHA27[i] for i in range(27)}
                mp = {**l_map, **n_map}
                tot = 0.0
                n = 0
                ok = True
                for toks in runs:
                    if any(t not in mp for t in toks):
                        ok = False
                        break
                    s = "".join(mp[t] for t in toks).replace("ñ", "n")
                    if len(s) >= 4:
                        tot += lm.score(s)
                        n += len(s) - 3
                if ok and n > 0:
                    results.append((tot / n, direction, l_shift, n_start))

    results.sort(reverse=True)
    best = results[0]
    runner = results[1]
    print(f"Tested {len(results)} composite (direction, letter_shift, numeric_A) hypotheses.")
    print(f"Best: dir={best[1]}, l_shift={best[2]}, numeric_A={best[3]}, score={best[0]:.4f}")
    print(f"Runner-up: dir={runner[1]}, l_shift={runner[2]}, numeric_A={runner[3]}, score={runner[0]:.4f} (margin={best[0]-runner[0]:+.4f})")
    if args.check:
        if (best[1], best[2], best[3]) != ("rev", 0, 14):
            print("MISMATCH with expected (rev, 0, 14)", file=sys.stderr)
            sys.exit(1)
        print("OK: zero-crib composite search uniquely recovers (rev, shift=0, A=14)")


if __name__ == "__main__":
    main()
