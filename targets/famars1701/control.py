# -*- coding: utf-8 -*-
"""Non-circular statistical control for famars1701 (Catalogue #12916).

Pure Python stdlib, zero network, zero target-specific word lists, zero repo scans.
Tests the 283 valid plain-letter cipher tokens (excluding all barred/tilde word codes
and excluding the unvalued typo 201) decoded via ALPH[(BASE[x] + k) % 24] against
standard textbook Dutch unigram and bigram log-frequencies, compared to 2,000 random
permutations of:
  (1) the 24-letter alphabet mapping (BASE[x] values permuted across 0..23), and
  (2) the 24 shift indicator assignments (k values permuted across 1..24).
Fixed seed: 12916.
"""
import json
import math
import pathlib
import random

HERE = pathlib.Path(__file__).resolve().parent
SEED = 12916
N_TRIALS = 2000
ALPH = 'abcdefghiklmnopqrstuwxyz'  # 24-letter Dutch alphabet (i=j, u=v)

# Standard textbook Dutch letter frequencies (folded i=j, u=v; independent of target).
NL_UNI = {
    'e': 0.1891, 'n': 0.1003, 'a': 0.0749, 't': 0.0679, 'i': 0.0796,  # i+j
    'r': 0.0641, 'o': 0.0606, 'd': 0.0593, 's': 0.0373, 'l': 0.0357,
    'g': 0.0340, 'u': 0.0484, 'h': 0.0238, 'k': 0.0225, 'm': 0.0221,  # u+v
    'b': 0.0158, 'p': 0.0157, 'w': 0.0152, 'z': 0.0139, 'c': 0.0124,
    'f': 0.0081, 'y': 0.0004, 'x': 0.0004, 'q': 0.0001,
}
# Standard high-frequency Dutch bigrams (independent reference weights, i=j, u=v folded).
NL_BI_TOP = {
    'en': 5.10, 'de': 3.60, 'er': 2.65, 'an': 2.15, 'et': 2.00, 'in': 1.90,
    'te': 1.85, 'nd': 1.75, 'ge': 1.65, 'el': 1.60, 'ee': 1.55, 'ie': 1.50,
    'he': 1.45, 'st': 1.40, 'or': 1.35, 'aa': 1.30, 're': 1.25, 'es': 1.20,
    'ed': 1.15, 'ng': 1.15, 'on': 1.10, 'at': 1.05, 'ch': 1.05, 'le': 1.00,
    'be': 0.95, 'is': 0.95, 'nt': 0.95, 'un': 0.90, 'ui': 0.90, 'ue': 0.88,
    'ti': 0.85, 'se': 0.82, 'ar': 0.80, 'al': 0.80, 'me': 0.78, 'oe': 0.78,
    'op': 0.76, 'ne': 0.75, 'da': 0.74, 'it': 0.72, 'ht': 0.72, 'di': 0.70,
    'ra': 0.68, 'oo': 0.68, 'li': 0.65, 'ri': 0.65, 'wa': 0.62, 'na': 0.62,
    'sc': 0.60, 'ke': 0.58, 'ol': 0.56, 'ta': 0.55, 'tr': 0.54, 'em': 0.52,
    'ou': 0.50, 'pe': 0.48, 'si': 0.46, 'lo': 0.45, 'ro': 0.44, 'ag': 0.42,
    'we': 0.42, 'gh': 0.40, 'id': 0.38, 'sp': 0.38, 'ua': 0.36, 'po': 0.36,
    'us': 0.35, 'ko': 0.34, 'nn': 0.34, 'eu': 0.32, 'ss': 0.32, 'to': 0.30,
    'la': 0.30, 'ma': 0.30, 'do': 0.30, 'ho': 0.28, 'ur': 0.28, 'qu': 0.26,
    'eq': 0.24, 'ig': 0.24, 'ea': 0.24, 'ae': 0.24, 'om': 0.22, 'ul': 0.22,
}
BI_FLOOR = 0.03
BI_NORM = sum(NL_BI_TOP.get(a + b, BI_FLOOR) for a in ALPH for b in ALPH)
UNI_LOG = {c: math.log(NL_UNI[c] / sum(NL_UNI.values())) for c in ALPH}
BI_LOG = {a + b: math.log(NL_BI_TOP.get(a + b, BI_FLOOR) / BI_NORM) for a in ALPH for b in ALPH}

