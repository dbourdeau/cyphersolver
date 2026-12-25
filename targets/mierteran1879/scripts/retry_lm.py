"""Retry of the unread and probable runs (24 Dec 2026): every one-digit variant of each group in a run, decoded with
key_K2.tsv, scored in its context (8 letters either side) with lang's es-modern 5-gram model; the best five variants
are printed beside the form's own decode. A ranking for the open avenues, not a reading: no variant is counted.
usage: python retry_lm.py   (from targets/mierteran1879/scripts)"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT))
from lang import lm
from dec import load_key
K = load_key('../key_K2.tsv'); M = lm.load('es-modern')
def d(gs): return ''.join(K.get(g, '?') for g in gs)
# (label, left context, groups of the run, right context): context in letters as decoded or written in clear
RUNS = [
 ('T1 de aquel', 'sinpresencia', ['79', '7', '77', '36', '53', '71'], 'lesindispensable'),
 ('T1 esto pueden', 'malesqueconest', ['34', '38'], 'uedenremediarse'),
 ('T3 12 77', 'pararefundirse', ['12', '77'], 'serepartieron'),
 ('T3 uastrn', 'capitanjuan', ['13', '82', '42', '18', '94', '91'], 'batallon'),
 ('T3 19', 'subteniente', ['19'], 'lorenzopedraza'),
 ('T3 anlolos', 'haberesquelescorrespondenigual', ['62', '91', '98', '37', '38', '97', '42'], 'conlosqueestan'),
 ('T4 batall-25-es', 'tengapresentealosbatall', ['25'], 'esdiezysiete'),
]
def variants(g):
    out = []
    for i in range(2):
        for c in '0123456789':
            v = g[:i] + c + g[i + 1:] if len(g) == 2 else None
            if v and v != g and v in K: out.append(v)
    return out
for label, L, run, R in RUNS:
    base = M.per_char(L + d(run) + R)
    cands = []
    for j, g in enumerate(run):
        for v in variants(g):
            r2 = run[:j] + [v] + run[j + 1:]
            cands.append((M.per_char(L + d(r2) + R), f'{g}->{v}', d(r2)))
    cands.sort(reverse=True)
    print(f'{label}: form {d(run)!r} {base:.3f}; best one-digit variants: ' +
          '; '.join(f'{c[1]} {c[2]!r} {c[0]:.3f}' for c in cands[:5]))
