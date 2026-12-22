#!/usr/bin/env python3
"""5,000-permutation non-circular null control for targets/salmen1902jan."""
import gzip
import json
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))

import replay as rp


def main():
    lex_path = os.path.join(REPO, "lang", "lexicons", "de.json.gz")
    with gzip.open(lex_path, "rt", encoding="utf-8") as fh:
        raw_lex = json.load(fh)
    valid = set(w.lower() for w, c in raw_lex.items() if len(w) >= 3 and c >= 2)

    c_lines = rp.cipher_lines()
    true_key = rp._load_key()
    base_codes = [str(i) for i in range(1, 26)]
    umlaut_map = {"1\u0308": "1", "14\u0308": "14", "20\u0308": "20"}
    umlaut_char = {"a": "ä", "o": "ö", "u": "ü"}

    words_toks = [grp for ln in c_lines for grp in ln if grp != ["?"]]

    def score_mapping(kmap):
        hit_chars = 0
        total_chars = 0
        for grp in words_toks:
            chars = []
            for t in grp:
                if t in umlaut_map:
                    b = kmap[umlaut_map[t]]
                    chars.append(umlaut_char.get(b, b))
                else:
                    chars.append(kmap.get(t, "?"))
            w = "".join(chars)
            total_chars += len(w)
            wn = w.replace("ä", "a").replace("ö", "o").replace("ü", "u")
            cand_forms = [w, wn]
            if "i" in w:
                cand_forms.append(w.replace("i", "j", 1))
                cand_forms.append(wn.replace("i", "j", 1))
            if len(w) >= 3 and any(cf in valid for cf in cand_forms):
                hit_chars += len(w)
        return hit_chars / max(1, total_chars)

    base_true = {c: true_key[c] for c in base_codes}
    obs = score_mapping(base_true)

    rng = random.Random(20261220)
    vals = [base_true[c] for c in base_codes]
    null_scores = []
    exceed = 0
    trials = 5000
    for _ in range(trials):
        perm = vals[:]
        rng.shuffle(perm)
        km = dict(zip(base_codes, perm))
        sc = score_mapping(km)
        null_scores.append(sc)
        if sc >= obs:
            exceed += 1

    mean = sum(null_scores) / trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / trials) or 1e-9
    z = (obs - mean) / sd
    res = {
        "target": "salmen1902jan",
        "trials": trials,
        "metric": "lexicon_char_share_len_ge_3",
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
