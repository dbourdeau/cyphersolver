#!/usr/bin/env python3
"""python3 -I -B measure.py            (criterion: CRITERION.md)"""
import csv
import random
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent


def fold(s):
    s = unicodedata.normalize('NFD', s.lower().replace('ñ', 'n~').replace('n~', 'N'))
    return re.sub('[^a-zN]', '', s)


def tsv(path, comment=False):
    lines = [l for l in path.read_text(encoding='utf-8').splitlines() if not (comment and l.startswith('#'))]
    return list(csv.DictReader(lines, delimiter='\t'))


def score(units, key, clear):
    """units: (code, takes_verb_index). Longest in-order, non-overlapping placement."""
    best = [0] * (len(clear) + 1)
    for code, verb in units:
        v = fold(key[code])
        if verb and v[-2:] in ('ar', 'er', 'ir'):
            v = v[:-2]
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
    rng = random.Random(1890)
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


def run(name, doc, key, kind, threshold, verdict=True):
    rows = [r for r in GROUPS if r['doc'] == doc]
    units = []
    total = 0
    for i, r in enumerate(rows):
        if r['kind'] != 'code':
            continue
        total += 1
        if r['token'] in key:
            units.append((r['token'], i + 1 < len(rows) and rows[i + 1]['kind'] == 'cs'))
    clear = fold((HERE / f'clear_{doc.split(".")[2]}.txt').read_text(encoding='utf-8'))
    n = len(units)
    s = score(units, key, clear)
    ctl = max(score(units, k, clear) for k in controls(key, kind))
    held = n >= 20 and s / n >= threshold and s > ctl
    mark = ('holds' if held else 'does not hold') if verdict else 'reported only'
    print(f'{name} {doc}: groups {total}, known {n}, placed {s} ({s / n if n else 0:.3f}), best of 200 controls {ctl}: {mark}')


GROUPS = tsv(HERE / 'groups.tsv')

if __name__ == '__main__':
    rows = tsv(HERE.parent / 'KEY_FROZEN.tsv')
    key = {r['code']: r['plain'] for r in rows if r['kind'] not in ('conj', 'plural')}
    kind = {r['code']: r['kind'] for r in rows}
    for doc, v in (('DLI.13.2488.1', True), ('DLI.13.2494.1', True), ('DLI.13.2480.1', False)):
        run('A', doc, key, kind, 0.90, v)
    rows = tsv(HERE / 'ceron_key.tsv', comment=False) if (HERE / 'ceron_key.tsv').exists() else []
    if rows:
        key = {r['group']: r['letter'] for r in rows}
        run('B', 'DLI.13.2491.1', key, dict.fromkeys(key, 'x'), 0.95)