def load_key():
    base = {}
    shifts = {}
    with open(HERE / 'key.tsv', encoding='utf-8') as f:
        next(f)
        for line in f:
            parts = line.rstrip('\n').split('\t')
            if len(parts) < 3:
                continue
            code, val, cat = parts[0], parts[1], parts[2]
            if cat == 'letter_base':
                base[int(code)] = int(val.split('=')[1])
            elif cat == 'shift_indicator':
                shifts[int(code)] = int(val.split('=')[1].rstrip('>'))
    return base, shifts

def load_plain_runs():
    toks = []
    for line in (HERE / 'transcription' / 'famars1701.txt').read_text(encoding='utf-8').splitlines():
        if not line or line.startswith('#'):
            continue
        toks.extend(line.split())
    runs = []  # list of (shift_code, [plain_int, ...])
    cur_sw = None
    cur = []
    for t in toks:
        if t.endswith(('b', 't')):
            if cur:
                runs.append((cur_sw, cur)); cur = []
        else:
            x = int(t)
            if x <= 120 and x % 5 == 0:
                if cur:
                    runs.append((cur_sw, cur)); cur = []
                cur_sw = x
            elif x <= 120:
                cur.append(x)
            else:
                if cur:
                    runs.append((cur_sw, cur)); cur = []
    if cur:
        runs.append((cur_sw, cur))
    return runs

def score_runs(runs, base, shifts):
    tot = 0.0
    n_uni = 0
    n_bi = 0
    for sw, xs in runs:
        k = shifts[sw]
        letters = [ALPH[(base[x] + k) % 24] for x in xs]
        for ch in letters:
            tot += UNI_LOG[ch]
            n_uni += 1
        for a, b in zip(letters, letters[1:]):
            tot += BI_LOG[a + b]
            n_bi += 1
    return (tot / (n_uni + n_bi)), n_uni, n_bi

def run_null(runs, base, shifts, permute_kind, rng):
    real, n_uni, n_bi = score_runs(runs, base, shifts)
    nulls = []
    if permute_kind == 'alphabet':
        for _ in range(N_TRIALS):
            perm = list(range(24))
            rng.shuffle(perm)
            b2 = {x: perm[v] for x, v in base.items()}
            s, _, _ = score_runs(runs, b2, shifts)
            nulls.append(s)
    else:
        keys = sorted(shifts)
        vals = [shifts[k] for k in keys]
        for _ in range(N_TRIALS):
            v2 = vals[:]
            rng.shuffle(v2)
            s2 = dict(zip(keys, v2))
            s, _, _ = score_runs(runs, base, s2)
            nulls.append(s)
    mu = sum(nulls) / len(nulls)
    sd = (sum((v - mu) ** 2 for v in nulls) / len(nulls)) ** 0.5
    z = (real - mu) / sd if sd > 0 else 0.0
    best = max(nulls)
    p = (sum(1 for v in nulls if v >= real) + 1) / (N_TRIALS + 1)
    return {
        'null': permute_kind,
        'trials': N_TRIALS,
        'plain_letters': n_uni,
        'bigrams': n_bi,
        'real_score': round(real, 4),
        'null_mean': round(mu, 4),
        'null_std': round(sd, 4),
        'null_best': round(best, 4),
        'z_score': round(z, 2),
        'p_value': round(p, 6),
        'pass': real > best and z >= 5.0,
    }

def main():
    base, shifts = load_key()
    runs = load_plain_runs()
    rng = random.Random(SEED)
    t_alpha = run_null(runs, base, shifts, 'alphabet', rng)
    t_shift = run_null(runs, base, shifts, 'shift_indicators', rng)
    res = {
        'target': 'famars1701',
        'seed': SEED,
        'tests': [t_alpha, t_shift],
        'verdict': 'PASS' if (t_alpha['pass'] and t_shift['pass']) else 'FAIL',
    }
    print(json.dumps(res, indent=2))
    assert res['verdict'] == 'PASS', f'Control failed: {res}'

if __name__ == '__main__':
    main()
