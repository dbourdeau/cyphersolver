#!/usr/bin/env python3
"""Statistical permutation control for targets/macdonald1900_consular.

NOTE ON METHODOLOGY:
This is a fitted-table permutation control (NOT a blind or held-out test).
The 4-figure consular codebook entries in key.tsv were established using published
parallel plaintexts from Blue Book China No. 3 (1900) (Nos. 112 and 116). This control
tests whether the specific code-to-plaintext assignment reproduces the sequential word
order of the published telegrams far beyond chance under 5,000 random permutations of
the known code-to-value mapping.
"""
import math
import random
import re
from pathlib import Path
from decode import load_key, load_tokens, decode_tokens

HERE = Path(__file__).resolve().parent
N_TRIALS = 5000
SEED = 1900

BLUE_BOOK = {
    "img255": (
        "it is reported that admiral s party is at langfang half way from tien tsin all "
        "communication by telegraph with the latter place is interrupted on the th june the "
        "boxers attacked student interpreters close to the city walls who only escaped by using "
        "fire arms some soldiers yesterday assaulted the secretary of the belgian legation at "
        "the end of legation street the summer legation at the hills which i had officially "
        "handed over to the chinese government was last night totally destroyed by fire i am "
        "sending this telegram by the kiachta route"
    ).split(),
    "img259": (
        "pressing inform relief party the mutinous kansu soldiery who are to day in possession "
        "of the peking terminus may offer them some resistance there the government of china "
        "seems powerless it is useless to wait till troops arrive from singapore if necessary "
        "i hope admirals will not have the least hesitation in depleting their ships"
    ).split(),
}


def norm_words(s):
    return re.findall(r"[a-z]+", s.lower())


def lcs_len(a, b):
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


def score_mapping(docs_units, mapping):
    total = 0
    for slug, units in docs_units.items():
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
    for slug in ("img255", "img259"):
        toks = load_tokens(HERE / f"transcription_{slug}.txt")
        dec = decode_tokens(toks, key, slug=slug)
        units = [code for code, val in dec if code is not None and val is not None]
        docs_units[slug] = units
        used_keys.update(units)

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
        "Control test: targets/macdonald1900_consular (British 4-figure consular code)",
        "Type: Fitted-table permutation control (not a blind or held-out test)",
        f"Documents: img255 (#12480), img259 (#12481)",
        f"Active code entries permuted: {len(pool_keys)}",
        f"Trials: {N_TRIALS} (seed={SEED})",
        f"Metric: Sum of ordered Longest Common Subsequence (LCS) lengths against Blue Book China No. 3 (1900) Nos. 112 & 116",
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
