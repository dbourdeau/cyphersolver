"""98v.10: S15 and S17 with the other 15 signs fixed: every one of the 28 letters scored by the char 5-gram and the word model."""
import sys; sys.argv = ['x', 'none']
sys.path.insert(0, 'targets/ljs51corpus/solve_98v')
from solve import *
KEY = dict(S1='ل',S2='ي',S3='ف',S4='ر',S5='و',S6='ه',S7='م',S8='ا',S9='ض',S10='ط',S11='ج',S12='ع',S13='ت',S14='ق',S15='خ',S16='ب',S17='ث')
used = {v for k, v in KEY.items() if k not in ('S15', 'S17')}
def dec(**k): K = {**KEY, **k}; return [''.join(K[s] for s in g) for g in GROUPS]
for sg, gi in (('S15', 8), ('S17', 10)):
    r = []
    for c in lm.AR_LETTERS:
        w = dec(**{sg: c}); r.append((m.score('    ' + ' '.join(w) + ' ') + wscore(w), m.score('    ' + ' '.join(w) + ' '), c, w[gi], U[w[gi]], 'used' if c in used else 'free'))
    r.sort(reverse=True); print(sg)
    for x in r[:14]: print('  %8.2f %8.2f %s %s count %d %s' % x)
for t in ['S2','S7','S10','S14','S16','S11','S3']:
    r = []
    for c in lm.AR_LETTERS:
        if c in used and c != KEY[t]: continue
        w = dec(**{t: c}); r.append((round(m.score('    ' + ' '.join(w) + ' ') + wscore(w), 1), c))
    r.sort(reverse=True); print(t, KEY[t], r[:4])
