#!/usr/bin/env python3
"""Kappa de Cohen par dimension entre deux TSV de codage (grille v1, dimensions B1-B7).
usage : python3 -I kappa.py codeur_A.tsv codeur_B.tsv [mon_codage.tsv] > KAPPA.txt
"""
import csv, sys
from collections import Counter
DIMS = ['B1', 'B2', 'B3', 'B4', 'B5', 'B6', 'B7']
SEUIL = 0.80

def load(p):
    with open(p, encoding='utf-8') as f:
        r = csv.DictReader(f, delimiter='\t')
        return {row['unite'].strip(): {d: (row.get(d) or '').strip() for d in DIMS} for row in r}

def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    if pe == 1:
        return None, po
    return (po - pe) / (1 - pe), po

A, Bc = load(sys.argv[1]), load(sys.argv[2])
M = load(sys.argv[3]) if len(sys.argv) > 3 else None
units = sorted(set(A) & set(Bc))
print(f'unités communes A/B : {len(units)} (A {len(A)}, B {len(Bc)})')
print('dim\tkappa_AB\taccord_AB\tverdict\taccord_moi_A\taccord_moi_B')
for d in DIMS:
    a = [A[u][d] for u in units]; b = [Bc[u][d] for u in units]
    k, po = kappa(a, b)
    v = 'non testable (kappa indéfini)' if k is None else ('FIABLE' if k >= SEUIL else 'NON FIABLE')
    extra = ''
    if M:
        mu = [u for u in units if u in M]
        extra = '\t%.3f\t%.3f' % (sum(M[u][d] == A[u][d] for u in mu) / len(mu), sum(M[u][d] == Bc[u][d] for u in mu) / len(mu))
    print(f"{d}\t{'NA' if k is None else '%.3f' % k}\t{po:.3f}\t{v}{extra}")
print('\ndésaccords A/B :')
for d in DIMS:
    for u in units:
        if A[u][d] != Bc[u][d]:
            print(f'{d}\t{u}\tA={A[u][d]}\tB={Bc[u][d]}')
