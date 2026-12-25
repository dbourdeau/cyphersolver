#!/usr/bin/env python3
"""Rank test of the values set by grid (G) or context (C) in ../key.tsv, on every place where the sign occurs.
For one sign at a time all other values stay as they are. Its value is replaced by every other value of the same class
(letters and syllables, or whole words); score = letter 4-gram log-probability (lang it-cinquecento, order 4, no spaces)
of 12 letters each side, summed over all places. Rank 1 = the key's own value scores best. The same budget is given to
George Lasry's values (L, L?), as the matched reference; a value that says nothing would reach rank 1 with chance 1/N.
CHANGED AFTER SEEING THE FIRST RUN (python test_values.py any > value_test_run1.tsv): there every value competed with values
of any length. A sum of log-probabilities favours shorter strings, so even George Lasry's sure syllables lost to
bare vowels (33 of 46 at rank 1), and the whole-word codes only ranked words by length. The run without argument lets a value
compete only with values of the same number of letters, and leaves the whole-word codes out: they are not testable this way.
Runs are broken at clear text, holes and signs without a value. Text: transcription_v2.txt.
The values were chosen by context on these same pages (f. 56r excepted), so rank 1 is consistency, not independent proof."""
import os, re, sys, unicodedata
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', '..'))
from lang import lm
M = lm.load('it-cinquecento', order=4, spaces=False)
def n(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return lm.norm(s, 'early', False)
K = {}; G = {}
for l in open(os.path.join(H, '..', 'key.tsv'), encoding='utf8').read().splitlines()[1:]:
    s, v, g = l.split('\t')[:3]; K[s] = '' if v == '-' else v; G[s] = g
runs = []; page = ''
for l in open(os.path.join(H, 'transcription_v2.txt'), encoding='utf8'):
    if l[0] in '#=': page = l.split()[1]; runs.append((page, [])); continue
    for t in re.findall(r'\([^)]*\)|<hole>|\S+', l.rstrip('\n').split('\t')[1]):
        t = t.lstrip('~')
        if t[0] == '(' or t == '<hole>' or t not in K: runs.append((page, []))
        elif K[t]: runs[-1][1].append(t)
SAME = 'any' not in sys.argv[1:]
word = lambda v: len(v) > 3
C = {w: sorted({v for v in K.values() if v and word(v) == w}) for w in (False, True)}
pos = {}
for r, (p, x) in enumerate(runs):
    for i, t in enumerate(x): pos.setdefault(t, []).append((r, i))
def total(s, v):
    z = 0
    for r, i in pos[s]:
        x = runs[r][1]; f = lambda t: n(v if t == s else K[t])
        L = ''.join(f(t) for t in x[max(0, i-12):i])[-12:]; R = ''.join(f(t) for t in x[i+1:i+13])[:12]
        z += M.score(L + n(v) + R)
    return z
rows = []
for s in K:
    if not K[s] or s not in pos: continue
    c = C[word(K[s])]
    if SAME:
        if word(K[s]): continue
        c = [v for v in c if len(v) == len(K[s])]
    z = sorted(((total(s, v), v) for v in c), reverse=True)
    rk = [v for _, v in z].index(K[s]) + 1
    rows.append((s, K[s], G[s], len(pos[s]), ','.join(sorted({runs[r][0] for r, _ in pos[s]})), rk, len(c), z[0][1], z[1][1] if rk == 1 else z[0][1]))
print('sign\tvalue\tgrade\tplaces\tpages\trank\tof\tbest\tnext_or_better')
for r in rows: print(*r, sep='\t')
print()
for g in ('L', 'L?', 'G', 'C'):
    for w in (False, True):
        q = [r for r in rows if r[2] == g and word(r[1]) == w]
        if q: print(f"# grade {g}, {'words' if w else 'letters/syllables'}: {len(q)} signs, rank 1: {sum(r[5]==1 for r in q)}, rank 1-3: {sum(r[5]<=3 for r in q)}, expected rank 1 by chance {sum(1/r[6] for r in q):.2f}; in one place only: {sum(r[3]==1 for r in q)}")
print('# G and C values that do not occur:', ' '.join(s for s in K if K[s] and G[s] in 'GC' and s not in pos))
print('# gg.3xdd: so %.2f, su %.2f' % (total('gg.3xdd', 'so'), total('gg.3xdd', 'su')))
