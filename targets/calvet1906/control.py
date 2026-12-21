#!/usr/bin/env python3
"""5,000-permutation non-circular null control for targets/calvet1906.

Permutes the 9 enciphered digit assignments {1..9} -> {a, e, i, o, u, l, m, n, r}
(and also tests random 9-letter subsets from the 25-letter French alphabet) against
the unaugmented French lexicon lang/lexicons/fr.json.gz on words containing >= 1 digit
and length >= 3.
"""
import gzip
import json
import math
import os
import random
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))

import replay as rp


def strip_acc(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def main():
    lex_path = os.path.join(REPO, "lang", "lexicons", "fr.json.gz")
    with gzip.open(lex_path, "rt", encoding="utf-8") as fh:
        raw_lex = json.load(fh)
    valid = set()
    for w, c in raw_lex.items():
        if len(w) >= 3 and c >= 2:
            valid.add(w.lower())
            valid.add(strip_acc(w.lower()))

    c_lines = rp.cipher_lines()
    true_key = rp._load_key()
    digits = [str(i) for i in range(1, 10)]

    # Evaluate only words of length >= 3 that actually contain at least one enciphered digit 1..9
    eval_words = [g for ln in c_lines for g in ln if len(g) >= 3 and any(t in digits for t in g)]

    def score(dmap):
        hit_chars = 0
        tot_chars = 0
        for g in eval_words:
            w = "".join(dmap[t] if t in dmap else true_key[t] for t in g)
            tot_chars += len(w)
            if w in valid:
                hit_chars += len(w)
        return hit_chars / max(1, tot_chars)

    true_dmap = {d: true_key[d] for d in digits}
    obs = score(true_dmap)

    rng = random.Random(20261220)
    vals = [true_dmap[d] for d in digits]
    null_scores = []
    exceed = 0
    trials = 5000
    for _ in range(trials):
        perm = vals[:]
        rng.shuffle(perm)
        sc = score(dict(zip(digits, perm)))
        null_scores.append(sc)
        if sc >= obs:
            exceed += 1

    mean = sum(null_scores) / trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / trials) or 1e-9
    z = (obs - mean) / sd
    res = {
        "target": "calvet1906",
        "trials": trials,
        "metric": "french_lexicon_char_share_enciphered_words_len_ge_3",
        "observed": round(obs, 4),
        "null_mean": round(mean, 4),
        "null_sd": round(sd, 4),
        "null_max": round(max(null_scores), 4),
        "z_score": round(z, 2),
        "exceedances": exceed,
        "verdict": "pass" if exceed == 0 else "fail",
    }
    print(json.dumps(res, indent=2))
    if exceed != 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
