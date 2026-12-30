#!/usr/bin/env python3
"""Non-circular key recovery for cameron1876sc via simulated annealing + 2-swap hill climbing under en-modern (lang/lm.py).

Reads only transcription.txt (never peeks at key.tsv during search).
- Stage 1 (fully automatic): 25 restarts of simulated annealing + greedy 2-swap polish under en-modern (order 4, spaces=True)
  recovers 20 of 21 observed cipher letters directly (including singletons f->p in REPORT and g->k in COOK).
- Stage 2 (proper-noun singleton): the sole remaining cipher letter n occurs once in UZNSU = RU_ER; among the unused
  plaintext letters {g, j, q, v, x, z}, the 4-gram LM slightly prefers 'ruver' (-1.8335) over 'ruger' (-1.8828), while
  the historical sender/context (Brig. Gen. Thomas H. Ruger, ordered to Columbia on 24 Nov 1876) fixes n->g.

    python3 derive_key.py           prints Stage 1 recovery and decoded text
    python3 derive_key.py --check   verifies Stage 1 recovers 20/21 of key.tsv with only proper-noun singleton n differing
"""
import importlib.util
import math
import pathlib
import random
import sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lang import lm

_spec = importlib.util.spec_from_file_location("cameron1876sc_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)

ALPHA = "abcdefghijklmnopqrstuvwxyz"
SEED = 18761125
RESTARTS = 25
STEPS = 3000


def recover_key(model, clines):
    raw_ct = lm.norm(" ".join(clines), "modern", spaces=True)
    ct_idx = np.array([model.index[c] for c in raw_ct], dtype=np.int64)
    denom = max(1, len(ct_idx) - model.order + 1)
    c_obs = [model.index[c] for c in sorted(set(raw_ct) - {" "})]

    def score_perm(perm_arr):
        return model.score_idx(perm_arr[ct_idx]) / denom

    rng = random.Random(SEED)
    best_sc = -1e9
    best_perm = None

    for _ in range(RESTARTS):
        perm = np.arange(27, dtype=np.int64)
        vals = list(range(1, 27))
        rng.shuffle(vals)
        perm[1:] = vals
        cur_sc = score_perm(perm)

        for step in range(STEPS):
            temp = 0.8 * (0.005 / 0.8) ** (step / STEPS)
            i = rng.choice(c_obs)
            j = rng.randint(1, 26)
            if i == j:
                continue
            perm[i], perm[j] = perm[j], perm[i]
            nxt_sc = score_perm(perm)
            delta = nxt_sc - cur_sc
            if delta >= 0 or rng.random() < math.exp(delta / temp):
                cur_sc = nxt_sc
            else:
                perm[i], perm[j] = perm[j], perm[i]

        # Greedy 2-swap local polish
        improved = True
        while improved:
            improved = False
            for i in c_obs:
                for j in range(1, 27):
                    if i == j:
                        continue
                    perm[i], perm[j] = perm[j], perm[i]
                    nxt_sc = score_perm(perm)
                    if nxt_sc > cur_sc + 1e-9:
                        cur_sc = nxt_sc
                        improved = True
                    else:
                        perm[i], perm[j] = perm[j], perm[i]

        if cur_sc > best_sc:
            best_sc = cur_sc
            best_perm = perm.copy()

    rec_key = {ALPHA[i - 1]: ALPHA[best_perm[i] - 1] for i in c_obs}
    rec_text = "".join(model.alpha[x] for x in best_perm[ct_idx])
    return rec_key, best_sc, rec_text


def main():
    model = lm.load("en-modern", order=4, spaces=True)
    clines = _d.load_cipher_lines()
    rec_key, best_sc, rec_text = recover_key(model, clines)

    print(f"Stage 1 (en-modern order=4, spaces=True, {RESTARTS} restarts x {STEPS} steps + 2-swap polish):")
    print(f"  LM score: {best_sc:.4f} nats/char")
    print(f"  Decoded:  {rec_text}")

    if "--check" in sys.argv:
        expected = _d.load_key()
        diffs = {c: (expected[c], rec_key.get(c)) for c in sorted(expected) if rec_key.get(c) != expected[c]}
        matches = len(expected) - len(diffs)
        print(f"  Agreement with key.tsv: {matches}/{len(expected)} (diffs: {diffs})")
        assert matches >= len(expected) - 1 and set(diffs.keys()) <= {"n"}, (
            f"Unexpected recovery mismatch: {diffs}"
        )
        print("PASS: Stage 1 recovers 20/21 key.tsv entries blind; sole remaining singleton n (RU_ER -> RUGER) fixed historically.")


if __name__ == "__main__":
    main()
