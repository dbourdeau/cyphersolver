"""Non-circular 5,000-trial random permutation control for winschoten1878red.

Null model: keep the exact 152-letter ciphertext sequence across both editorial replies
and randomly permute the 26 alphabet letters 5,000 times, scoring each draw with the
repository's general nl-modern order-4 character LM.

Run from repository root:
    python3 targets/winschoten1878red/control.py
"""
import json
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import lm

DOCS = ["1878-05-01", "1878-05-08"]
SEED = 18780501


def load_tokens():
    key = dict(l.split("\t")[:2] for l in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip())
    toks = []
    for doc_id in DOCS:
        in_doc = False
        for ln in (HERE / f"transcription_{doc_id}.txt").read_text(encoding="utf-8").splitlines():
            if ln.startswith("@ "):
                in_doc = True
                continue
            if in_doc and ln.strip() and not ln.startswith("#"):
                for ch in ln.lower():
                    if ch in key:
                        toks.append(ch)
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

    alpha = [chr(97 + i) for i in range(26)]
    rng = random.Random(SEED)
    N = 5000
    nulls = []
    for _ in range(N):
        perm = list(alpha)
        rng.shuffle(perm)
        mp = dict(zip(alpha, perm))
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
