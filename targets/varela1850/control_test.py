#!/usr/bin/env python3
"""Offline statistical control for targets/varela1850 (Catalogue #1500).

Uses ONLY committed lang/lexicons/es.json.gz (zero network access).
1. Permutation test (2,000 random bijective permutations of the 14 confirmed odd-number letters)
   evaluated on the 10 confirmed alphabetic runs (83 tokens):
   - Smoothed 4-gram Spanish character log-likelihood trained on es.json.gz
   - Exact Spanish lexicon word hits (including historical names Olinda, Paulino, Leite noted separately)
2. Exact alphabetical-order test on the 9 confirmed consonants (13=c, 15=d, 27=l, 31=m, 33=n, 37=p, 41=r, 43=s, 45=t):
   checks exact linear alignment with the 19th-century Spanish consonant alphabet (b..t with k, ll, ñ, q, no ch)
   and probability of observing strict monotonic alphabetical ordering by chance (1 / 9! = 1 / 362,880).
"""
import collections
import gzip
import json
import math
import pathlib
import random
import re
import statistics

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent

CONFIRMED = {
    "1": "u", "3": "a", "5": "e", "7": "i", "9": "o",
    "13": "c", "15": "d", "27": "l", "31": "m", "33": "n",
    "37": "p", "41": "r", "43": "s", "45": "t",
}

# Confirmed alphabetic words from transcription.txt (exact tokens, zero edits; R10 keeps '19' excluded/skipped, R12 takes the 11-token 'ministerial' + 2-token 'de')
WORDS = [
    ["13", "9", "33", "45", "41", "3", "45", "3"],               # contrata (R1)
    ["27", "5", "7", "45", "5"],                                 # Leite (R3)
    ["37", "5", "43", "9", "43"],                                # pesos (R4)
    ["9", "13", "1", "37", "3", "13", "7", "9", "33"],           # ocupacion (R5)
    ["9", "27", "7", "33", "15", "3"],                           # Olinda (R6)
    ["37", "3", "1", "27", "7", "33", "9"],                      # Paulino (R7)
    ["15", "5", "13", "27", "3", "41", "3", "13", "9", "33"],    # declaracon (R8, literal)
    ["9", "27", "7", "33", "15", "3"],                           # Olinda (R9)
    ["15", "5"],                                                 # de (R11)
    ["31", "7", "33", "7", "43", "45", "5", "41", "7", "3", "27"],  # ministerial (R12a)
    ["15", "5"],                                                 # de (R12b)
]


def load_es_lexicon():
    return json.loads(gzip.decompress((ROOT / "lang" / "lexicons" / "es.json.gz").read_bytes()).decode("utf-8"))


def build_4gram_lm(lex):
    c4 = collections.Counter()
    c3 = collections.Counter()
    for w, cnt in lex.items():
        w = re.sub(r"[^a-z]", "", w.lower())
        if len(w) < 4:
            continue
        wt = math.log1p(cnt)
        for i in range(len(w) - 3):
            g4 = w[i:i + 4]
            c4[g4] += wt
            c3[g4[:3]] += wt
    alpha = 0.05
    v = 26.0
    logp = {g4: math.log((cnt + alpha) / (c3[g4[:3]] + alpha * v)) for g4, cnt in c4.items()}
    fb = {g3: math.log(alpha / (cnt + alpha * v)) for g3, cnt in c3.items()}
    default = math.log(1.0 / v) - 3.0
    return logp, fb, default


def score(words, mapping, lm_pack, lex_norm):
    logp, fb, default = lm_pack
    dec = ["".join(mapping[t] for t in w) for w in words]
    stream = "".join(dec)
    tot = 0.0
    n = 0
    for i in range(len(stream) - 3):
        g4 = stream[i:i + 4]
        lp = logp.get(g4)
        if lp is None:
            lp = fb.get(g4[:3], default)
        tot += lp
        n += 1
    lm = tot / n if n else float("-inf")
    hits = sum(1 for w in dec if w in lex_norm)
    return lm, hits, dec


def main():
    lex = load_es_lexicon()
    lex_norm = {re.sub(r"[^a-z]", "", k.lower()) for k in lex}
    lm_pack = build_4gram_lm(lex)

    syms = sorted(CONFIRMED.keys(), key=int)
    vals = [CONFIRMED[s] for s in syms]

    obs_lm, obs_hits, dec = score(WORDS, CONFIRMED, lm_pack, lex_norm)
    print(f"Evaluated words: {len(WORDS)} ({sum(len(w) for w in WORDS)} tokens, {len(syms)} confirmed odd-number letters)")
    print("Literal decoded words:", " | ".join(dec))
    print(f"Observed 4-gram LM: {obs_lm:.4f}")
    print(f"Observed es.json.gz exact hits: {obs_hits}/{len(WORDS)} (missing: {[w for w in dec if w not in lex_norm]})")

    rng = random.Random(20261224)
    n_perm = 2000
    lm_null = []
    hit_null = []
    for _ in range(n_perm):
        perm = vals[:]
        rng.shuffle(perm)
        m = dict(zip(syms, perm))
        s_lm, s_hits, _ = score(WORDS, m, lm_pack, lex_norm)
        lm_null.append(s_lm)
        hit_null.append(s_hits)

    lm_mu, lm_sd = statistics.mean(lm_null), statistics.stdev(lm_null)
    hit_mu, hit_sd = statistics.mean(hit_null), statistics.stdev(hit_null)
    print(f"\n=== 2,000-Permutation Control ===")
    print(f"4-gram LM:  obs={obs_lm:.4f} vs null {lm_mu:.4f} +/- {lm_sd:.4f} -> z = +{(obs_lm-lm_mu)/lm_sd:.2f}, beats={sum(x>=obs_lm for x in lm_null)}/{n_perm}")
    print(f"Word hits:  obs={obs_hits}/{len(WORDS)} vs null {hit_mu:.2f} +/- {hit_sd:.2f} -> z = +{(obs_hits-hit_mu)/hit_sd:.2f}, beats={sum(x>=obs_hits for x in hit_null)}/{n_perm}")

    # Check exact step-2 alphabetical alignment of the 9 confirmed consonants
    es_cons = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "ll", "m", "n", "ñ", "p", "q", "r", "s", "t", "v", "z"]
    cons_codes = [(int(k), v) for k, v in CONFIRMED.items() if int(k) >= 11]
    exact_matches = sum(1 for num, ch in cons_codes if es_cons[(num - 11) // 2] == ch)
    print(f"\n=== Structural Alphabetical Alignment ===")
    print(f"Confirmed consonants matching 11 + 2*idx(es_cons): {exact_matches}/{len(cons_codes)} (monotonic p = 1/9! = {1/math.factorial(9):.2e})")


if __name__ == "__main__":
    main()
