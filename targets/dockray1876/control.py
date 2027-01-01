#!/usr/bin/env python3
"""Non-circular matched controls for dockray1876 under en-modern (lang/lm.py).

Scores the 22-letter key across all 19 enciphered words (94 cipher letters) against:
  1. All 25 non-trivial Caesar shifts
  2. 1,000 random 26-letter bijections

Run from the target folder or repository root:
    python3 control.py
"""
import importlib.util
import math
import pathlib
import random
import sys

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
N_RANDOM = 1000


def score_table(model, cws, tbl):
    dec = " ".join("".join(tbl[c.lower()] for c in w) for w in cws)
    normed = lm.norm(dec, "modern", spaces=True)
    return model.per_char(normed)


def main():
    model = lm.load("en-modern", order=4, spaces=True)
    fwd = _d.load_key()
    cws = []
    for _, lines in _d.load_docs():
        cws.extend(_d.cipher_words_of(lines))

    real_sc = score_table(model, cws, fwd)
    print("Model: en-modern (order=4, spaces=True)")
    print(f"Real key (19 cipher words, {sum(len(w) for w in cws)} letters): {real_sc:.4f} nats/char")

    # 1. All 25 non-trivial Caesar shifts
    caesar_scores = []
    for shift in range(1, 26):
        cf = {ALPHA[i]: ALPHA[(i - shift) % 26] for i in range(26)}
        caesar_scores.append(score_table(model, cws, cf))
    c_mean = sum(caesar_scores) / len(caesar_scores)
    c_max = max(caesar_scores)
    c_beats = sum(1 for x in caesar_scores if real_sc > x)
    print(f"25 Caesar shifts: mean={c_mean:.4f}, max={c_max:.4f}, beats={c_beats}/25")

    # 2. 1,000 random 26-letter bijections
    rng = random.Random(SEED)
    null_scores = []
    for _ in range(N_RANDOM):
        perm = list(ALPHA)
        rng.shuffle(perm)
        rf = {ALPHA[i]: perm[i] for i in range(26)}
        null_scores.append(score_table(model, cws, rf))

    mean = sum(null_scores) / len(null_scores)
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / len(null_scores))
    mx = max(null_scores)
    z = (real_sc - mean) / sd if sd > 0 else float("inf")
    ge = sum(1 for x in null_scores if x >= real_sc)
    beats = sum(1 for x in null_scores if real_sc > x)
    print(
        f"Random bijections (n={N_RANDOM}): mean={mean:.4f}, sd={sd:.4f}, "
        f"max={mx:.4f}, z={z:.2f}, ge={ge}/{N_RANDOM}, beats={beats}/{N_RANDOM}"
    )


if __name__ == "__main__":
    main()
