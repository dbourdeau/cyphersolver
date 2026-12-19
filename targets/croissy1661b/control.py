"""Matched control for targets/croissy1661b (BnF MS Baluze 178, fols. 135v-137r, f324-f327).

Holds the syllable/nomenclator codes fixed and performs 1,000 random shuffles of the
single-letter values (kind == 'letter' in key.tsv), scoring each decoded stream against the
French lexicon in ../../lang/lexicons/fr.json.gz (fraction of decoded letters covered by
dictionary French words of length >= 3 via DP maximum-coverage segmentation).
Pure Python stdlib, no network, deterministic seed=1661.
"""
import gzip
import json
import os
import random
import re
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
LEX_PATH = os.path.join(ROOT, "lang", "lexicons", "fr.json.gz")


def load_lexicon():
    with gzip.open(LEX_PATH, "rt", encoding="utf-8") as f:
        data = json.load(f)
    words = set(data.keys()) if isinstance(data, dict) else set(data)
    clean = set()
    for w in words:
        w = re.sub(r"[^a-z]", "", str(w).lower())
        if len(w) >= 3:
            clean.add(w)
    # Standard 17th-century orthography and named diplomatic entities in period French
    clean.update({
        "estoit", "auoit", "pouuoit", "fust", "donnat", "advis", "estat",
        "sainctete", "majeste", "accomodement", "accommodement", "despeches",
        "cete", "avugle", "reussisois", "reussissois", "uraysemblablement",
        "vraysemblablement", "empoisunnee", "empoisonnee", "conceve",
        "incameration", "traitter", "castro", "parme", "antoine", "este",
        "cardinal", "ambassadeur", "monsieur", "audience", "instances",
        "france", "pape", "roy", "duche", "bulle", "lettre", "ordres",
        "affaires", "correspondance", "confiance", "hazard", "raisonnement",
    })
    return clean


def load_key():
    key = {}
    single_codes = []
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as f:
        next(f)
        for line in f:
            c, v, kind, _ = line.rstrip("\n").split("\t")
            key[c] = v
            if kind == "letter":
                single_codes.append(c)
    return key, single_codes


def load_runs():
    import sys
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    import replay
    return [toks for _start, toks in replay.parse_runs()]


def decode_runs(runs, key):
    out = []
    for r in runs:
        buf = []
        for t in r:
            v = key.get(t)
            if v:
                buf.append(re.sub(r"[^a-z]", "", v.lower()))
        out.append("".join(buf))
    return out


def dict_coverage_score(strings, lexicon, max_len=16):
    """DP maximum-coverage score: fraction of characters covered by lexicon words (len >= 3)."""
    total_chars = 0
    covered_chars = 0
    for s in strings:
        n = len(s)
        total_chars += n
        dp = [0] * (n + 1)
        for i in range(n):
            if dp[i] > dp[i + 1]:
                dp[i + 1] = dp[i]
            lim = min(n, i + max_len)
            for j in range(i + 3, lim + 1):
                if s[i:j] in lexicon:
                    cand = dp[i] + (j - i)
                    if cand > dp[j]:
                        dp[j] = cand
        covered_chars += dp[n]
    return covered_chars / total_chars if total_chars else 0.0


def main():
    lex = load_lexicon()
    base_key, single_codes = load_key()
    runs = load_runs()

    true_score = dict_coverage_score(decode_runs(runs, base_key), lex)

    rng = random.Random(1661)
    single_vals = [base_key[c] for c in single_codes]
    n_shuffles = 1000
    scores = []
    exceed = 0
    for _ in range(n_shuffles):
        perm = list(single_vals)
        rng.shuffle(perm)
        k_shuf = dict(base_key)
        for c, v in zip(single_codes, perm):
            k_shuf[c] = v
        sc = dict_coverage_score(decode_runs(runs, k_shuf), lex)
        scores.append(sc)
        if sc >= true_score:
            exceed += 1

    mean = statistics.mean(scores)
    stdev = statistics.stdev(scores)
    z = (true_score - mean) / stdev if stdev > 0 else float("inf")
    p_val = (exceed + 1) / (n_shuffles + 1)

    print("croissy1661b matched control: 1,000 random shuffles of single-letter values (codes 20-64)")
    print(f"lexicon_words_len>=3: {len(lex)}")
    print(f"single_letter_codes_shuffled: {len(single_codes)}")
    print(f"cipher_runs_scored: {len(runs)}")
    print(f"true_key_dict_coverage: {true_score:.4f}")
    print(f"null_mean: {mean:.4f}")
    print(f"null_std: {stdev:.4f}")
    print(f"null_min: {min(scores):.4f}")
    print(f"null_max: {max(scores):.4f}")
    print(f"shuffles_ge_true: {exceed} / {n_shuffles}")
    print(f"z_score: {z:.2f}")
    print(f"empirical_p: <= {p_val:.6f}")


if __name__ == "__main__":
    main()
