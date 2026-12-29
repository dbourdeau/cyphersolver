"""Statistical null control for ohiggins1823 (cat. 13093).

Tests the exact even-numbered 26-letter Spanish alphabet key (16=a .. 66=y, step +2)
over all 43 cipher numbers against 10,000 random permutations of the 15 observed
cipher-code-to-letter mappings using Spanish character bigram log-likelihood.
"""
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))

PASSAGES = [
    ['38', '48', '36'],
    ['54', '24', '16', '38', '24', '56'],
    ['50', '48', '54', '42', '32', '58', '16', '22', '66', '38', '16', '48',
     '58', '54', '16', '38', '16', '58', '48', '42', '16', '54', '24',
     '50', '16', '54', '16', '42', '32', '62', '32', '16', '28', '24'],
]

ES_BG = {
    'es': 3.0, 'en': 2.8, 'de': 2.8, 'el': 2.6, 'la': 2.7, 'os': 2.6, 'ar': 2.6,
    'ra': 2.6, 'as': 2.5, 'er': 2.5, 're': 2.5, 'al': 2.4, 'ta': 2.4, 'or': 2.4,
    'on': 2.4, 'an': 2.4, 'ad': 2.3, 'lo': 2.3, 'pa': 2.3, 'po': 2.3, 'ma': 2.3,
    'mi': 2.2, 'to': 2.3, 'tr': 2.2, 'ot': 2.1, 'le': 2.3, 'ea': 2.1, 'ia': 2.2,
    'vi': 2.1, 'ag': 2.0, 'ge': 2.0, 'it': 2.1, 'om': 2.1, 'rm': 2.0, 'ao': 1.8,
    'yl': 1.4, 'dy': 1.3, 'ep': 1.7, 'am': 2.1, 'ap': 1.9, 'at': 2.1, 'ca': 2.2,
    'ce': 2.0, 'ci': 2.1, 'co': 2.3, 'da': 2.2, 'di': 2.1, 'do': 2.3, 'ed': 2.0,
    'em': 2.0, 'ent': 2.0, 'et': 2.0, 'ha': 2.0, 'he': 1.9, 'ic': 2.0, 'id': 2.1,
    'ie': 2.2, 'il': 2.0, 'im': 2.0, 'in': 2.3, 'io': 2.2, 'ir': 2.1, 'is': 2.1,
    'li': 2.1, 'me': 2.2, 'mo': 2.1, 'na': 2.2, 'nd': 2.1, 'ne': 2.2, 'ni': 2.0,
    'no': 2.2, 'ns': 2.0, 'nt': 2.3, 'ol': 2.1, 'op': 1.9, 'pe': 2.1, 'pr': 2.1,
    'qu': 2.3, 'ri': 2.1, 'ro': 2.2, 'sa': 2.1, 'se': 2.3, 'si': 2.1, 'so': 2.1,
    'st': 2.2, 'su': 2.0, 'te': 2.3, 'ti': 2.2, 'ue': 2.3, 'un': 2.1, 'ur': 2.0,
    'va': 2.0, 've': 2.0, 'yo': 1.9,
}


def load_key():
    key = {}
    with open(os.path.join(HERE, 'key.tsv'), encoding='utf-8') as f:
        next(f)
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            parts = line.split('\t')
            key[parts[0]] = parts[1]
    return key


def score_key(key):
    total = 0.0
    for p in PASSAGES:
        s = ''.join(key[c] for c in p)
        for i in range(len(s) - 1):
            total += ES_BG.get(s[i:i + 2], -1.5)
    return total


def main():
    full_key = load_key()
    used = sorted({c for p in PASSAGES for c in p})
    vals = [full_key[c] for c in used]
    obs = score_key(full_key)

    rng = random.Random(18230410)
    n_trials = 10000
    nulls = []
    exceed = 0
    for _ in range(n_trials):
        perm = vals[:]
        rng.shuffle(perm)
        k = dict(zip(used, perm))
        sc = score_key(k)
        nulls.append(sc)
        if sc >= obs:
            exceed += 1

    mean = sum(nulls) / n_trials
    std = math.sqrt(sum((x - mean) ** 2 for x in nulls) / n_trials)
    z = (obs - mean) / std if std > 0 else 0.0
    print(f'ohiggins1823 control (N={n_trials} value-permutation trials):')
    print(f'  observed Spanish bigram score : {obs:.3f}')
    print(f'  null mean +/- sd              : {mean:.3f} +/- {std:.3f}')
    print(f'  z-score                       : {z:.2f}')
    print(f'  exceedances                   : {exceed}/{n_trials} (p < {(exceed + 1) / (n_trials + 1):.5f})')
    assert z >= 4.0 and exceed == 0, f'Control failed: z={z:.2f}, exceed={exceed}'


if __name__ == '__main__':
    main()
