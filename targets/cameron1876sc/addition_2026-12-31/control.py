#!/usr/bin/env python3
"""Non-circular matched controls for cameron1876sc/addition_2026-12-31 under en-modern (lang/lm.py).

Scores the single 24-letter bijection (forward on p. 73, p. 75, p. 77; inverse on p. 76) against:
  1. All 25 non-trivial Caesar shifts (applied forward to p. 73/75/77 and inverse to p. 76)
  2. 1,000 random 26-letter bijections (applied forward to p. 73/75/77 and inverse to p. 76)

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

_spec = importlib.util.spec_from_file_location("cam1876sc_add_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)

ALPHA = "abcdefghijklmnopqrstuvwxyz"
SEED = 18761201
N_RANDOM = 1000


def _join_text(lines):
    return " ".join(lines).replace("= ", "").replace("-", " ")


def joint_score(model, docs, fwd_tbl, inv_tbl):
    fwd_txt = lm.norm(
        " ".join(_d.decode_line(_join_text(ls), fwd_tbl) for _, d, ls in docs if d == "forward"),
        "modern",
        spaces=True,
    )
    inv_txt = lm.norm(
        " ".join(_d.decode_line(_join_text(ls), inv_tbl) for _, d, ls in docs if d == "inverse"),
        "modern",
        spaces=True,
    )
    s_f = model.per_char(fwd_txt)
    s_i = model.per_char(inv_txt)
    nf = max(1, len(fwd_txt) - model.order + 1)
    ni = max(1, len(inv_txt) - model.order + 1)
    joint = (s_f * nf + s_i * ni) / (nf + ni)
    return joint, s_f, s_i


def main():
    model = lm.load("en-modern", order=4, spaces=True)
    fwd, inv = _d.load_key()
    docs = _d.load_docs()

    real_j, real_f, real_i = joint_score(model, docs, fwd, inv)
    print("Model: en-modern (order=4, spaces=True)")
    print(f"Real bijection: joint={real_j:.4f} (forward p73/75/77={real_f:.4f}, inverse p76={real_i:.4f})")

    # 1. All 25 non-trivial Caesar shifts
    caesar_scores = []
    for shift in range(1, 26):
        cf = {ALPHA[i]: ALPHA[(i - shift) % 26] for i in range(26)}
        ci = {v: k for k, v in cf.items()}
        caesar_scores.append(joint_score(model, docs, cf, ci)[0])
    c_mean = sum(caesar_scores) / len(caesar_scores)
    c_max = max(caesar_scores)
    c_beats = sum(1 for x in caesar_scores if real_j > x)
    print(f"25 Caesar shifts: mean={c_mean:.4f}, max={c_max:.4f}, beats={c_beats}/25")

    # 2. 1,000 random 26-letter bijections
    rng = random.Random(SEED)
    null_scores = []
    for _ in range(N_RANDOM):
        perm = list(ALPHA)
        rng.shuffle(perm)
        rf = {ALPHA[i]: perm[i] for i in range(26)}
        ri = {v: k for k, v in rf.items()}
        null_scores.append(joint_score(model, docs, rf, ri)[0])

    mean = sum(null_scores) / len(null_scores)
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / len(null_scores))
    mx = max(null_scores)
    z = (real_j - mean) / sd if sd > 0 else float("inf")
    ge = sum(1 for x in null_scores if x >= real_j)
    beats = sum(1 for x in null_scores if real_j > x)
    print(
        f"Random bijections (n={N_RANDOM}): mean={mean:.4f}, sd={sd:.4f}, "
        f"max={mx:.4f}, z={z:.2f}, ge={ge}/{N_RANDOM}, beats={beats}/{N_RANDOM}"
    )


if __name__ == "__main__":
    main()
