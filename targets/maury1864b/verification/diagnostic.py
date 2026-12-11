"""Post-freeze diagnostic (not the frozen test): find, for each cipher group, the key phase at
which it decodes, and show the decode with W->N and other class alternatives.
Run from this folder: python3 diagnostic.py > diagnostic_v1.txt"""
import json, itertools
from pathlib import Path
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; K = 'COMPLETEVICTORY'
S = json.loads((Path(__file__).resolve().parent / 'settled.json').read_text())
def d(g, ph): return ''.join('?' if c not in A else A[(A.index(c) - A.index(K[(ph + i) % 15])) % 26] for i, c in enumerate(g))
def e(p, ph): return ''.join(A[(A.index(c) + A.index(K[(ph + i) % 15])) % 26] for i, c in enumerate(p))
for item in ['95', '96']:
    print('== item', item)
    ph = 0
    for g in S[item]['groups']:
        print('%-14s strict-phase %2d -> %s' % (g, ph % 15, d(g, ph)), end='')
        alts = [p for p in range(15) if p != ph % 15]
        print('   | all phases:', ' '.join('%d:%s' % (p, d(g, p)) for p in range(15)) if len(g) <= 5 else '')
        ph += len(g)

# ---- resync diagnostic: key phase taken from the period clear-word lengths (post-freeze) ----
print('\n== item 96, phase from period clear-word lengths (Rosenbach decoded copy) ==')
words = 'DESERTERS FROM FARRAGUTS FLEET EIGHT THOUSAND PRUDENCE URGES THAT REINFORCEMENTS SENT HERE IF POSSIBLE EFFECTIVE TOTAL FOUR THOUSAND AND EIGHTY EIGHT GEORGIA'.split()
g = S['96']['groups']
brent = [g[0] + g[1]] + g[2:17] + [g[17][:4], None, None, None, g[18], g[19]]
ph = hit = tot = 0
for ct, w in zip(brent, words):
    exp = e(w, ph)
    if ct is None:
        print('%2d %-14s %-14s %-14s expected %s  (not on the Brent sheet)' % (ph % 15, '-', '-', w, exp))
    else:
        dd = d(ct, ph) if len(ct) == len(w) else '(length %d vs %d)' % (len(ct), len(w))
        diffs = [] if len(ct) != len(w) else ['%s>%s' % (a, b) for a, b in zip(ct, exp) if a != b]
        if len(ct) == len(w):
            m = sum(a == b for a, b in zip(ct, exp)); hit += m; tot += len(w)
        print('%2d %-14s %-14s %-14s expected %-14s %s' % (ph % 15, ct, dd, w, exp, ' '.join(diffs)))
    ph += len(w)
print('equal-length groups: %d/%d letters agree with the re-encrypted period clear text' % (hit, tot))
print('REINFORCEMENTS: sheet FVGPTAGWIIBU, expected FVGPTAGNIFIIBU (FI missing; W/N)')
print('GEORGIA: sheet OGFXGC, expected OGHFXGC (H missing)')
print('FOUR: sheet WMWFW; first four letters vs expected', e('FOUR', 13))
