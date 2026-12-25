#!/usr/bin/env python3
"""Non-circular 5,000-trial random column-order control for salambo1920no463 (Catalogue #12118, 294/588 cells)."""
import json
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))

RU_BIGRAMS = {
    "st": 1.6, "no": 1.6, "to": 1.5, "na": 1.5, "en": 1.5, "ov": 1.5, "ni": 1.5,
    "ra": 1.4, "vo": 1.4, "ko": 1.4, "po": 1.4, "pr": 1.4, "ro": 1.3, "os": 1.3,
    "ne": 1.3, "re": 1.3, "go": 1.3, "ta": 1.2, "ol": 1.2, "al": 1.2, "sk": 1.2,
    "or": 1.2, "es": 1.2, "te": 1.2, "va": 1.2, "ri": 1.1, "ot": 1.1, "le": 1.1,
    "ka": 1.1, "la": 1.1, "el": 1.1, "li": 1.1, "de": 1.1, "me": 1.1, "an": 1.1,
    "ti": 1.1, "in": 1.1, "at": 1.0, "ed": 1.0, "er": 1.0, "et": 1.0, "ie": 1.0,
    "ii": 1.0, "il": 1.0, "is": 1.0, "it": 1.0, "lo": 1.0, "mi": 1.0, "mo": 1.0,
    "od": 1.0, "om": 1.0, "on": 1.0, "op": 1.0, "pe": 1.0, "si": 1.0, "so": 1.0,
    "tr": 1.0, "ve": 1.0, "vi": 1.0, "za": 1.0, "ch": 1.0, "sh": 1.0, "ia": 1.0,
}


def decrypt_partial(ct, W, order):
    N = len(ct)
    q, r = divmod(N, W)
    buf = ["?"] * N
    pos = 0
    for col in order:
        h = q + 1 if col < r else q
        for row in range(h):
            buf[row * W + col] = ct[pos]
            pos += 1
    return "".join(buf)


def score_partial(txt):
    tot = 0.0
    cnt = 0
    for i in range(len(txt) - 1):
        a, b = txt[i], txt[i + 1]
        if a != "?" and b != "?":
            tot += RU_BIGRAMS.get(a + b, 0.0)
            cnt += 1
    return tot / cnt if cnt else 0.0


def main():
    with open(os.path.join(HERE, "ciphertext.txt"), encoding="utf-8") as fh:
        ct = "".join(c for c in fh.read().lower() if c.isalpha() or c == "?")
    with open(os.path.join(HERE, "key.json"), encoding="utf-8") as fh:
        key = json.load(fh)
    W = key["width"]
    order = key["send_to_plain"]
    obs = score_partial(decrypt_partial(ct, W, order))

    rng = random.Random(20261225)
    trials = 5000
    nulls = []
    exceed = 0
    base = list(range(W))
    for _ in range(trials):
        perm = base[:]
        rng.shuffle(perm)
        s = score_partial(decrypt_partial(ct, W, perm))
        nulls.append(s)
        if s >= obs:
            exceed += 1
    mean = sum(nulls) / trials
    std = math.sqrt(sum((x - mean) ** 2 for x in nulls) / trials)
    z = (obs - mean) / std if std > 0 else 0.0

    res = {
        "observed_bigram_score": round(obs, 6),
        "trials": trials,
        "column_permutation_control": {
            "null_mean": round(mean, 6),
            "null_std": round(std, 6),
            "z_score": round(z, 4),
            "exceedances": exceed,
        },
    }
    with open(os.path.join(HERE, "control_results.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(res, fh, indent=2)
        fh.write("\n")

    print(f"Observed bigram score : {obs:.5f}")
    print(f"Null mean (n={trials})   : {mean:.5f}")
    print(f"Null std              : {std:.5f}")
    print(f"Z-score               : {z:+.2f}")
    print(f"Null >= observed      : {exceed}/{trials}")


if __name__ == "__main__":
    main()
