#!/usr/bin/env python3
"""Unbiased statistical controls for pemberton1863 using lang/lm.py (en-modern, order 4, spaces=True).

Compares the target Confederate Vigenere keyword against:
  1. All wrong starting offsets of the target keyword
  2. Other known historical Confederate Vigenere keywords across all offsets
  3. 2,000 random keys of the same length

Run from repository root:
    python3 targets/johnston1863/addition_2026-12-30/pemberton/control.py
"""
import importlib.util
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lang import lm

_spec = importlib.util.spec_from_file_location("pemberton1863_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SEED = 18630403
N_RANDOM = 2000

OTHER_KEYS = ['COMPLETEVICTORY', 'COMERETRIBUTION', 'THENAVYOURPRIDE', 'OURKENTUCKYHOME', 'MYOLDKENTUCKYHOME', 'WEMETBYCHANCE']


def score_key(model, all_groups, key, offset=0):
    words = []
    for groups in all_groups:
        dec = _d.vig_decrypt_groups(groups, key, offset)
        words.extend(pt for _, _, pt in dec)
    text = lm.norm(" ".join(words), "modern", spaces=True)
    return model.per_char(text)


def main():
    model = lm.load("en-modern", order=4, spaces=True)
    real_key = _d.load_key()
    all_groups = [_d.load_groups(did) for did, _ in _d.DOCS]

    real_sc = score_key(model, all_groups, real_key, 0)
    print(f"Model: en-modern (order=4, spaces=True)")
    print(f"Real key ({real_key}, offset 0): per_char={real_sc:.4f}")

    wrong_offs = [score_key(model, all_groups, real_key, o) for o in range(1, len(real_key))]
    print(
        f"{len(wrong_offs)} wrong offsets of {real_key}: mean={sum(wrong_offs)/len(wrong_offs):.4f}, "
        f"max={max(wrong_offs):.4f}, beats={sum(real_sc > x for x in wrong_offs)}/{len(wrong_offs)}"
    )

    conf_best = []
    for ck in OTHER_KEYS:
        best_o = max(range(len(ck)), key=lambda o: score_key(model, all_groups, ck, o))
        sc = score_key(model, all_groups, ck, best_o)
        conf_best.append((ck, best_o, sc))
    print(
        "Other Confederate keys (best offset): "
        + ", ".join(f"{k}[+{o}]={s:.4f}" for k, o, s in conf_best)
    )

    rng = random.Random(SEED)
    null_sc = []
    for _ in range(N_RANDOM):
        rk = "".join(rng.choice(ALPHA) for _ in range(len(real_key)))
        null_sc.append(score_key(model, all_groups, rk, 0))

    mean = sum(null_sc) / len(null_sc)
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_sc) / len(null_sc))
    mx = max(null_sc)
    z = (real_sc - mean) / sd if sd > 0 else float("inf")
    ge = sum(1 for x in null_sc if x >= real_sc)
    print(
        f"Random {len(real_key)}-letter keys (n={N_RANDOM}): mean={mean:.4f}, sd={sd:.4f}, "
        f"max={mx:.4f}, z={z:.2f}, ge={ge}/{N_RANDOM}, beats={N_RANDOM - ge}/{N_RANDOM}"
    )


if __name__ == "__main__":
    main()
