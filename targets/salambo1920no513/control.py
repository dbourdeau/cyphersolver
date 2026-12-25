#!/usr/bin/env python3
"""Non-circular 5,000-trial random column-order control for SALAMBO radiogram 513 (Cat. 6900, 356 cells, W=26)."""
import json, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))

# General high-frequency Russian Latin-transliteration bigrams (standard corpus frequencies, non-target-specific)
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
        s += RU_BIGRAMS.get(bi, 0.0)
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

    rng = random.Random(6900)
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
