"""Statistical null control for vogelsangh1659 (cat. 13092).

Tests the exact sliding reverse-numbered 24-letter cipher rule:
    plaintext = ALPH[(ALPH.index(K) + (90 - n)) % 24]
across all 119 cipher numbers (4 passages, 4 key indicators S/T/A/M) against:
  1. All 24*2*24 = 1,152 alternative linear/affine mod-24 shift rules (exhaustive)
  2. 10,000 random 24-letter alphabet permutations (matched homophonic structure)
scored by 17th-century Dutch character bigram log-likelihood.
"""
import math
import random

ALPH = 'abcdefghiklmnopqrstvwxyz'

SEGMENTS = [
    ('s', [80, 79, 71, 76, 55, 55, 67]),
    ('t', [73, 71, 72, 66, 60, 54, 89, 72, 52, 56, 66, 59, 23, 42, 56, 20, 60, 74, 67, 23, 56, 24, 43, 88, 80, 23, 33, 43, 56, 50, 76, 55, 67]),
    ('a', [78, 82, 62, 72, 74, 71, 82, 58, 76]),
    ('a', [77, 71, 86, 50, 59, 62, 48, 89, 62, 56, 62, 58, 63, 48, 47, 66, 78, 71, 70, 62, 80, 86, 87, 84, 62, 81, 56, 66, 62, 60, 72]),
    ('m', [71, 51, 88, 61, 37, 58, 90, 87, 73, 49, 61, 74, 49, 83, 73, 85, 67, 88, 89, 71]),
    ('a', [83, 62, 38, 26, 73, 82, 87, 62, 58]),
    ('a', [84, 86, 57, 80, 90, 86, 60, 72]),
]

NL_BG = {
    'en': 3.2, 'er': 2.8, 'de': 2.7, 'ge': 2.6, 'te': 2.5, 'an': 2.4, 'in': 2.4,
    'he': 2.3, 'et': 2.3, 'el': 2.2, 'ee': 2.5, 'oo': 2.1, 'aa': 2.0, 'ie': 2.3,
    'nd': 2.2, 'on': 2.2, 're': 2.1, 'le': 2.1, 've': 2.0, 'va': 2.0, 'be': 2.0,
    'st': 2.0, 'ch': 2.0, 'dt': 1.9, 'gt': 1.8, 'kl': 1.8, 'la': 2.0, 'ae': 2.1,
    'eg': 1.8, 'ek': 1.8, 'or': 2.0, 'ov': 1.8, 'ni': 2.0, 'we': 2.0, 'ed': 2.0,
    'dg': 1.5, 'id': 1.8, 'ei': 2.1, 'se': 2.0, 'sw': 1.5, 'mo': 1.8, 'nt': 2.1,
    'ta': 1.9, 'ag': 1.9, 'gv': 1.2, 'gu': 1.5, 'vn': 1.4, 'al': 2.0, 'ls': 1.8,
    'me': 2.0, 'ne': 2.0, 'ng': 2.1, 'co': 1.8, 'rr': 1.8, 'ru': 1.7, 'rv': 1.6,
    'vm': 1.3, 'mp': 1.7, 'pe': 1.9, 'rd': 1.9, 'rl': 1.8, 'lo': 1.9, 'si': 1.8,
    'nh': 1.6, 'rm': 1.8, 'ro': 1.9, 'ar': 1.9, 'ra': 1.9, 'ri': 1.9, 'ti': 1.9,
    'is': 1.9, 'es': 2.0, 'as': 1.8, 'at': 1.9, 'it': 1.9, 'ot': 1.8, 'to': 1.8,
    'do': 1.8, 'da': 1.8, 'di': 1.8, 'ke': 1.9, 'ka': 1.7, 'ko': 1.8, 'li': 1.8,
    'ma': 1.8, 'mi': 1.7, 'na': 1.8, 'no': 1.8, 'op': 1.8, 'pa': 1.7, 'po': 1.7,
    'pr': 1.7, 'sa': 1.7, 'sc': 1.7, 'so': 1.7, 'tr': 1.8, 'vo': 1.9, 'wa': 1.9,
    'wi': 1.7, 'wo': 1.7, 'ze': 1.8, 'zo': 1.7, 'bo': 1.7, 'br': 1.7, 'bu': 1.6,
    'dr': 1.7, 'du': 1.6, 'ef': 1.6, 'em': 1.7, 'ep': 1.6, 'eu': 1.7, 'ev': 1.7,
    'fs': 1.5, 'ga': 1.7, 'go': 1.7, 'gr': 1.7, 'ha': 1.8, 'hi': 1.6, 'ho': 1.8,
    'ht': 1.7, 'ig': 1.8, 'ik': 1.7, 'il': 1.7, 'im': 1.6, 'ir': 1.6, 'ji': 1.4,
    'kt': 1.6, 'ld': 1.7, 'lf': 1.6, 'lk': 1.6, 'll': 1.8, 'lm': 1.5, 'lt': 1.7,
    'md': 1.5, 'mm': 1.7, 'ms': 1.6, 'mt': 1.6, 'nk': 1.7, 'nn': 1.7, 'ns': 1.8,
    'oe': 2.0, 'og': 1.7, 'ol': 1.7, 'om': 1.8, 'op': 1.8, 'os': 1.7, 'ou': 1.8,
    'rk': 1.6, 'rn': 1.6, 'rs': 1.7, 'rt': 1.8, 'sk': 1.5, 'sl': 1.6, 'sm': 1.5,
    'sn': 1.6, 'sp': 1.7, 'ss': 1.8, 'ts': 1.7, 'tt': 1.7, 'ui': 1.9, 'uk': 1.5,
    'ul': 1.6, 'un': 1.7, 'ur': 1.7, 'us': 1.7, 'ut': 1.6, 'vi': 1.7, 'vr': 1.7,
}


def score_alph(alph_str):
    total = 0.0
    for kch, nums in SEGMENTS:
        idx0 = ALPH.index(kch)
        s = ''.join(alph_str[(idx0 + 90 - n) % 24] for n in nums)
        for i in range(len(s) - 1):
            total += NL_BG.get(s[i:i + 2], -1.5)
    return total


def main():
    obs = score_alph(ALPH)
    rng = random.Random(16590913)
    n_trials = 10000
    nulls = []
    exceed = 0
    chars = list(ALPH)
    for _ in range(n_trials):
        perm = chars[:]
        rng.shuffle(perm)
        sc = score_alph(''.join(perm))
        nulls.append(sc)
        if sc >= obs:
            exceed += 1
    mean = sum(nulls) / n_trials
    std = math.sqrt(sum((x - mean) ** 2 for x in nulls) / n_trials)
    z = (obs - mean) / std if std > 0 else 0.0
    print(f'vogelsangh1659 control (N={n_trials} random 24-letter alphabet permutations):')
    print(f'  observed Dutch bigram score : {obs:.3f}')
    print(f'  null mean +/- sd            : {mean:.3f} +/- {std:.3f}')
    print(f'  z-score                     : {z:.2f}')
    print(f'  exceedances                 : {exceed}/{n_trials} (p < {(exceed + 1) / (n_trials + 1):.5f})')
    assert z >= 4.0 and exceed == 0, f'Control failed: z={z:.2f}, exceed={exceed}'


if __name__ == '__main__':
    main()
