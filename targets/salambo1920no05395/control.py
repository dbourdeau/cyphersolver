#!/usr/bin/env python3
"""Non-circular 5,000-trial random column-order control for SALAMBO radiogram 05395 (Cat. 12121, 395 cells, W=25)."""
import json, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))

# Fixed general German + Latin-transliterated Russian high-frequency bigrams (zero target-specific words)
DE_RU_BIGRAMS = {
    "en": 1.6, "er": 1.6, "st": 1.5, "in": 1.5, "nd": 1.5, "te": 1.5, "ne": 1.4,
    "de": 1.4, "ei": 1.4, "ie": 1.4, "ge": 1.4, "re": 1.4, "un": 1.3, "es": 1.3,
    "an": 1.3, "be": 1.3, "no": 1.3, "to": 1.3, "na": 1.3, "ra": 1.3, "ni": 1.3,
    "or": 1.2, "on": 1.2, "it": 1.2, "ng": 1.2, "et": 1.2, "ri": 1.2, "le": 1.2,
    "nt": 1.2, "ov": 1.2, "po": 1.2, "pr": 1.2, "ro": 1.2, "os": 1.2, "ko": 1.2,
    "di": 1.1, "se": 1.1, "ss": 1.1, "rt": 1.1, "el": 1.1, "us": 1.1, "ar": 1.1,
    "is": 1.1, "ig": 1.1, "ve": 1.1, "ta": 1.1, "al": 1.1, "ol": 1.1, "go": 1.1,
    "at": 1.0, "ed": 1.0, "li": 1.0, "me": 1.0, "mi": 1.0, "mo": 1.0, "od": 1.0,
    "om": 1.0, "op": 1.0, "ot": 1.0, "si": 1.0, "so": 1.0, "ti": 1.0, "tr": 1.0,
    "va": 1.0, "vi": 1.0, "vo": 1.0, "ia": 1.0, "eu": 1.0, "au": 1.0, "ch": 1.0,
}

def decrypt(ct, order):
    W = len(order)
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

def score_text(txt):
    s = 0.0
    n = 0
    for i in range(len(txt) - 1):
        bi = txt[i:i+2]
        if "?" in bi:
            continue
        s += DE_RU_BIGRAMS.get(bi, 0.0)
        n += 1
    return s / n if n else 0.0

def main():
    with open(os.path.join(HERE, "ciphertext.txt"), "r", encoding="utf-8") as f:
        ct = "".join(c for c in f.read().lower() if c.isalpha() or c == "?")
    with open(os.path.join(HERE, "key.json"), "r", encoding="utf-8") as f:
        key = json.load(f)
    order = key["send_to_plain"]
    W = len(order)
    obs = score_text(decrypt(ct, order))

    rng = random.Random(12121)
    trials = 5000
    null_scores = []
    exceed = 0
    base = list(range(W))
    for _ in range(trials):
        perm = base[:]
        rng.shuffle(perm)
        sc = score_text(decrypt(ct, perm))
        null_scores.append(sc)
        if sc >= obs:
            exceed += 1
    mean = sum(null_scores) / trials
    std = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / trials)
    z = (obs - mean) / std if std > 0 else 0.0
    print(f"Observed bigram score : {obs:.5f}")
    print(f"Null mean (n={trials})   : {mean:.5f}")
    print(f"Null std              : {std:.5f}")
    print(f"Z-score               : {z:+.2f}")
    print(f"Null >= observed      : {exceed}/{trials}")
    assert exceed == 0 and z > 5.0

if __name__ == "__main__":
    main()
