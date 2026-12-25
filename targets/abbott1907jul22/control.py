#!/usr/bin/env python3
"""Non-circular 5,000-trial shuffled-key English trigram control for abbott1907jul22 (Cat. #7198)."""
import gzip
import json
import math
import os
import random
import re

HERE = os.path.dirname(os.path.abspath(__file__))
KEY_PATH = os.path.join(HERE, "key.tsv")
TRANS_PATH = os.path.join(HERE, "transcription.txt")
OUT_PATH = os.path.join(HERE, "control_results.json")

# Strictly neutral general English prose fallback (no target-specific words)
NEUTRAL_EN_FALLBACK = (
    "it is a truth universally acknowledged that a single man in possession of a good fortune must be "
    "in want of a wife however little known the feelings or views of such a man may be on his first "
    "entering a neighbourhood this truth is so well fixed in the minds of the surrounding families "
    "that he is considered the rightful property of some one or other of their daughters "
    "the sun shone brightly over the green hills and the river flowed quietly through the valley "
    "where the farmers worked in the fields until evening when the bells rang across the village "
    "we received the letter in the morning and walked down the lane to meet our friends at the station "
    "after dinner they sat by the fire and talked about the weather the harvest and the news from london "
    "she promised to write again next week and tell them everything that happened during the journey"
)


def load_english_words():
    for rel in [
        os.path.join(HERE, "..", "..", "lang", "lexicons", "en.json.gz"),
        os.path.join(HERE, "..", "..", "..", "lang", "lexicons", "en.json.gz"),
    ]:
        p = os.path.normpath(rel)
        if os.path.exists(p):
            with gzip.open(p, "rt", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, list):
                return [w for w in data if isinstance(w, str)], "lang/lexicons/en.json.gz"
            if isinstance(data, dict):
                for k in ("words", "lexicon", "vocab"):
                    if isinstance(data.get(k), list):
                        return [w for w in data[k] if isinstance(w, str)], "lang/lexicons/en.json.gz"
                    if isinstance(data.get(k), dict):
                        return list(data[k].keys()), "lang/lexicons/en.json.gz"
                return [k for k in data.keys() if isinstance(k, str) and not k.startswith("_")], "lang/lexicons/en.json.gz"
    return NEUTRAL_EN_FALLBACK.split(), "neutral_english_prose_fallback"


def main():
    key_map = {}
    with open(KEY_PATH, encoding="utf-8") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            key_map[parts[0].strip()] = parts[1].strip()

    cipher_words = []
    with open(TRANS_PATH, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^L\d+:\s*(.*)$", line.strip())
            if m:
                for g in re.split(r"\s{2,}", m.group(1).strip()):
                    toks = g.split()
                    if toks:
                        cipher_words.append(toks)

    words, lex_src = load_english_words()
    counts = {}
    total = 0
    for w in words:
        w2 = "^" + re.sub(r"[^a-z]", "", w.lower()) + "$"
        for i in range(len(w2) - 2):
            tg = w2[i : i + 3]
            counts[tg] = counts.get(tg, 0) + 1
            total += 1
    vocab = len(counts) + 1

    def score_words(kmap):
        ll = 0.0
        n = 0
        for cw in cipher_words:
            pw = "^" + "".join(kmap[t] for t in cw) + "$"
            for i in range(len(pw) - 2):
                c = counts.get(pw[i : i + 3], 0) + 0.1
                ll += math.log(c / (total + 0.1 * vocab))
                n += 1
        return ll / max(n, 1)

    real_score = score_words(key_map)
    rng = random.Random(19070722)
    n_trials = 5000
    klist = sorted(key_map.keys())
    vlist = [key_map[k] for k in klist]
    nulls = []
    for _ in range(n_trials):
        shuf = vlist[:]
        rng.shuffle(shuf)
        nulls.append(score_words(dict(zip(klist, shuf))))

    mean = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / len(nulls))
    z = (real_score - mean) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in nulls if x >= real_score)
    p = (exceed + 1) / (n_trials + 1)

    res = {
        "target": "abbott1907jul22",
        "catalogue_id": 7198,
        "lexicon": lex_src,
        "tokens": sum(len(w) for w in cipher_words),
        "words": len(cipher_words),
        "n_trials": n_trials,
        "seed": 19070722,
        "real_score": round(real_score, 6),
        "null_mean": round(mean, 6),
        "null_sd": round(sd, 6),
        "null_max": round(max(nulls), 6),
        "z": round(z, 3),
        "exceedances": exceed,
        "p": round(p, 6),
    }
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1)
        f.write("\n")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
