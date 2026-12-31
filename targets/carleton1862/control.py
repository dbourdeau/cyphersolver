#!/usr/bin/env python3
"""Statistical control for carleton1862 using the repository's general English language model (lang/lm.py).

Scores the mechanically decoded 22-word (92-letter) ciphertext with en-modern (order 5, with spaces,
trained on Project Gutenberg English, with zero target-specific words) and compares the real Caesar (-1)
shift against:
  1. all 25 wrong Caesar shifts, and
  2. 1,000 random monoalphabetic permutations.

Run from repository root:
    python3 targets/carleton1862/control.py
"""
import importlib.util
import math
import pathlib
import random
import string
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import lm  # noqa: E402

_spec = importlib.util.spec_from_file_location("carleton1862_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def apply_map(words, mapping):
    return " ".join("".join(mapping[c.lower()] for c in w if c.isalpha()) for w in words)


def score_text(model, scheme, text):
    normed = lm.norm(text, scheme, spaces=True)
    return model.per_char(normed)


def main():
    spec = lm.registry()[0]["en-modern"]
    scheme = spec["norm"]
    model = lm.load("en-modern", order=5, spaces=True)

    cwords = [w for _, cw, _ in _d.decode_all() for w in cw]
    alpha = string.ascii_lowercase

    real_map = {alpha[i]: alpha[(i - 1) % 26] for i in range(26)}
    real_score = score_text(model, scheme, apply_map(cwords, real_map))

    # All 25 wrong Caesar shifts
    wrong_shifts = []
    for s in range(26):
        if s == 25:  # -1 mod 26
            continue
        m = {alpha[i]: alpha[(i + s) % 26] for i in range(26)}
        wrong_shifts.append((s, score_text(model, scheme, apply_map(cwords, m))))
    best_wrong_shift, max_ws = max(wrong_shifts, key=lambda x: x[1])
    ws_beats = sum(1 for _, sc in wrong_shifts if sc >= real_score)

    # 1,000 random monoalphabetic permutations
    rng = random.Random(18621216)
    rand_scores = []
    for _ in range(1000):
        perm = list(alpha)
        rng.shuffle(perm)
        m = dict(zip(alpha, perm))
        rand_scores.append(score_text(model, scheme, apply_map(cwords, m)))

    mu = sum(rand_scores) / len(rand_scores)
    sd = math.sqrt(sum((x - mu) ** 2 for x in rand_scores) / len(rand_scores))
    z = (real_score - mu) / sd if sd > 0 else float("inf")
    beats = sum(1 for x in rand_scores if x >= real_score)

    print("Model: en-modern (order 5, spaces=True, lang/lm.py)")
    print(f"Real key (Caesar -1):       per_char_ll={real_score:.4f}")
    print(f"25 wrong Caesar shifts:     max={max_ws:.4f} (shift +{best_wrong_shift}), beats={ws_beats}/25")
    print(f"1,000 random permutations:  mean={mu:.4f}, sd={sd:.4f}, max={max(rand_scores):.4f}, z={z:.2f}, beats={beats}/1000")


if __name__ == "__main__":
    main()
