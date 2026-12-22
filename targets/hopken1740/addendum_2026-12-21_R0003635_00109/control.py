#!/usr/bin/env python3
"""1,000-trial shuffled-key Swedish trigram control on frozen transcription."""
import gzip
import json
import math
import os
import random
import re

HERE = os.path.dirname(os.path.abspath(__file__))
KEY_PATH = os.path.normpath(os.path.join(HERE, "..", "key_1742.tsv"))
TRANS_PATH = os.path.join(HERE, "transcription.txt")
OUT_PATH = os.path.join(HERE, "control_results.json")
LEX_PATH = os.path.normpath(os.path.join(HERE, "..", "..", "..", "lang", "lexicons", "sv.json.gz"))


def fold_sv(s):
    s = s.lower()
    for a, b in [("å", "a"), ("ä", "a"), ("ö", "o"), ("é", "e"), ("ü", "u")]:
        s = s.replace(a, b)
    return s


def load_key(path):
    k = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#") or line.startswith("code\t") or line.startswith("group\t"):
                continue
            parts = line.split("\t")
            if len(parts) >= 2 and re.fullmatch(r"\d{3,4}", parts[0].strip()):
                k[parts[0].strip()] = parts[1].strip()
    return k


def main():
    key_map = load_key(KEY_PATH)
    with open(TRANS_PATH, encoding="utf-8") as f:
        lines = [l for l in f.read().splitlines() if l.strip() and not l.startswith("#")]
    groups = re.findall(r"\b\d{4}\b", "\n".join(lines))
    mapped = [g for g in groups if g in key_map]

    with gzip.open(LEX_PATH, "rt", encoding="utf-8") as f:
        data = json.load(f)
    words = data if isinstance(data, list) else data.get("words", list(data.keys()))
    counts = {}
    total = 0
    for w in words:
        if not isinstance(w, str):
            continue
        w2 = "^" + re.sub(r"[^a-z]", "", fold_sv(w)) + "$"
        for i in range(len(w2) - 2):
            tg = w2[i:i+3]
            counts[tg] = counts.get(tg, 0) + 1
            total += 1
    vocab = len(counts) + 1

    def score(text):
        clean = re.sub(r"[^a-z]+", " ", fold_sv(text)).strip()
        s = "^" + clean.replace(" ", "$^") + "$"
        ll = 0.0
        n = 0
        for i in range(len(s) - 2):
            c = counts.get(s[i:i+3], 0) + 0.1
            ll += math.log(c / (total + 0.1 * vocab))
            n += 1
        return ll / max(n, 1)

    real_score = score("".join(key_map[g] for g in mapped))
    rng = random.Random(1741)
    klist = sorted(key_map.keys())
    vlist = [key_map[k] for k in klist]
    nulls = []
    for _ in range(1000):
        shuf = vlist[:]
        rng.shuffle(shuf)
        smap = dict(zip(klist, shuf))
        nulls.append(score("".join(smap[g] for g in mapped)))
    mean = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / len(nulls))
    z = (real_score - mean) / sd
    exceed = sum(1 for x in nulls if x >= real_score)
    res = {
        "n_trials": 1000,
        "seed": 1741,
        "mapped_groups": len(mapped),
        "total_groups": len(groups),
        "real_score": round(real_score, 4),
        "null_mean": round(mean, 4),
        "null_sd": round(sd, 4),
        "null_max": round(max(nulls), 4),
        "z_score": round(z, 2),
        "p_value": round((exceed + 1) / 1001, 5),
        "exceed_count": exceed,
        "lexicon": "lang/lexicons/sv.json.gz",
        "key_file": "../key_1742.tsv",
    }
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
