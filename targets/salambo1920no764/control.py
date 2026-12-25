#!/usr/bin/env python3
"""Non-circular 5,000-trial random column-order and stream-shuffle controls for salambo1920no764 (Catalogue #12128)."""
import json
import math
import os
import random
import re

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


def load_stream():
    groups = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            groups.extend(s.split())
    return re.sub(r"[^a-z?]", "", "".join(groups).lower())


def decrypt_ragged(stream, W, p2w):
    L = len(stream)
    w2p = [0] * W
    for c, b in enumerate(p2w):
        w2p[b] = c
    q, rem = divmod(L, W)
    pos = 0
    cols = [""] * W
    for b in range(W):
        c = w2p[b]
        h = q + 1 if c < rem else q
        cols[c] = stream[pos : pos + h]
        pos += h
    return "".join(
        cols[c][r]
        for r in range(q + (1 if rem else 0))
        for c in range(rem if r == q else W)
    )


def score_text(txt):
    tot = 0.0
    cnt = 0
    for i in range(len(txt) - 1):
        a, b = txt[i], txt[i + 1]
        if a != "?" and b != "?":
            tot += RU_BIGRAMS.get(a + b, 0.0)
            cnt += 1
    return tot / cnt if cnt else 0.0


def main():
    stream = load_stream()
    with open(os.path.join(HERE, "key.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    W = meta["width"]
    p2w = meta["wire_block_for_each_plain_column_zero_based"]
    obs = score_text(decrypt_ragged(stream, W, p2w))

    rng = random.Random(20261225)
    trials = 5000

    col_scores = []
    col_exceed = 0
    base = list(range(W))
    for _ in range(trials):
        perm = base[:]
        rng.shuffle(perm)
        s = score_text(decrypt_ragged(stream, W, perm))
        col_scores.append(s)
        if s >= obs:
            col_exceed += 1
    col_mean = sum(col_scores) / trials
    col_std = math.sqrt(sum((x - col_mean) ** 2 for x in col_scores) / trials)
    col_z = (obs - col_mean) / col_std if col_std > 0 else 0.0

    chars = [c for c in stream if c != "?"]
    str_scores = []
    str_exceed = 0
    for _ in range(trials):
        sh = chars[:]
        rng.shuffle(sh)
        s = score_text("".join(sh))
        str_scores.append(s)
        if s >= obs:
            str_exceed += 1
    str_mean = sum(str_scores) / trials
    str_std = math.sqrt(sum((x - str_mean) ** 2 for x in str_scores) / trials)
    str_z = (obs - str_mean) / str_std if str_std > 0 else 0.0

    res = {
        "observed_bigram_score": round(obs, 6),
        "trials": trials,
        "column_permutation_control": {
            "null_mean": round(col_mean, 6),
            "null_std": round(col_std, 6),
            "z_score": round(col_z, 4),
            "exceedances": col_exceed,
        },
        "stream_shuffle_control": {
            "null_mean": round(str_mean, 6),
            "null_std": round(str_std, 6),
            "z_score": round(str_z, 4),
            "exceedances": str_exceed,
        },
    }
    with open(os.path.join(HERE, "control_results.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(res, fh, indent=2)
        fh.write("\n")

    print(f"Observed bigram score          : {obs:.5f}")
    print(f"Col-perm null (n={trials})       : mean={col_mean:.5f}, std={col_std:.5f}, z={col_z:+.2f}, exceed={col_exceed}/{trials}")
    print(f"Stream-shuffle null (n={trials}) : mean={str_mean:.5f}, std={str_std:.5f}, z={str_z:+.2f}, exceed={str_exceed}/{trials}")


if __name__ == "__main__":
    main()
