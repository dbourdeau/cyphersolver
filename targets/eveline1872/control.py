"""Non-circular 5,000-trial statistical control for eveline1872 using the repository's general de-modern character 4-gram model (lang/lm.py).

Compares the character 4-gram log-probability of the mechanically decoded 38-word text (no corrections) against:
  null 1: 5,000 random word-order permutations of the 38 cipher words (with each word randomly kept forward or reversed)
  null 2: 5,000 random word-order permutations of the 38 already-reversed words (isolating the 5-column vertical transposition)

Run from repository root:
    /usr/bin/python3 targets/eveline1872/control.py"""
import json
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import lm

import importlib.util
_spec = importlib.util.spec_from_file_location("eveline1872_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)

def score_text(m, scheme, words):
    s = lm.norm(" ".join(words), scheme, spaces=False)
    arr = m.encode(s)
    k = len(arr) - 3
    return float(m.score_idx(arr)) / k if k > 0 else float("-inf")

def main():
    spec = lm.registry()[0]["de-modern"]
    scheme = spec["norm"]
    m = lm.load("de-modern", order=4, spaces=False)

    ct = _d.load_cipher_words()
    dec_rows = _d.untranspose(ct)
    pt_words = [pt for _, _, _, pt in dec_rows]
    obs = score_text(m, scheme, pt_words)

    rng = random.Random(18720406)
    N = 5000

    # Null 1: random permutation + random orientation (forward vs reversed)
    n1 = []
    base_ct = [w.lower().replace("ſ", "s") for w in ct]
    for _ in range(N):
        perm = list(base_ct)
        rng.shuffle(perm)
        perm = [w if rng.random() < 0.5 else w[::-1] for w in perm]
        n1.append(score_text(m, scheme, perm))
    m1 = sum(n1) / N
    sd1 = math.sqrt(sum((x - m1) ** 2 for x in n1) / N)
    z1 = (obs - m1) / sd1
    p1 = sum(1 for x in n1 if x >= obs) / N

    # Null 2: random permutation of the 38 decoded words (tests columnar word-order coherence alone)
    n2 = []
    for _ in range(N):
        perm = list(pt_words)
        rng.shuffle(perm)
        n2.append(score_text(m, scheme, perm))
    m2 = sum(n2) / N
    sd2 = math.sqrt(sum((x - m2) ** 2 for x in n2) / N)
    z2 = (obs - m2) / sd2
    p2 = sum(1 for x in n2 if x >= obs) / N

    res = {
        "model": "de-modern (order 4, spaces=False)",
        "tokens": sum(len(w) for w in pt_words),
        "types": len(set("".join(ct).lower())),
        "words": len(pt_words),
        "obs": round(obs, 5),
        "null_perm_orient": {"n": N, "mean": round(m1, 5), "sd": round(sd1, 5), "z": round(z1, 2), "p": p1},
        "null_word_order": {"n": N, "mean": round(m2, 5), "sd": round(sd2, 5), "z": round(z2, 2), "p": p2},
    }
    print(json.dumps(res, indent=2))

if __name__ == "__main__":
    main()
