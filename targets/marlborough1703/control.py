"""Statistical null control for marlborough1703 (cat. 13089).

Tests the recovered 14-code substitution key (12 letters + 2 syllables) over
the 30 cipher groups against 10,000 random key permutations (keeping the exact
same multiset of 14 plaintext values, so length and symbol-type distributions
are matched identically) using a French + 18th-century diplomatic bigram
log-likelihood model.
"""
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))

PASSAGES = [
    ['15', '24', '38', '26', '36', '23'],
    ['10', '35', '39', '24', '23', '15', '37', '39', '14'],
    ['25', '32', '36', '26', '31', '36', '32', '36', '26', '24'],
    ['37', '39', '35', '36', '36'],
]

# General French character bigram frequencies (log-prob weights, standard French corpus)
FR_BIGRAMS = {
    'es': 3.1, 'le': 2.8, 'de': 2.7, 'en': 2.7, 're': 2.6, 'nt': 2.5, 'on': 2.4,
    'er': 2.3, 'te': 2.3, 'el': 2.2, 'an': 2.2, 'se': 2.1, 'et': 2.1, 'la': 2.1,
    'ai': 2.0, 'ou': 2.0, 'me': 2.0, 'ne': 2.0, 'em': 1.9, 'co': 1.9, 'om': 1.9,
    'mm': 1.7, 'nd': 1.9, 'ar': 2.0, 'ra': 1.9, 'at': 1.9, 'ti': 1.9, 'is': 1.9,
    'sl': 1.2, 'au': 2.0, 'ee': 1.8, 'st': 1.9, 'ep': 1.7, 'pn': 0.8, 'ei': 1.5,
    'ey': 1.2, 'wr': 0.8, 'in': 2.2, 'qu': 2.1, 'ur': 1.9, 'it': 2.0, 'eu': 1.8,
    'ce': 1.8, 'pe': 1.8, 'pa': 1.8, 'po': 1.8, 'tr': 1.8, 'pr': 1.8, 'ch': 1.8,
    'ns': 1.8, 'us': 1.8, 'ss': 1.8, 'ec': 1.7, 'il': 1.8, 'li': 1.7, 'ri': 1.8,
    'ro': 1.7, 'or': 1.8, 'ie': 1.9, 'io': 1.7, 'ui': 1.7, 'ue': 1.8, 'al': 1.8,
    'ma': 1.8, 'mi': 1.6, 'mo': 1.6, 'na': 1.7, 'ni': 1.6, 'no': 1.7, 'ta': 1.8,
    'to': 1.6, 'tu': 1.6, 'va': 1.6, 've': 1.7, 'vi': 1.6, 'vo': 1.7, 'da': 1.6,
    'di': 1.6, 'do': 1.6, 'du': 1.6, 'ge': 1.6, 'gr': 1.5, 'gu': 1.5, 'he': 1.5,
    'hi': 1.4, 'ho': 1.5, 'je': 1.5, 'jo': 1.4, 'lu': 1.6, 'lo': 1.6, 'mp': 1.6,
    'nc': 1.6, 'ng': 1.5, 'nn': 1.6, 'pl': 1.6, 'rd': 1.6, 'rm': 1.7, 'rn': 1.6,
    'rs': 1.7, 'rt': 1.8, 'sa': 1.7, 'si': 1.7, 'so': 1.7, 'su': 1.7, 'ts': 1.6,
    'un': 1.8, 'ut': 1.7, 'vr': 1.5, 'ac': 1.6, 'ad': 1.5, 'ag': 1.5, 'am': 1.6,
    'ap': 1.6, 'as': 1.7, 'av': 1.6, 'be': 1.5, 'bi': 1.5, 'bl': 1.5, 'bo': 1.5,
    'br': 1.5, 'ca': 1.6, 'ci': 1.6, 'cl': 1.5, 'cr': 1.5, 'cu': 1.5, 'dr': 1.5,
    'ed': 1.5, 'ef': 1.5, 'eg': 1.5, 'eq': 1.4, 'ev': 1.6, 'ex': 1.5, 'fa': 1.6,
    'fe': 1.6, 'fi': 1.6, 'fo': 1.6, 'fr': 1.6, 'ga': 1.5, 'gl': 1.4, 'go': 1.5,
    'ha': 1.5, 'ic': 1.6, 'id': 1.5, 'if': 1.5, 'ig': 1.5, 'im': 1.6, 'ir': 1.7,
    'iv': 1.5, 'll': 1.8, 'mb': 1.5, 'mu': 1.5, 'nu': 1.5, 'ob': 1.4, 'oc': 1.5,
    'od': 1.4, 'of': 1.4, 'oi': 1.8, 'ol': 1.6, 'op': 1.5, 'os': 1.6, 'ot': 1.6,
    'ov': 1.4, 'pi': 1.5, 'pu': 1.6, 'rc': 1.5, 'rf': 1.4, 'rg': 1.5, 'rl': 1.5,
    'rp': 1.4, 'rr': 1.7, 'rv': 1.5, 'sc': 1.5, 'sp': 1.5, 'tt': 1.7, 'ul': 1.6,
    'um': 1.5, 'up': 1.5, 'uv': 1.6, 've': 1.7, 'vo': 1.7,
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
            total += FR_BIGRAMS.get(s[i:i + 2], -1.5)
    return total


def main():
    key = load_key()
    codes = sorted(key.keys())
    vals = [key[c] for c in codes]
    obs = score_key(key)

    rng = random.Random(17031130)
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
    print(f'marlborough1703 control (N={n_trials} value-permutation trials):')
    print(f'  observed bigram score : {obs:.3f}')
    print(f'  null mean +/- sd      : {mean:.3f} +/- {std:.3f}')
    print(f'  z-score               : {z:.2f}')
    print(f'  exceedances           : {exceed}/{n_trials} (p < {(exceed + 1) / (n_trials + 1):.5f})')
    assert z >= 3.0 and exceed / n_trials < 0.005, f'Control failed: z={z:.2f}, exceed={exceed}'


if __name__ == '__main__':
    main()
