"""Non-circular 5,000-trial statistical control for standard1890zit using en-modern order-4 LM."""
import importlib.util
import json
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import lm

_spec = importlib.util.spec_from_file_location("standard1890zit_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def score_text(m, scheme, text):
    s = lm.norm(text, scheme, spaces=False)
    arr = m.encode(s)
    k = len(arr) - 3
    return float(m.score_idx(arr)) / k if k > 0 else float("-inf")


def main():
    spec = lm.registry()[0]["en-modern"]
    scheme = spec["norm"]
    m = lm.load("en-modern", order=4, spaces=False)

    tmap = _d.texts("transcription", "txt")
    tokens = []
    for d in _d.DATES:
        for w, phase in _d.word_phases(_d.words(tmap[d])):
            if w.lower() in _d.FUSED_WORDS:
                continue
            for ch in w.lower():
                tok = f"{phase}/{ch}"
                if tok in _d.KEY:
                    tokens.append(tok)

    obs = score_text(m, scheme, "".join(_d.KEY[t] for t in tokens))
    obs_types = sorted(set(tokens))
    vals = [_d.KEY[t] for t in obs_types]

    rng = random.Random(18901205)
    N = 5000
    nulls = []
    for _ in range(N):
        perm = list(vals)
        rng.shuffle(perm)
        mp = dict(zip(obs_types, perm))
        nulls.append(score_text(m, scheme, "".join(mp[t] for t in tokens)))

    mean = sum(nulls) / N
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / N)
    z = (obs - mean) / sd if sd > 0 else 0.0
    p = (sum(1 for x in nulls if x >= obs) + 1) / (N + 1)
    print(json.dumps({
        "target": "standard1890zit",
        "model": "en-modern (order 4, spaces=False)",
        "tokens": len(tokens),
        "types": len(obs_types),
        "obs": round(obs, 5),
        "null_random_keys": {
            "n": N, "mean": round(mean, 5), "sd": round(sd, 5),
            "max": round(max(nulls), 5), "z": round(z, 2), "p": round(p, 5),
        },
    }, indent=2))


if __name__ == "__main__":
    main()
