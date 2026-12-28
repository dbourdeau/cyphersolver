"""Statistical null control for gerbier1653 (cat. 13086).

Tests the recovered alphabetical homophonic key (1-8=g,h,i; 10-56=a-f,k-y)
over all 344 alphabetic cipher numbers (44 runs) against 10,000 random
permutations of the 48 observed code-to-letter assignments (preserving the exact
homophone multiplicity distribution) using an English character bigram model.
"""
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))

RUNS = [[32, 33, 45, 20, 44], [42, 23, 13, 17, 21, 10, 47, 22], [33, 41, 18, 22, 42], [37, 12, 41, 8, 28, 11, 30, 22, 31, 46], [37, 42, 35, 24, 25, 23, 43, 23, 17, 42, 20, 45], [38, 42, 21, 8, 50, 19, 46, 5, 13, 27], [46, 42, 23, 10, 45, 55], [14, 42, 55, 15, 22, 19], [17, 4, 13, 4, 2, 6, 45, 12, 14, 27, 23], [44, 3, 20, 18, 18, 19, 7, 32, 2], [15, 27, 33, 50, 19], [29, 55, 28, 13, 19, 56, 29, 35, 46, 4, 20, 42], [44, 8, 43, 46, 22, 42, 44], [14, 42, 33, 29, 27, 22, 56], [44, 13, 16, 26, 50, 8, 28, 77], [46, 4, 20, 44, 22, 11, 43], [46, 4, 23, 4, 2, 21], [3, 21, 23, 42, 20], [44, 47, 43, 37, 23, 16, 46], [2, 23, 46, 45, 33, 50, 23, 41], [17, 42, 22, 18, 8, 46], [44, 46, 13, 45, 22, 44, 11, 24, 24, 10, 6, 42, 21, 44], [14, 35, 36, 26, 23, 43, 52, 41, 6, 45, 46, 20, 32], [16, 33, 29, 30, 6, 43, 44, 5, 35, 32], [32, 13, 46, 48, 42, 22], [11, 28, 27, 35, 50, 52, 10, 32, 17, 22], [16, 34, 29, 22, 34, 49, 22, 42], [2, 23, 45, 46, 36, 24, 25], [21, 32, 1, 13, 2, 23, 18], [50, 23, 31, 46, 22, 42, 44], [35, 47, 20, 42], [42, 8, 29, 22], [28, 20, 13, 47, 23], [28, 50, 41, 17, 4], [52, 3, 22, 41, 20, 51, 8, 46, 3], [14, 41, 23, 12, 46, 3, 20], [10, 2, 6, 45, 13, 46, 20], [12, 16, 17, 33, 48, 32, 45, 22], [18, 13, 31, 2, 22, 41, 35, 47, 43], [33, 42, 6, 2, 8, 31, 12, 27, 28, 17, 36, 37, 38, 56, 23, 43], [14, 36, 32, 19, 43], [24, 13, 5, 45, 3], [17, 42, 23, 18, 5, 46], [43, 11, 25, 22, 16, 33, 32, 19, 47, 16, 45, 23]]

