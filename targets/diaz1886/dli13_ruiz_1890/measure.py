#!/usr/bin/env python3
"""python3 -I -B measure.py            (criterion: CRITERION.md)"""
import csv
import random
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent


def fold(s):
    s = s.lower().replace('ñ', '#').replace('n~', '#')
    s = unicodedata.normalize('NFD', s)
    return re.sub('[^a-z#]', '', s)


def telegrams():
    out = {}
    for line in (HERE / 'tokens.txt').read_text(encoding='utf-8').splitlines():
        if line and not line.startswith('#'):
            doc, groups = line.split('\t')
            out[doc] = groups.split()
    return out


def table():
    path = HERE.parent / 'KEY_FROZEN.tsv'
    return list(csv.DictReader(path.read_text(encoding='utf-8').splitlines(), delimiter='\t'))


def units_of(tokens, key):
    """Numeric groups, and the (code, takes_verb_index) units among them that the key holds."""
    total, units = 0, []
    for i, t in enumerate(tokens):
        if not t.isdigit():
            continue
        total += 1
        if t in key:
            units.append((t, i + 1 < len(tokens) and tokens[i + 1].endswith('cs')))
    return total, units


def stem(value, verb):
    v = fold(value)
    return v[:-2] if verb and v[-2:] in ('ar', 'er', 'ir') else v


def score(units, key, clear):
    """Longest in-order, non-overlapping placement."""
    best = [0] * (len(clear) + 1)
    for code, verb in units:
        v = stem(key[code], verb)
        new = best[:]
        i = clear.find(v)
        while v and i >= 0:
            end = i + len(v)
            new[end] = max(new[end], best[i] + 1)
            i = clear.find(v, i + 1)
        for j in range(1, len(new)):
            new[j] = max(new[j], new[j - 1])
        best = new
    return best[-1]


def controls(key, kind):
    rng = random.Random(2712)
    groups = {}
    for c in sorted(key):
        groups.setdefault(kind[c], []).append(c)
    for _ in range(200):
        k = {}
        for codes in groups.values():
            vals = [key[c] for c in codes]
            rng.shuffle(vals)
            k.update(zip(codes, vals))
        yield k


def main():
    rows = table()
    key = {r['code']: r['plain'] for r in rows if r['kind'] not in ('conj', 'plural')}
    kind = {r['code']: r['kind'] for r in rows}
    keys = list(controls(key, kind))
    pooled, pooled_ctl, known, total = 0, [0] * len(keys), 0, 0
    for doc, tokens in telegrams().items():
        clear = fold((HERE / f'clear_{doc}.txt').read_text(encoding='utf-8'))
        n_all, units = units_of(tokens, key)
        n, s = len(units), score(units, key, clear)
        ctl = [score(units, k, clear) for k in keys]
        pooled, known, total = pooled + s, known + n, total + n_all
        pooled_ctl = [a + b for a, b in zip(pooled_ctl, ctl)]
        if n < 20:
            mark = 'reported only'
        else:
            mark = 'holds' if s / n >= 0.90 and s > max(ctl) else 'does not hold'
        print(f'DLI.13.{doc}.1: groups {n_all}, known {n}, placed {s} ({s / n:.3f}), best of 200 controls {max(ctl)}: {mark}')
    mark = 'holds' if pooled / known >= 0.90 and pooled > max(pooled_ctl) else 'does not hold'
    print(f'all seven: groups {total}, known {known}, placed {pooled} ({pooled / known:.3f}), '
          f'best of 200 controls {max(pooled_ctl)}: {mark}')


if __name__ == '__main__':
    main()
