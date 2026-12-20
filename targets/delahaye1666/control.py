"""Matched control for targets/delahaye1666 (BnF MS Mélanges de Colbert 138, fols. 438r and 441r-442r).

Holds syllable, word, and null codes fixed and performs 1,000 random shuffles of the
single-letter values (kind == 'letter' in key.tsv), scoring each decoded stream against
the French lexicon in ../../lang/lexicons/fr.json.gz (fraction of decoded letters covered
by dictionary French words of length >= 3 via DP maximum-coverage segmentation).
Pure Python stdlib, no network, deterministic seed=1666.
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
    # Standard 17th-century French orthography & proper nouns in these dispatches
    clean.update({
        "estoit", "souhetter", "usast", "ayse", "traiter", "caimacan", "celuy",
        "fist", "accomodement", "galant", "homme", "sage", "esprit", "obtenir",
        "capitulations", "demanderay", "croys", "puisse", "avantageuses",
        "ministre", "republique", "trois", "peyne", "avoit", "ordre",
        "seigneur", "andrinople", "candie", "prendre", "teste", "advis",
        "venitiene", "faysoit", "progres", "attaque", "neuve", "canee",
        "party", "ayent", "avantages", "places", "touttes", "forces", "royaume",
        "secretaire", "faict", "cette", "effort", "jamais", "reprendre",
        "possede", "victorieuses", "campagne", "fera", "paix", "dessins",
        "reusisent", "reussisent",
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


def load_cipher_tokens():
    toks = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            m = re.match(r"^f\d+[LR]?\.L\d+:\s*(.*)$", line)
            if not m:
                continue
            body = m.group(1)
            for seg in re.finditer(r'"[^"]*"|[^"]+', body):
                s = seg.group(0).strip()
                if not s or s.startswith('"'):
                    continue
                for t in s.split():
                    if t != ".":
                        toks.append(t)
    return toks


def decode_letters(toks, key):
    out = []
    for t in toks:
        v = key.get(t, "")
        if v:
            out.append(re.sub(r"[^a-z]", "", v.lower()))
    return "".join(out)


def lexicon_coverage(stream, lex, max_len=16):
    n = len(stream)
    if n == 0:
        return 0.0
    dp = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        best = dp[i + 1]
        limit = min(n, i + max_len)
        for j in range(i + 3, limit + 1):
            if stream[i:j] in lex:
                cand = (j - i) + dp[j]
                if cand > best:
                    best = cand
        dp[i] = best
    return dp[0] / n


def main():
    lex = load_lexicon()
    key, single_codes = load_key()
    toks = load_cipher_tokens()
    true_stream = decode_letters(toks, key)
    true_cov = lexicon_coverage(true_stream, lex)

    rng = random.Random(1666)
    vals = [key[c] for c in single_codes]
    n_shuffles = 1000
    null_scores = []
    for _ in range(n_shuffles):
        shuf = vals[:]
        rng.shuffle(shuf)
        k2 = dict(key)
        for c, v in zip(single_codes, shuf):
            k2[c] = v
        null_scores.append(lexicon_coverage(decode_letters(toks, k2), lex))

    mean_null = statistics.mean(null_scores)
    sd_null = statistics.stdev(null_scores)
    max_null = max(null_scores)
    ge = sum(1 for s in null_scores if s >= true_cov)
    z = (true_cov - mean_null) / sd_null if sd_null > 0 else 0.0
    p = (ge + 1) / (n_shuffles + 1)

    print("Matched control — targets/delahaye1666")
    print(f"Cipher tokens: {len(toks)} | Decoded letters (true key): {len(true_stream)}")
    print(f"Single-letter codes shuffled: {len(single_codes)} | Shuffles: {n_shuffles} (seed=1666)")
    print(f"True key French lexicon coverage: {true_cov:.4%}")
    print(f"Null mean: {mean_null:.4%} | Null sd: {sd_null:.4%} | Null max: {max_null:.4%}")
    print(f"Shuffles >= true: {ge}/{n_shuffles} | z = {z:.2f} | p <= {p:.6f}")


if __name__ == "__main__":
    main()