EN_BG = {
    'th': 3.5, 'he': 3.3, 'in': 3.1, 'er': 3.0, 'an': 2.9, 're': 2.9, 'on': 2.8,
    'at': 2.7, 'en': 2.7, 'nd': 2.7, 'ti': 2.6, 'es': 2.6, 'or': 2.6, 'te': 2.6,
    'of': 2.5, 'ed': 2.5, 'is': 2.5, 'it': 2.5, 'al': 2.5, 'ar': 2.5, 'st': 2.5,
    'to': 2.5, 'nt': 2.5, 'ng': 2.4, 'se': 2.4, 'ha': 2.4, 'as': 2.4, 'ou': 2.4,
    'io': 2.3, 'le': 2.3, 've': 2.3, 'co': 2.3, 'me': 2.3, 'de': 2.3, 'hi': 2.2,
    'ri': 2.3, 'ro': 2.3, 'ic': 2.2, 'ne': 2.3, 'ea': 2.3, 'ra': 2.3, 'ce': 2.2,
    'li': 2.2, 'ch': 2.2, 'll': 2.3, 'be': 2.2, 'ma': 2.2, 'si': 2.2, 'om': 2.2,
    'ur': 2.2, 'ca': 2.1, 'el': 2.2, 'ta': 2.2, 'la': 2.2, 'ns': 2.1, 'di': 2.1,
    'fo': 2.1, 'ho': 2.1, 'pe': 2.1, 'ec': 2.1, 'pr': 2.1, 'no': 2.1, 'ct': 2.1,
    'us': 2.1, 'ac': 2.1, 'ot': 2.1, 'il': 2.1, 'tr': 2.1, 'ly': 2.1, 'nc': 2.0,
    'et': 2.1, 'ut': 2.1, 'ss': 2.1, 'so': 2.0, 'rs': 2.1, 'un': 2.1, 'lo': 2.1,
    'wa': 2.0, 'ge': 2.0, 'ie': 2.0, 'wh': 2.0, 'ee': 2.1, 'wi': 2.0, 'em': 2.0,
    'ad': 2.0, 'ol': 2.0, 'rt': 2.0, 'po': 2.0, 'we': 2.0, 'na': 2.0, 'ul': 2.0,
    'ni': 2.0, 'ts': 2.0, 'mo': 2.0, 'ow': 2.0, 'pa': 2.0, 'im': 2.0, 'mi': 2.0,
    'ai': 2.0, 'sh': 2.0, 'ir': 2.0, 'su': 2.0, 'id': 2.0, 'os': 2.0, 'iv': 1.9,
    'ia': 2.0, 'am': 2.0, 'fi': 1.9, 'ci': 1.9, 'vi': 1.9, 'pl': 1.9, 'ig': 1.9,
    'tu': 1.9, 'ev': 1.9, 'ld': 1.9, 'ry': 1.9, 'mp': 1.9, 'fe': 1.9, 'bl': 1.9,
    'ab': 1.9, 'gh': 1.9, 'ty': 1.9, 'op': 1.9, 'wo': 1.9, 'sa': 1.9, 'ay': 1.9,
    'ex': 1.9, 'ke': 1.9, 'fr': 1.9, 'oo': 2.0, 'av': 1.9, 'ag': 1.9, 'if': 1.9,
    'ap': 1.9, 'gr': 1.9, 'od': 1.9, 'bo': 1.9, 'cr': 1.9, 'ck': 1.9, 'br': 1.9,
    'ff': 1.9, 'tt': 2.0, 'dd': 1.8, 'mm': 1.8, 'cc': 1.8, 'pp': 1.8, 'rr': 1.9,
    'sp': 1.9, 'sc': 1.9, 'fa': 1.9, 'ga': 1.8, 'rc': 1.9, 'lu': 1.8, 'ue': 1.9,
    'au': 1.8, 'ew': 1.8, 'ey': 1.9, 'my': 1.8, 'by': 1.8, 'br': 1.9, 'wr': 1.8,
}


def load_key():
    key = {}
    with open(os.path.join(HERE, 'key.tsv'), encoding='utf-8') as f:
        next(f)
        for line in f:
            line = line.rstrip('\n')
            if not line or line.startswith('#'):
                continue
            parts = line.split('\t')
            if parts[1]:
                key[int(parts[0])] = parts[1]
    return key


def score_key(key):
    total = 0.0
    for r in RUNS:
        s = ''.join(key.get(n, '') for n in r)
        for i in range(len(s) - 1):
            total += EN_BG.get(s[i:i + 2], -1.5)
    return total


def main():
    key = load_key()
    codes = sorted(key.keys())
    vals = [key[c] for c in codes]
    obs = score_key(key)

    rng = random.Random(16530715)
    n_trials = 10000
    nulls = []
    exceed = 0
    for _ in range(n_trials):
        perm = vals[:]
        rng.shuffle(perm)
        k = dict(zip(codes, perm))
        sc = score_key(k)
        nulls.append(sc)
        if sc >= obs:
            exceed += 1

    mean = sum(nulls) / n_trials
    std = math.sqrt(sum((x - mean) ** 2 for x in nulls) / n_trials)
    z = (obs - mean) / std if std > 0 else 0.0
    print(f'gerbier1653 control (N={n_trials} value-permutation trials):')
    print(f'  observed English bigram score : {obs:.3f}')
    print(f'  null mean +/- sd              : {mean:.3f} +/- {std:.3f}')
    print(f'  z-score                       : {z:.2f}')
    print(f'  exceedances                   : {exceed}/{n_trials} (p < {(exceed + 1) / (n_trials + 1):.5f})')
    assert z >= 5.0 and exceed == 0, f'Control failed: z={z:.2f}, exceed={exceed}'


if __name__ == '__main__':
    main()
