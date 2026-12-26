#!/usr/bin/env python3
"""5,000-trial matched-control Monte Carlo test for loud1880 (Catalogue #1424)."""
import os
import random
import math
from replay import load_key

HERE = os.path.dirname(os.path.abspath(__file__))

# Independent English scoring model (common words + high-frequency bigrams/trigrams)
COMMON_WORDS = {
    "THE", "AND", "YOU", "FOR", "NOT", "BUT", "ARE", "ALL", "CAN", "HAD", "HER", "WAS", "ONE",
    "OUR", "OUT", "DAY", "GET", "HAS", "HIM", "HIS", "HOW", "MAN", "NEW", "NOW", "OLD", "SEE",
    "TWO", "WAY", "WHO", "DID", "ITS", "LET", "PUT", "SAY", "SHE", "TOO", "USE", "WILL", "WITH",
    "THAT", "THIS", "FROM", "THEY", "KNOW", "WANT", "BEEN", "GOOD", "MUCH", "SOME", "TIME",
    "VERY", "WHEN", "COME", "HERE", "JUST", "LIKE", "LONG", "MAKE", "MANY", "MORE", "ONLY",
    "OVER", "SUCH", "TAKE", "THAN", "THEM", "WELL", "WERE", "WHAT", "HAVE", "YOUR", "INTO",
    "WENT", "LEFT", "FEEL", "HOPE", "LOVE", "EVER", "HOME", "WALK", "CARD", "THINK", "HOUSE",
    "WOULD", "ABOUT", "AFTER", "WHICH", "SHALL", "THERE", "THEIR", "BETTER", "DINNER", "EXPECT",
    "SUNDAY", "TUESDAY", "MORNING", "FEELING", "SOMEWHAT", "TO", "IN", "OF", "ON", "AT", "AS",
    "BY", "IF", "IS", "IT", "ME", "MY", "NO", "OR", "SO", "UP", "WE", "AM", "AN", "BE", "DO",
    "GO", "HE", "I", "A", "GOT", "SAW", "TEA", "ANY", "OFF", "MAY", "OWN", "END", "FAR", "FEW",
}

BIGRAMS = {
    "TH": 3.5, "HE": 3.1, "IN": 2.4, "ER": 2.0, "AN": 2.0, "RE": 1.8, "ON": 1.8, "AT": 1.5,
    "EN": 1.5, "ND": 1.4, "TI": 1.3, "ES": 1.3, "OR": 1.3, "TE": 1.2, "OF": 1.2, "ED": 1.2,
    "IS": 1.1, "IT": 1.1, "AL": 1.1, "AR": 1.1, "ST": 1.1, "TO": 1.0, "NT": 1.0, "NG": 1.0,
    "SE": 0.9, "HA": 0.9, "AS": 0.9, "OU": 0.9, "IO": 0.8, "LE": 0.8, "VE": 0.8, "CO": 0.8,
    "ME": 0.8, "DE": 0.8, "HI": 0.8, "RI": 0.8, "RO": 0.8, "IC": 0.7, "NE": 0.7, "EA": 0.7,
    "RA": 0.7, "CE": 0.7, "LI": 0.7, "CH": 0.7, "LL": 0.7, "BE": 0.7, "MA": 0.6, "SI": 0.6,
    "OM": 0.6, "UR": 0.6, "YO": 0.6, "WI": 0.6, "EE": 0.6, "OO": 0.6, "WH": 0.6, "FO": 0.5,
}

TRIGRAMS = {
    "THE": 5.0, "AND": 4.0, "ING": 3.5, "HER": 2.5, "HAT": 2.5, "HIS": 2.5, "THA": 2.5,
    "ERE": 2.5, "FOR": 2.5, "ENT": 2.5, "ION": 2.5, "TER": 2.5, "WAS": 2.5, "YOU": 3.0,
    "ITH": 2.5, "VER": 2.0, "ALL": 2.0, "WIT": 2.0, "THI": 2.0, "TIO": 2.0, "OUL": 2.0,
    "ULD": 2.0, "ILL": 2.0, "WIL": 2.0, "OUT": 2.0, "OME": 2.0, "AVE": 2.0, "HAV": 2.0,
}


def load_words(transcription_path, key_tokens):
    words = []
    with open(transcription_path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            cur = []
            for tok in line.split():
                if tok == "/":
                    if cur:
                        words.append(cur)
                        cur = []
                elif tok in key_tokens:
                    cur.append(tok)
                else:
                    if cur:
                        words.append(cur)
                        cur = []
            if cur:
                words.append(cur)
    return words


def score_mapping(words, mp):
    s = 0.0
    hits = 0
    for w in words:
        pw = "".join(mp[t] for t in w)
        if pw in COMMON_WORDS:
            hits += 1
            s += 4.0 * len(pw)
        for i in range(len(pw) - 1):
            s += BIGRAMS.get(pw[i : i + 2], -0.25)
        for i in range(len(pw) - 2):
            s += TRIGRAMS.get(pw[i : i + 3], 0.0)
    return s, hits


def main(trials=5000, seed=1880):
    key = load_key()
    words = load_words(os.path.join(HERE, "transcription.txt"), set(key.keys()))
    used_toks = sorted({t for w in words for t in w})
    true_vals = [key[t] for t in used_toks]

    true_score, true_hits = score_mapping(words, key)
    rng = random.Random(seed)
    ge_count = 0
    scores = []
    max_rand = -1e9
    max_rand_hits = 0
    for _ in range(trials):
        perm = true_vals[:]
        rng.shuffle(perm)
        mp = dict(zip(used_toks, perm))
        sc, ht = score_mapping(words, mp)
        scores.append(sc)
        if sc >= true_score:
            ge_count += 1
        if sc > max_rand:
            max_rand = sc
            max_rand_hits = ht

    mean_r = sum(scores) / len(scores)
    sd_r = math.sqrt(sum((x - mean_r) ** 2 for x in scores) / len(scores))
    z = (true_score - mean_r) / sd_r if sd_r > 0 else float("inf")
    print(f"Words scored: {len(words)} | Attested cipher tokens: {len(used_toks)}")
    print(f"True key score: {true_score:.2f} (common-word hits: {true_hits}/{len(words)} = {100.0*true_hits/len(words):.1f}%)")
    print(f"Random controls ({trials} trials, seed={seed}):")
    print(f"  mean={mean_r:.2f}, sd={sd_r:.2f}, max={max_rand:.2f} (max word hits={max_rand_hits})")
    print(f"  z-score = {z:.2f}")
    print(f"  exceedances = {ge_count}/{trials} (p < {(ge_count + 1) / (trials + 1):.6f})")


if __name__ == "__main__":
    main()
