"""Statistical null control for armanni1642 (cat. 13087).

Tests the recovered 16-sign alphabetical key over all 74 alphabetical cipher tokens
in R01-R10 (excluding word separator 28 and open nomenclator codes) against 10,000
random value-permutation trials scored by Italian character bigram log-likelihood.
"""
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))

RUNS = [["57", "26", "49", "15", "29", "11", "27", "99", "19", "28", "99", "13", "89", "19", "21", "15", "21", "11", "28", "82", "27", "63"], ["99", "15", "13", "89", "15", "20", "11", "89", "19", "59"], ["29", "21", "59", "17", "59"], ["39", "19", "27", "39", "11"], ["19", "59", "28"], ["14", "19", "28", "29", "X", "49", "59"], ["39", "19", "X", "29"], ["19", "29", "28", "69", "11", "14", "89", "57", "49", "15"], ["19", "29", "28", "39", "19", "59"], ["20", "15", "28", "29", "15", "28", "39", "19", "15", "28", "57", "26"]]

IT_BG = {
    'er': 3.1, 're': 3.0, 'la': 2.9, 'in': 2.9, 'di': 2.8, 'on': 2.8, 'en': 2.8,
    'el': 2.8, 'le': 2.8, 'ri': 2.8, 'io': 2.7, 'an': 2.7, 'ar': 2.7, 'ta': 2.7,
    'to': 2.7, 'te': 2.7, 'de': 2.6, 'ne': 2.6, 'no': 2.6, 'co': 2.6, 'ch': 2.6,
    'he': 2.5, 'al': 2.6, 'il': 2.6, 'mi': 2.5, 'ma': 2.5, 'me': 2.5, 'si': 2.5,
    'se': 2.6, 'sc': 2.4, 'cr': 2.4, 'ec': 2.4, 'et': 2.5, 'pa': 2.5, 'ad': 2.4,
    'dr': 2.3, 'ro': 2.5, 'lu': 2.3, 'uo': 2.4, 'og': 2.3, 'go': 2.3, 'iv': 2.4,
    'iu': 2.3, 've': 2.5, 'ue': 2.4, 'ev': 2.4, 'eu': 2.2, 'va': 2.5, 'ua': 2.4,
    'ie': 2.5, 'ia': 2.5, 'li': 2.5, 'lo': 2.5, 'or': 2.6, 'ra': 2.6, 'st': 2.6,
    'ti': 2.6, 'tr': 2.5, 'un': 2.5, 'at': 2.6, 'av': 2.4, 'ca': 2.5, 'ci': 2.4,
    'da': 2.5, 'do': 2.5, 'es': 2.6, 'fa': 2.3, 'fi': 2.3, 'fo': 2.3, 'ga': 2.3,
    'ge': 2.3, 'gi': 2.4, 'gr': 2.3, 'ic': 2.4, 'id': 2.3, 'im': 2.4, 'ir': 2.4,
    'is': 2.5, 'it': 2.5, 'll': 2.6, 'mo': 2.4, 'na': 2.5, 'ni': 2.5, 'nt': 2.6,
    'ol': 2.4, 'om': 2.4, 'op': 2.3, 'os': 2.5, 'ot': 2.4, 'pe': 2.5, 'pi': 2.4,
    'po': 2.5, 'pr': 2.5, 'qu': 2.4, 'rt': 2.4, 'sa': 2.4, 'so': 2.5, 'ss': 2.5,
    'su': 2.4, 'tt': 2.5, 'ul': 2.3, 'ur': 2.4, 'us': 2.4, 'ut': 2.4, 'vi': 2.4,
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
            if parts[2] == 'letter' and parts[1]:
                key[parts[0]] = parts[1]
    return key


def score_key(key):
    total = 0.0
    for r in RUNS:
        # split by separator 28 or open codes
        buf = []
        for t in r:
            if t in key:
                buf.append(key[t])
            else:
                s = ''.join(buf)
                for i in range(len(s) - 1):
                    total += IT_BG.get(s[i:i + 2], -1.5)
                buf = []
        s = ''.join(buf)
        for i in range(len(s) - 1):
            total += IT_BG.get(s[i:i + 2], -1.5)
    return total


def main():
    key = load_key()
    codes = sorted(key.keys())
    vals = [key[c] for c in codes]
    obs = score_key(key)

    rng = random.Random(16421005)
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
    print(f'armanni1642 control (N={n_trials} value-permutation trials):')
    print(f'  observed Italian bigram score : {obs:.3f}')
    print(f'  null mean +/- sd              : {mean:.3f} +/- {std:.3f}')
    print(f'  z-score                       : {z:.2f}')
    print(f'  exceedances                   : {exceed}/{n_trials} (p < {(exceed + 1) / (n_trials + 1):.5f})')
    assert z >= 4.0 and exceed == 0, f'Control failed: z={z:.2f}, exceed={exceed}'


if __name__ == '__main__':
    main()
