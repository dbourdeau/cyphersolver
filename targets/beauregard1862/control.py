#!/usr/bin/env python3
"""Unbiased statistical control for beauregard1862 using repo lang/lm.py (en-modern, order 4, spaces=True).

Tests the recovered 18-sign monoalphabetic substitution key against:
  1. 2,000 random bijective permutations of the 18 cipher signs into the 26-letter alphabet.
  2. All 26 Caesar shifts and 26 Atbash reflections.
  3. Eight documented Confederate Signal Corps Vigenere keywords across all offsets.

Run from repository root:
    python3 targets/beauregard1862/control.py
"""
import importlib.util
import math
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import lm  # noqa: E402

_spec = importlib.util.spec_from_file_location("beauregard1862_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def main():
    model = lm.load("en-modern", order=4, spaces=True)
    mp = _d.load_key()
    groups = _d.load_groups()
    ct_spaced = " ".join(g.lower() for g in groups)

    def score_map(m):
        pt = "".join(m.get(c, c) for c in ct_spaced)
        return model.score(pt) / len(pt), pt

    real_sc, real_pt = score_map(mp)
    signs = sorted(mp.keys())
    alpha = list("abcdefghijklmnopqrstuvwxyz")

    # 1. 2,000 random bijective keys
    rng = random.Random(20261230)
    rand_scores = []
    for _ in range(2000):
        vals = rng.sample(alpha, len(signs))
        rm = dict(zip(signs, vals))
        sc, _ = score_map(rm)
        rand_scores.append(sc)
    mu = statistics.mean(rand_scores)
    sd = statistics.stdev(rand_scores)
    z = (real_sc - mu) / sd
    beats = sum(1 for x in rand_scores if x >= real_sc)

    # 2. All 26 Caesar shifts and 26 Atbash reflections
    shift_scores = []
    for s in range(26):
        m1 = {chr(97 + i): chr(97 + (i - s) % 26) for i in range(26)}
        m2 = {chr(97 + i): chr(97 + (s - i) % 26) for i in range(26)}
        shift_scores.append(score_map(m1)[0])
        shift_scores.append(score_map(m2)[0])
    max_shift = max(shift_scores)

    # 3. Documented Confederate Vigenere keywords
    confed_keys = [
        "MANCHESTERBLUFF", "COMPLETEVICTORY", "COMERETRIBUTION",
        "THENAVYOURPRIDE", "OURDESTINYISONE", "OURKENTUCKYHOME",
        "WEMETBYCHANCE", "BEAUREGARD",
    ]
    best_vig = -1e9
    for kw in confed_keys:
        for off in range(len(kw)):
            out = []
            k = off
            for ch in ct_spaced:
                if ch == " ":
                    out.append(" ")
                else:
                    p = (ord(ch) - 97 - (ord(kw[k % len(kw)]) - 65)) % 26
                    out.append(chr(97 + p))
                    k += 1
            s = "".join(out)
            best_vig = max(best_vig, model.score(s) / len(s))

    print(f"Real key (18 signs, mechanical): {real_sc:.4f} nats/char | {real_pt}")
    print(f"Random 2,000 monoalphabetic keys: mean={mu:.4f} +- {sd:.4f}, max={max(rand_scores):.4f}, beats={beats}/2000, z={z:.2f}")
    print(f"Best of 52 Caesar/Atbash shifts:  {max_shift:.4f} nats/char")
    print(f"Best of 8 Confederate Vigenere:   {best_vig:.4f} nats/char")

    assert beats == 0, f"FAIL: {beats} random keys beat real key"
    assert z >= 8.0, f"FAIL: z={z:.2f} too low"
    assert real_sc > max_shift + 2.0 and real_sc > best_vig + 2.0
    print("PASS: beauregard1862 control passed cleanly")
    return 0


if __name__ == "__main__":
    sys.exit(main())
