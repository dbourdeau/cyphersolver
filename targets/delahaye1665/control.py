"""Matched control for targets/delahaye1665: four letters in one key (BnF MS Mélanges de Colbert 134bis, fols. 694v-705v and 707r-709r; Mélanges de Colbert 138, fols. 438r and 441r-442r).

Holds syllable, word, and null codes fixed and performs 1,000 random shuffles of the
single-letter values (kind == 'letter' in key.tsv), scoring each decoded stream against
the French lexicon in ../../lang/lexicons/fr.json.gz (fraction of decoded letters covered
by dictionary French words of length >= 3 via DP maximum-coverage segmentation).
Pure Python stdlib, no network, deterministic seed=1665.
"""
import gzip
import json
import os
import random
import re
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
LEX_PATH = os.path.join(ROOT, "lang", "lexicons", "fr.json.gz")

sys.path.insert(0, HERE)
import replay


def load_lexicon():
    with gzip.open(LEX_PATH, "rt", encoding="utf-8") as f:
        data = json.load(f)
    words = set(data.keys()) if isinstance(data, dict) else set(data)
    clean = set()
    for w in words:
        w = re.sub(r"[^a-z]", "", str(w).lower())
        if len(w) >= 3:
            clean.add(w)
    return clean


def load_key_split():
    key = {}
    single_codes = []
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as f:
        next(f)
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            code, val, kind, _src = line.split("\t")
            key[code] = val
            if kind == "letter":
                single_codes.append(code)
    return key, single_codes


def score_streams(runs, key_map, lexicon, max_wlen=16):
    total_chars = 0
    covered_chars = 0
    for _start, toks in runs:
        # Split into alphabetic segments separated by unknown codes
        seg = []
        for t in toks:
            if t in key_map:
                v = key_map[t]
                if v:
                    seg.append(re.sub(r"[^a-z]", "", v.lower()))
            else:
                if seg:
                    s = "".join(seg)
                    c, n = dp_cover(s, lexicon, max_wlen)
                    covered_chars += c
                    total_chars += n
                    seg = []
        if seg:
            s = "".join(seg)
            c, n = dp_cover(s, lexicon, max_wlen)
            covered_chars += c
            total_chars += n
    return (covered_chars / total_chars) if total_chars else 0.0, covered_chars, total_chars


def dp_cover(s, lexicon, max_wlen=16):
    n = len(s)
    if n < 3:
        return 0, n
    dp = [0] * (n + 1)
    for i in range(n):
        if dp[i] > dp[i + 1]:
            dp[i + 1] = dp[i]
        limit = min(n, i + max_wlen)
        for j in range(i + 3, limit + 1):
            if s[i:j] in lexicon:
                cand = dp[i] + (j - i)
                if cand > dp[j]:
                    dp[j] = cand
    return dp[n], n


def main():
    lexicon = load_lexicon()
    key, single_codes = load_key_split()
    runs = replay.parse_runs()

    true_score, true_cov, true_tot = score_streams(runs, key, lexicon)

    rng = random.Random(1665)
    vals = [key[c] for c in single_codes]
    null_scores = []
    n_trials = 1000
    for _ in range(n_trials):
        perm = vals[:]
        rng.shuffle(perm)
        k2 = dict(key)
        for c, v in zip(single_codes, perm):
            k2[c] = v
        sc, _, _ = score_streams(runs, k2, lexicon)
        null_scores.append(sc)

    null_mean = statistics.mean(null_scores)
    null_sd = statistics.stdev(null_scores)
    z = (true_score - null_mean) / null_sd if null_sd else 0.0
    ge_cnt = sum(1 for x in null_scores if x >= true_score)
    p = (ge_cnt + 1) / (n_trials + 1)

    print(f"Target: delahaye1665, four letters (BnF MS Mélanges de Colbert 134bis, fols. 694v-709r; Mélanges de Colbert 138, fols. 438r, 441r-442r)")
    print(f"Lexicon: lang/lexicons/fr.json.gz ({len(lexicon)} words, len >= 3; no custom additions)")
    print(f"Shuffled single-letter codes: {len(single_codes)} (syllables, words, nulls fixed; seed=1665, n={n_trials})")
    print(f"True key coverage: {true_cov}/{true_tot} letters = {true_score:.4f} ({100*true_score:.2f}%)")
    print(f"Null mean: {null_mean:.4f} ({100*null_mean:.2f}%), sd: {null_sd:.4f} ({100*null_sd:.2f}%), max: {max(null_scores):.4f}")
    print(f"z = {z:+.2f}, exceedances = {ge_cnt}/{n_trials}, p = {p:.6f}")


if __name__ == "__main__":
    main()
