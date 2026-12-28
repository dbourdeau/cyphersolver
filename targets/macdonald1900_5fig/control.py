#!/usr/bin/env python3
"""Statistical permutation control for targets/macdonald1900_5fig.

NOTE ON METHODOLOGY:
This is a fitted-table permutation control (NOT a blind or held-out test).
The 122-entry codebook in key.tsv was established using published parallel plaintexts
from Blue Book China No. 3 (1900) (Nos. 56 and 61). This control tests whether the
specific code-to-plaintext assignment reproduces the sequential word order of the
published telegrams far beyond chance under 5,000 random permutations of the known
code-to-value mapping.
"""
import math
import random
import re
from pathlib import Path
from decode import load_key, load_tokens, decode_tokens

HERE = Path(__file__).resolve().parent
N_TRIALS = 5000
SEED = 1900

# Verbatim parallel plaintext word sequences from Blue Book China No. 3 (1900)
# in exact printed order and wording (Cd. 257, Nos. 56 & 61).
BLUE_BOOK = {
    "img049": (
        "legation guards my telegram of to day provided that the number does not exceed that of "
        "thirty for each legation as on the last occasion the yamen have given their consent to "
        "the guards coming to peking a report which has however not been confirmed has come from "
        "tien tsin that the french and russian guard coming up the river to tien tsin turned back "
        "owing to threats on the part of the chinese that they would open fire on them it was "
        "decided this morning at a meeting of the foreign representatives to at once bring up "
        "the guards that are ready these probably include the british american italian and japanese"
    ).split(),
    "img069": (
        "the city is comparatively quiet but murders of christian converts and the destruction of "
        "missionary property in outlying districts occur every day and the situation still remains "
        "serious the situation at the palace is i learn from a reliable authority very strained "
        "the empress dowager does not dare to put down the boxers although wishing to do so on "
        "account of the support given them by prince tuan father of the hereditary prince and "
        "other conservative manchus and also because of their numbers"
    ).split(),
    "img073": (
        "the city is comparatively quiet but murders of christian converts and the destruction of "
        "missionary property in outlying districts occur every day and the situation still remains "
        "serious the situation at the palace is i learn from a reliable authority very strained "
        "the empress dowager does not dare to put down the boxers although wishing to do so on "
        "account of the support given them by prince tuan father of the hereditary prince and "
        "other conservative manchus and also because of their numbers"
    ).split(),
}


def norm_words(s):
    return re.findall(r"[a-z]+", s.lower())


def lcs_len(a, b):
    # Classic O(len(a)*len(b)) DP LCS length
    dp = [0] * (len(b) + 1)
    for x in a:
        prev = 0
        for j, y in enumerate(b, 1):
            cur = dp[j]
            if x == y:
                dp[j] = prev + 1
            elif dp[j - 1] > cur:
                dp[j] = dp[j - 1]
            prev = cur
    return dp[-1]


def score_mapping(docs_decoded_codes, mapping):
    total = 0
    for slug, units in docs_decoded_codes.items():
        words = []
        for u in units:
            v = mapping.get(u)
            if v and v not in ("full stop", "end sign"):
                words.extend(norm_words(v))
        total += lcs_len(words, BLUE_BOOK[slug])
    return total


def main():
    key = load_key(HERE / "key.tsv")
    docs_units = {}
    used_keys = set()
    for slug in ("img049", "img069", "img073"):
        toks = load_tokens(HERE / f"transcription_{slug}.txt")
        dec = decode_tokens(toks, key)
        units = [code for code, val in dec if code is not None and val is not None]
        docs_units[slug] = units
        used_keys.update(units)

    # Restrict permutation pool to the active lexical/control keys present in the 3 telegrams
    pool_keys = sorted(used_keys)
    pool_vals = [key[k] for k in pool_keys]
    real_score = score_mapping(docs_units, key)

    rng = random.Random(SEED)
    null_scores = []
    exceed = 0
    for _ in range(N_TRIALS):
        shuffled = pool_vals[:]
        rng.shuffle(shuffled)
        perm = dict(zip(pool_keys, shuffled))
        sc = score_mapping(docs_units, perm)
        null_scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = sum(null_scores) / len(null_scores)
    var = sum((x - mean) ** 2 for x in null_scores) / len(null_scores)
    sd = math.sqrt(var) if var > 0 else 1e-9
    z = (real_score - mean) / sd

    lines = [
        "Control test: targets/macdonald1900_5fig (British 5-figure China code)",
        "Type: Fitted-table permutation control (not a blind or held-out test)",
        f"Documents: img049 (#12490), img069 (#12492), img073 (#12493)",
        f"Active code entries permuted: {len(pool_keys)}",
        f"Trials: {N_TRIALS} (seed={SEED})",
        f"Metric: Sum of ordered Longest Common Subsequence (LCS) lengths against Blue Book China No. 3 (1900) Nos. 56 & 61",
        f"Real key score: {real_score}",
        f"Null mean: {mean:.3f}, Null SD: {sd:.3f}, Null max: {max(null_scores)}",
        f"z-score: {z:.2f}",
        f"Exceedances (>= real): {exceed}/{N_TRIALS}",
        f"Verdict: {'PASS' if (z >= 4.0 and exceed == 0) else 'FAIL'}",
    ]
    report = "\n".join(lines) + "\n"
    (HERE / "control.txt").write_text(report, encoding="utf-8", newline="\n")
    print(report, end="")


if __name__ == "__main__":
    main()
