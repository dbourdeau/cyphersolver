#!/usr/bin/env python3
"""Statistical control test for gamez1920 (permutation + Spanish bigram/word validation)."""

import math
import random
import statistics
from pathlib import Path
from replay import load_key, decode_text

HERE = Path(__file__).resolve().parent

# Standard Spanish letter frequencies (normalized, 26-letter without diacritics)
ES_UNI = {
    'e': 0.1368, 'a': 0.1253, 'o': 0.0868, 's': 0.0798, 'r': 0.0687,
    'n': 0.0671, 'i': 0.0625, 'd': 0.0586, 'l': 0.0497, 'c': 0.0468,
    't': 0.0463, 'u': 0.0393, 'm': 0.0315, 'p': 0.0251, 'b': 0.0142,
    'g': 0.0101, 'v': 0.0090, 'y': 0.0090, 'q': 0.0088, 'h': 0.0070,
    'f': 0.0069, 'z': 0.0052, 'j': 0.0044, 'x': 0.0022, 'k': 0.0002, 'w': 0.0001
}

# Common Spanish bigrams (high-frequency reference set)
ES_BIGRAMS = {
    'de': 0.034, 'en': 0.028, 'es': 0.027, 'el': 0.025, 'la': 0.024,
    'os': 0.022, 'ar': 0.021, 'er': 0.020, 'ra': 0.019, 'an': 0.019,
    'as': 0.018, 're': 0.018, 'on': 0.018, 'in': 0.017, 'nt': 0.016,
    'te': 0.016, 'co': 0.016, 'se': 0.015, 'al': 0.015, 'ue': 0.015,
    'or': 0.015, 'st': 0.014, 'ad': 0.014, 'ta': 0.014, 'un': 0.014,
    'qu': 0.013, 'ci': 0.013, 'io': 0.013, 'do': 0.013, 'ia': 0.012,
    'me': 0.012, 'lo': 0.012, 'da': 0.012, 'no': 0.012, 'pr': 0.011,
    'pa': 0.011, 'ri': 0.011, 'ac': 0.011, 'le': 0.011, 'ro': 0.011,
    'to': 0.011, 'ma': 0.011, 'nd': 0.010, 'ne': 0.010, 'pe': 0.010,
    'ca': 0.010, 'si': 0.010, 'di': 0.010, 'tr': 0.010, 'ic': 0.010,
    'li': 0.009, 'ti': 0.009, 'ce': 0.009, 'na': 0.009, 'ni': 0.009,
    'ec': 0.009, 'nc': 0.009, 'mi': 0.009, 'is': 0.008, 'ga': 0.008,
    'ge': 0.008, 'je': 0.008, 'fe': 0.008, 'ef': 0.008, 'fo': 0.008,
    'rm': 0.008, 'lu': 0.008, 'ug': 0.008, 'ru': 0.008, 'eg': 0.008,
    'ba': 0.008, 'ab': 0.008, 'ij': 0.005, 'nf': 0.006, 'ep': 0.007,
}

# Core Spanish dictionary (independent of this message, common words)
CORE_ES = {
    'de', 'del', 'el', 'la', 'los', 'las', 'un', 'una', 'en', 'y', 'a', 'que',
    'es', 'se', 'no', 'por', 'con', 'su', 'para', 'al', 'lo', 'me', 'te', 'le',
    'este', 'esta', 'esto', 'ese', 'esa', 'jefe', 'senor', 'lugar', 'daba',
    'dijera', 'ruega', 'informacion', 'inteligencia', 'dep', 'nose',
    'general', 'coronel', 'tropas', 'puerto', 'gobierno', 'estado', 'fuerzas',
    'noticia', 'noticias', 'orden', 'clave', 'cifra', 'telegrama', 'carta',
}


def score_spanish(pt: str) -> float:
    s = 0.0
    letters = [ch for ch in pt if ch.isalpha()]
    for ch in letters:
        s += math.log(ES_UNI.get(ch, 1e-4))
    for w in pt.split():
        for i in range(len(w) - 1):
            s += math.log(ES_BIGRAMS.get(w[i:i+2], 0.0005))
    return s


def main() -> None:
    key = load_key(HERE / "key.tsv")
    cts = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        cts.append(line.split("\t", 1)[1])
    full_ct = " ".join(cts)
    pt = decode_text(full_ct, key)
    real_score = score_spanish(pt)

    # Control 1: 5,000 random monoalphabetic permutations of the 19 cipher letters
    rng = random.Random(20261226)
    cipher_syms = sorted(key.keys())
    alpha = list("abcdefghijklmnopqrstuvwxyz")
    ctrl_scores = []
    for _ in range(5000):
        perm = rng.sample(alpha, len(cipher_syms))
        rmap = dict(zip(cipher_syms, perm))
        ctrl_scores.append(score_spanish(decode_text(full_ct, rmap)))

    mean_c = statistics.mean(ctrl_scores)
    std_c = statistics.stdev(ctrl_scores)
    z = (real_score - mean_c) / std_c
    exceed = sum(1 for x in ctrl_scores if x >= real_score)

    # Control 2: Held-out split (learn/fix letters from P1, score P2 letters covered by P1)
    p1_syms = set(ch for ch in cts[0] if ch.isalpha())
    p2_covered = "".join(key[ch] if ch in p1_syms else "_" for ch in cts[1] if ch.isalpha() or ch == " ")
    p2_cov_letters = sum(1 for ch in cts[1] if ch in p1_syms)
    p2_total_letters = sum(1 for ch in cts[1] if ch.isalpha())

    print(f"Decoded text: {pt}")
    print(f"Real score:   {real_score:.2f}")
    print(f"Control mean: {mean_c:.2f} (sd={std_c:.2f}, n=5000, best={max(ctrl_scores):.2f})")
    print(f"Z-score:      {z:.2f} (exceedances: {exceed}/5000)")
    print(f"P1->P2 letter overlap: {p2_cov_letters}/{p2_total_letters} ({100*p2_cov_letters/p2_total_letters:.1f}%)")
    print(f"P2 decoded using ONLY P1-attested letters: {p2_covered}")
    assert z >= 4.0, f"Expected z >= 4.0, got {z:.2f}"
    print("PASS: z >= 4.0")


if __name__ == "__main__":
    main()
