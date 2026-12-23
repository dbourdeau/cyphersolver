#!/usr/bin/env python3
"""Compare the two copies with ct/1798.txt, sign by sign:  python targets/mann1798/second_reading/compare.py"""
import csv, pathlib, re
H = pathlib.Path(__file__).resolve().parent
ct = [m[1].split() for l in open(H.parent / 'ct' / '1798.txt', encoding='utf-8') if l[0] != '#' for m in re.finditer(r'\{([^}]*)\}', l)]
NAMES = {'S1': 'cross', 'S2': '4', 'S3': 'z', 'S3b': 'z', 'S4': 'oval', 'S5': 'stroke', 'CROSS': 'cross', 'STROKE without bar': 'cross', '4': '4', 'Z': 'z', 'O-DOT': 'oval', 'I': 'stroke'}
for f in ('copy_1.tsv', 'copy_2.tsv'):
    rows = list(csv.DictReader((l for l in open(H / f, encoding='utf-8') if l[0] != '#'), delimiter='\t'))
    same = 0
    for a, r in zip(ct, rows):
        b = r['signs'].split() if 'signs' in r else [r[f'sign{i}'].split('(')[0] for i in range(1, 6)]
        same += sum(x == NAMES[y] for x, y in zip(a, b))
    print(f'{f}: {len(rows)} of {len(ct)} places, {same} of {sum(map(len, ct))} signs the same')
