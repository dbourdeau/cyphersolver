#!/usr/bin/env python3
"""Blind ciphertext-only key recovery for dockray1876 under en-modern (lang/lm.py).

Reads only transcription.txt (never peeks at key.tsv during search).
Optimizes a 26-letter monoalphabetic bijection over the 19 enciphered words (94 cipher letters)
across pp. 60, 71, and 72 using en-modern (order=4, spaces=True).

    python3 derive_key.py           prints blind recovered key and decoded text
    python3 derive_key.py --check   verifies blind recovery against all 22 attested pairs in key.tsv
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

_spec = importlib.util.spec_from_file_location("dockray1876_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)

ALPHA = "abcdefghijklmnopqrstuvwxyz"
SEED = 18761121
RESTARTS = 50
STEPS = 4500


def recover_key(model, docs):
    cws = []
    for _, lines in docs:
        cws.extend(_d.cipher_words_of(lines))
    ct_raw = lm.norm(" ".join(cws), "modern", spaces=True)
    ct_idx = np.array([model.index[c] for c in ct_raw], dtype=np.int64)
    denom = max(1, len(ct_idx) - model.order + 1)

    rng = random.Random(SEED)
    best_sc = -1e9
    best_perm = None

    for _ in range(RESTARTS):
        perm = np.arange(27, dtype=np.int64)
        vals = list(range(1, 27))
        rng.shuffle(vals)
        perm[1:] = vals
        cur_sc = model.score_idx(perm[ct_idx]) / denom

        for step in range(STEPS):
            temp = 0.8 * (0.004 / 0.8) ** (step / STEPS)
            i = rng.randint(1, 26)
            j = rng.randint(1, 26)
            if i == j:
                continue
            perm[i], perm[j] = perm[j], perm[i]
            nxt_sc = model.score_idx(perm[ct_idx]) / denom
            delta = nxt_sc - cur_sc
            if delta >= 0 or rng.random() < math.exp(delta / temp):
                cur_sc = nxt_sc
            else:
                perm[i], perm[j] = perm[j], perm[i]

        # Greedy 2-swap local polish
        improved = True
        while improved:
            improved = False
            for i in range(1, 27):
                for j in range(i + 1, 27):
                    perm[i], perm[j] = perm[j], perm[i]
                    nxt_sc = model.score_idx(perm[ct_idx]) / denom
                    if nxt_sc > cur_sc + 1e-9:
                        cur_sc = nxt_sc
                        improved = True
                    else:
                        perm[i], perm[j] = perm[j], perm[i]

        if cur_sc > best_sc:
            best_sc = cur_sc
            best_perm = perm.copy()

    rec = {ALPHA[i - 1]: ALPHA[best_perm[i] - 1] for i in range(1, 27)}
    dec_txt = "".join(model.alpha[x] for x in best_perm[ct_idx])
    return rec, best_sc, dec_txt


def main():
    model = lm.load("en-modern", order=4, spaces=True)
    docs = _d.load_docs()
    rec, best_sc, dec_txt = recover_key(model, docs)

    print(f"Blind key recovery (en-modern order=4, spaces=True, {RESTARTS} restarts x {STEPS} steps + 2-swap):")
    print(f"  LM score: {best_sc:.4f} nats/char")
    print(f"  Decoded:  {dec_txt}")

    if "--check" in sys.argv:
        expected = _d.load_key()
        diffs = {c: (expected[c], rec.get(c)) for c in sorted(expected) if rec.get(c) != expected[c]}
        matches = len(expected) - len(diffs)
        print(f"  Agreement with key.tsv: {matches}/{len(expected)} (diffs: {diffs})")
        assert matches == len(expected), f"Expected 22/22 blind recovery, got {matches}/{len(expected)}: {diffs}"
        print(f"PASS: Blind ciphertext-only recovery matches {matches}/{len(expected)} attested entries of key.tsv.")


if __name__ == "__main__":
    main()
