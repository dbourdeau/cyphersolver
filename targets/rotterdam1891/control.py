"""Non-circular 5,000-trial permutation statistical control for rotterdam1891.

Null model: keep the exact numeric token sequence from transcription.txt and randomly permute
the 26 alphabet values across the 26 numeric positions (1..26) 5,000 times. Score the observed
mechanically decoded text against the 5,000 random monoalphabetic keys using the repository's
general nl-modern order-4 character language model.

Run from repository root:
    python3 targets/rotterdam1891/control.py
"""
import json
import math
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import lm

SEED = 18911117


def load_tokens():
    key = dict(l.split("\t")[:2] for l in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip())
    toks = []
    in_doc = False
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("@ "):
            in_doc = True
            continue
        if not in_doc or not ln.strip() or ln.startswith("#"):
            continue
        cleaned = re.sub(r"\{[^}]*\}", "", ln)
        toks.extend(re.findall(r"\d+", cleaned))
    return toks, key


def score_seq(model, scheme: str, chars: list) -> float:
    s = lm.norm("".join(chars), scheme, spaces=False)
    arr = model.encode(s)
    k = len(arr) - 3
    return float(model.score_idx(arr)) / k if k > 0 else float("-inf")


def main():
    reg = lm.registry()[0]
    m = lm.load("nl-modern", order=4, spaces=False)
    scheme = reg["nl-modern"]["norm"]
    toks, key = load_tokens()
    obs = score_seq(m, scheme, [key[t] for t in toks])

    nums = [str(i) for i in range(1, 27)]
    alpha = [chr(97 + i) for i in range(26)]
    rng = random.Random(SEED)
    N = 5000
    nulls = []
    for _ in range(N):
        perm = list(alpha)
        rng.shuffle(perm)
        mp = dict(zip(nums, perm))
        nulls.append(score_seq(m, scheme, [mp[t] for t in toks]))

    mean = sum(nulls) / N
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / N)
    z = (obs - mean) / sd
    p = sum(1 for x in nulls if x >= obs) / N
    res = {
        "model": "nl-modern",
        "n_trials": N,
        "tokens": len(toks),
        "obs": round(obs, 5),
        "null_mean": round(mean, 5),
        "null_sd": round(sd, 5),
        "z": round(z, 2),
        "p": p,
    }
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
