#!/usr/bin/env python3
"""Non-circular 5,000-trial random column-order control for SALAMBO radiogram 798 (93809, frozen Key 93)."""
import json, math, os, random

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

def dec_score(s_full, W, order):
    bh, rem = divmod(len(s_full), W)
    cols = [""] * W
    off = 0
    for c in order:
        h = bh + (1 if c < rem else 0)
        cols[c] = s_full[off : off + h]
        off += h
    pt = "".join(cols[c][r] for r in range(bh + 1) for c in range(W) if r < len(cols[c]))
    pairs = [pt[i : i + 2] for i in range(len(pt) - 1) if "?" not in pt[i : i + 2]]
    return sum(RU_BIGRAMS.get(p, 0.0) for p in pairs) / len(pairs)

def main():
    key = json.load(open(os.path.join(HERE, "key.json"), encoding="utf-8"))
    ct = "".join(c for c in open(os.path.join(HERE, "ciphertext.txt"), encoding="utf-8").read().lower() if c.isalpha() or c == "?")
    W, N = key["width"], key["declared_length"]
    order = key["readout_order_zero_based"]
    for gap in sorted(key.get("gap_insertions", []), key=lambda g: g["wire_offset"], reverse=True):
        off = gap["wire_offset"]
        ct = ct[:off] + "?" * gap["length"] + ct[off:]
    s_full = ct + "?" * (N - len(ct))
    obs = dec_score(s_full, W, order)

    rng = random.Random(20261225)
    trials = 5000
    nulls, exc = [], 0
    base = list(range(W))
    for _ in range(trials):
        perm = base[:]
        rng.shuffle(perm)
        sc = dec_score(s_full, W, perm)
        nulls.append(sc)
        if sc >= obs:
            exc += 1
    m = sum(nulls) / trials
    sd = math.sqrt(sum((x - m) ** 2 for x in nulls) / trials)
    z = (obs - m) / sd
    print(f"Observed bigram score : {obs:.5f}")
    print(f"Null mean (n={trials})   : {m:.5f}")
    print(f"Null std              : {sd:.5f}")
    print(f"Z-score               : {z:+.2f}")
    print(f"Null >= observed      : {exc}/{trials}")

if __name__ == "__main__":
    main()
