#!/usr/bin/env python3
"""Joint non-circular bijection recovery for cameron1876sc/addition_2026-12-31 under en-modern (lang/lm.py).

Reads only transcription.txt (never peeks at key.tsv during search).
Optimizes a single 26-letter bijection pi simultaneously over:
  - Forward documents (p. 73, p. 75, p. 77; 207 letters) under pi (Col B -> Col A)
  - Inverse document (p. 76; 72 letters) under pi^-1 (Col A -> Col B)

    python3 derive_key.py           prints blind recovered key and decoded texts
    python3 derive_key.py --check   verifies blind recovery against all 24 attested pairs in key.tsv
"""
import importlib.util
import math
import pathlib
import random
import sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lang" / "lm.py").exists())
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lang import lm

_spec = importlib.util.spec_from_file_location("cam1876sc_add_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)

ALPHA = "abcdefghijklmnopqrstuvwxyz"
SEED = 18761201
RESTARTS = 30
STEPS = 4000


def _join_text(lines):
    return " ".join(lines).replace("= ", "").replace("-", " ")


def recover_bijection(model, docs):
    fwd_raw = lm.norm(
        " ".join(_join_text(ls) for _, d, ls in docs if d == "forward"),
        "modern",
        spaces=True,
    )
    inv_raw = lm.norm(
        " ".join(_join_text(ls) for _, d, ls in docs if d == "inverse"),
        "modern",
        spaces=True,
    )
    fwd_idx = np.array([model.index[c] for c in fwd_raw], dtype=np.int64)
    inv_idx = np.array([model.index[c] for c in inv_raw], dtype=np.int64)
    denom = max(1, (len(fwd_idx) - model.order + 1) + (len(inv_idx) - model.order + 1))

    def score_perm(perm, inv_perm):
        return (model.score_idx(perm[fwd_idx]) + model.score_idx(inv_perm[inv_idx])) / denom

    rng = random.Random(SEED)
    best_sc = -1e9
    best_perm = None

    for _ in range(RESTARTS):
        perm = np.arange(27, dtype=np.int64)
        vals = list(range(1, 27))
        rng.shuffle(vals)
        perm[1:] = vals
        inv_perm = np.zeros(27, dtype=np.int64)
        for i in range(27):
            inv_perm[perm[i]] = i
        cur_sc = score_perm(perm, inv_perm)

        for step in range(STEPS):
            temp = 0.8 * (0.005 / 0.8) ** (step / STEPS)
            i = rng.randint(1, 26)
            j = rng.randint(1, 26)
            if i == j:
                continue
            vi, vj = perm[i], perm[j]
            perm[i], perm[j] = vj, vi
            inv_perm[vi], inv_perm[vj] = j, i
            nxt_sc = score_perm(perm, inv_perm)
            delta = nxt_sc - cur_sc
            if delta >= 0 or rng.random() < math.exp(delta / temp):
                cur_sc = nxt_sc
            else:
                perm[i], perm[j] = vi, vj
                inv_perm[vi], inv_perm[vj] = i, j

        # Greedy 2-swap local polish
        improved = True
        while improved:
            improved = False
            for i in range(1, 27):
                for j in range(i + 1, 27):
                    vi, vj = perm[i], perm[j]
                    perm[i], perm[j] = vj, vi
                    inv_perm[vi], inv_perm[vj] = j, i
                    nxt_sc = score_perm(perm, inv_perm)
                    if nxt_sc > cur_sc + 1e-9:
                        cur_sc = nxt_sc
                        improved = True
                    else:
                        perm[i], perm[j] = vi, vj
                        inv_perm[vi], inv_perm[vj] = i, j

        if cur_sc > best_sc:
            best_sc = cur_sc
            best_perm = perm.copy()

    rec_fwd = {ALPHA[i - 1]: ALPHA[best_perm[i] - 1] for i in range(1, 27)}
    inv_best = np.zeros(27, dtype=np.int64)
    for i in range(27):
        inv_best[best_perm[i]] = i
    fwd_txt = "".join(model.alpha[x] for x in best_perm[fwd_idx])
    inv_txt = "".join(model.alpha[x] for x in inv_best[inv_idx])
    return rec_fwd, best_sc, fwd_txt, inv_txt


def main():
    model = lm.load("en-modern", order=4, spaces=True)
    docs = _d.load_docs()
    rec_fwd, best_sc, fwd_txt, inv_txt = recover_bijection(model, docs)

    print(f"Joint bijection recovery (en-modern order=4, spaces=True, {RESTARTS} restarts x {STEPS} steps + 2-swap):")
    print(f"  Joint LM score: {best_sc:.4f} nats/char")
    print(f"  Forward (p73/75/77): {fwd_txt}")
    print(f"  Inverse (p76):       {inv_txt}")

    if "--check" in sys.argv:
        expected_fwd, _ = _d.load_key()
        diffs = {c: (expected_fwd[c], rec_fwd.get(c)) for c in sorted(expected_fwd) if rec_fwd.get(c) != expected_fwd[c]}
        matches = len(expected_fwd) - len(diffs)
        print(f"  Agreement with key.tsv: {matches}/{len(expected_fwd)} (diffs: {diffs})")
        assert matches >= 23, f"Expected >= 23/24 blind bijection recovery, got {matches}/24: {diffs}"
        print(f"PASS: Blind joint bijection recovery matches {matches}/{len(expected_fwd)} entries of key.tsv.")


if __name__ == "__main__":
    main()
