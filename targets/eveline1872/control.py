"""Non-circular 5,000-trial statistical control for eveline1872 across all three April 1872 notices (208 grid words, 1,089 cipher letters) using the repository's general de-modern order-5 (spaces=True) character language model (lang/lm.py).

Tests:
  null 1: 5,000 random word-order permutations + random orientation (forward vs reversed)
  null 2: 5,000 random word-order permutations of the already-reversed words (isolating the 5-column vertical transposition)

Run:
    python3 control.py"""
import importlib.util
import json
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent


def find_repo_root():
    for p in [HERE, *HERE.parents]:
        if (p / "lang" / "lm.py").exists():
            return p
    raise RuntimeError("Could not locate repo root containing lang/lm.py")


ROOT = find_repo_root()
sys.path.insert(0, str(ROOT))
from lang import lm  # noqa: E402

_spec = importlib.util.spec_from_file_location("eveline1872_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def score_text(m, scheme, words):
    s = lm.norm(" ".join(words), scheme, spaces=True)
    arr = m.encode(s)
    k = len(arr) - 4
    return float(m.score_idx(arr)) / k if k > 0 else float("-inf")


def main():
    spec = lm.registry()[0]["de-modern"]
    scheme = spec["norm"]
    m = lm.load("de-modern", order=5, spaces=True)

    all_ct = []
    all_pt = []
    for n in _d.NOTICES:
        rows, _ = _d.untranspose(n)
        for _, _, cw, pt in rows:
            all_ct.append(_d.strip_punct(cw).lower().replace("ſ", "s"))
            all_pt.append(_d.strip_punct(pt))

    obs = score_text(m, scheme, all_pt)
    rng = random.Random(18720413)
    N = 5000

    n1 = []
    for _ in range(N):
        perm = list(all_ct)
        rng.shuffle(perm)
        perm = [w if rng.random() < 0.5 else w[::-1] for w in perm]
        n1.append(score_text(m, scheme, perm))
    m1 = sum(n1) / N
    sd1 = math.sqrt(sum((x - m1) ** 2 for x in n1) / N)
    z1 = (obs - m1) / sd1
    p1 = sum(1 for x in n1 if x >= obs) / N

    n2 = []
    for _ in range(N):
        perm = list(all_pt)
        rng.shuffle(perm)
        n2.append(score_text(m, scheme, perm))
    m2 = sum(n2) / N
    sd2 = math.sqrt(sum((x - m2) ** 2 for x in n2) / N)
    z2 = (obs - m2) / sd2
    p2 = sum(1 for x in n2 if x >= obs) / N

    res = {
        "model": "de-modern (order 5, spaces=True)",
        "notices": 3,
        "words": len(all_pt),
        "tokens": sum(len(w) for w in all_pt),
        "types": len(set("".join(all_ct))),
        "obs": round(obs, 5),
        "null_perm_orient": {"n": N, "mean": round(m1, 5), "sd": round(sd1, 5), "z": round(z1, 2), "p": p1},
        "null_word_order": {"n": N, "mean": round(m2, 5), "sd": round(sd2, 5), "z": round(z2, 2), "p": p2},
    }
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
