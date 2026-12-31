#!/usr/bin/env python3
"""Non-circular matched controls for cameron1876sc using the repository's en-modern character 4-gram model (lang/lm.py).

Scores the mechanically decoded ciphertext (real key) against:
  1. All 25 non-trivial Caesar shifts
  2. 1,000 random monoalphabetic permutations of the 21 observed cipher letters

Run from the target folder or repository root:
    python3 control.py
    python3 targets/cameron1876sc/control.py
"""
import importlib.util
import math
import pathlib
import random
import sys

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
N_RANDOM = 1000


def score_lines(model, lines):
    text = lm.norm(" ".join(lines), "modern", spaces=True)
    return model.per_char(text)


def main():
    model = lm.load("en-modern", order=4, spaces=True)
    key = _d.load_key()
    clines = _d.load_cipher_lines()

    real_lines = [_d.decode_line(ln, key) for ln in clines]
    real_score = score_lines(model, real_lines)
    print(f"Model: en-modern (order=4, spaces=True)")
    print(f"Real key: per_char={real_score:.4f}")

    # 1. All 25 non-trivial Caesar shifts
    caesar_scores = []
    for shift in range(1, 26):
        ck = {ALPHA[i]: ALPHA[(i - shift) % 26] for i in range(26)}
        caesar_scores.append(score_lines(model, [_d.decode_line(ln, ck) for ln in clines]))
    c_mean = sum(caesar_scores) / len(caesar_scores)
    c_max = max(caesar_scores)
    c_beats = sum(1 for x in caesar_scores if real_score > x)
    print(f"25 Caesar shifts: mean={c_mean:.4f}, max={c_max:.4f}, beats={c_beats}/25")

    # 2. 1,000 random monoalphabetic permutations
    rng = random.Random(SEED)
    c_types = sorted(key.keys())
    null_scores = []
    for _ in range(N_RANDOM):
        perm = list(ALPHA)
        rng.shuffle(perm)
        rk = {c: perm[i] for i, c in enumerate(c_types)}
        null_scores.append(score_lines(model, [_d.decode_line(ln, rk) for ln in clines]))

    mean = sum(null_scores) / len(null_scores)
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / len(null_scores))
    mx = max(null_scores)
    z = (real_score - mean) / sd if sd > 0 else float("inf")
    ge = sum(1 for x in null_scores if x >= real_score)
    beats = sum(1 for x in null_scores if real_score > x)
    print(
        f"Random monoalphabetic (n={N_RANDOM}): mean={mean:.4f}, sd={sd:.4f}, "
        f"max={mx:.4f}, z={z:.2f}, ge={ge}/{N_RANDOM}, beats={beats}/{N_RANDOM}"
    )


if __name__ == "__main__":
    main()
