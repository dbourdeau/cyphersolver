"""Control for the digit headings of 06 Hk 3655: decode every row, then compare with the book's own index, which is
written in another system (kemsala letters, ../ankara3655). Null: the letter values shuffled; and the dots ignored.
usage: python control.py > control.txt      (seconds)
"""
import os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ankara3655'))
from decode import rows, kemsala, digits, fold, ABJAD
sys.stdout.reconfigure(encoding='utf-8')
random.seed(3655)
N = 5000
def report(name, n, real, null, unit='exact'):
    print(f"  {name}: real {real:.3g} of {n} {unit}; control mean {sum(null)/len(null):.3g}, best {max(null):.3g}; {sum(x >= real for x in null)} of {len(null)} reach it")
I = rows('index_f0.tsv')
R = rows('digits.tsv')
bad = [r for r in R if fold(digits(r['cipher'])) != fold(r['reading'])]
print(f"A. {len(R)} headings, {sum(len(r['cipher'].replace('/', ' ').split()) for r in R)} numbers, {len(R)-len(bad)} headings letter for letter")
print(' ', {k: sum(r['confidence'] == k for r in R) for k in {r['confidence'] for r in R}})
print('B. digit headings against the index word at the same riddle')
place = {r['place']: r['cipher'] for r in rows('digits.tsv')}
P = [(place[r['heading_place']], fold(kemsala(r['cipher']))) for r in I if r['heading_system'] == 'digits']
W = [(r['cipher'], fold(r['heading_word'])) for r in I if r['cipher'][0].isdigit()]
print('  index words written in digits, against the tree heading:', ', '.join(f"{c} = {fold(digits(c))} | {w}" for c, w in W))
def score(tab, first=True):
    n = 0
    for c, w in P:
        d = fold(digits(c, tab)); n += d.startswith(w)
    return n
def shuf():
    v = list(ABJAD.values()); random.shuffle(v); return dict(zip(ABJAD, v))
report('exact', len(P), score(ABJAD), [score(shuf()) for _ in range(N)])
nodots = {n: ABJAD[int(str(n)[0])] for n in ABJAD}
print('  dots ignored (every digit a unit):', score(nodots), 'of', len(P))
for c, w in P:
    if not fold(digits(c)).startswith(w): print('     not exact:', fold(digits(c)), '| index', w)

