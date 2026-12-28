"""Controls for the two systems of 06 Hk 3655. Runs in well under a minute.
A. index (kemsala) against the page headings written in TREES or DIGITS: two other systems, so the plain words are independent.
B. kemsala page headings against the pooled words of the tree and digit headings (any page).
C. digit headings against the kemsala index at the same riddle; control = letter values shuffled, and dots ignored.
Null for A and B: random reciprocal pairings of the same 14 undotted signs. Tree words: trees_for_control.tsv, read by a sibling session.
"""
import random, sys
from difflib import SequenceMatcher
from decode import rows, kemsala, digits, fold, ABJAD
sys.stdout.reconfigure(encoding='utf-8')
random.seed(3655)
N = 5000
SIGNS = list('كمهلدرسعاوحط') + ['\1', '\2']          # \1 = lam-alif ligature, \2 = sad

def rand_key():
    s = SIGNS[:]; random.shuffle(s)
    k = {}
    for a, b in zip(s[::2], s[1::2]): k[a], k[b] = b, a
    return k
REAL = {}
for a, b in ['كم', 'هل', 'در', 'سع', 'او', 'حط', '\1\2']: REAL[a], REAL[b] = b, a
def dec(s, k):
    s = s.replace('لا', '\1').replace('ص', '\2')
    return fold(''.join(k.get(c, c) for c in s).replace('\1', 'لا').replace('\2', 'ص'))
def sim(a, b): return SequenceMatcher(None, a, b, autojunk=False).ratio()

def report(name, n, real, null, unit='exact'):
    ge = sum(x >= real for x in null)
    print(f"  {name}: real {real:.3g} of {n} {unit}; control mean {sum(null)/len(null):.3g}, best {max(null):.3g}; {ge} of {len(null)} reach it")

I = rows('index_f0.tsv')
T = [r[1] for r in (l.rstrip('\n').split('\t') for l in open('trees_for_control.tsv', encoding='utf-8')) if r[0] != 'place']
A = [(r['cipher'], fold(r['heading_word']), r['heading_system']) for r in I
     if r['heading_system'] in ('trees', 'digits') and r['cipher'] != '—' and not r['cipher'][0].isdigit()]
print('A. index words against tree and digit headings at the same riddle')
for sysname in ('trees', 'digits'):
    S = [(c, w) for c, w, s in A if s == sysname]
    ex = lambda k: sum(dec(c, k) == w for c, w in S)
    report(sysname, len(S), ex(REAL), [ex(rand_key()) for _ in range(N)])
    for c, w in S:
        if dec(c, REAL) != w: print('     not exact:', c, '->', dec(c, REAL), '| heading', w)
S = [(c, w) for c, w, _ in A]
sm = lambda k: sum(sim(dec(c, k), w) for c, w in S) / len(S)
report('mean similarity, both', len(S), sm(REAL), [sm(rand_key()) for _ in range(1000)], '(0-1)')

print('B. kemsala page headings found among the words of the tree and digit headings')
V = {fold(w) for w in T} | {fold(x) for r in rows('digits.tsv') if r['confidence'] == 'good' for x in r['reading'].split()}
K = sorted({r['cipher'] for r in rows('kemsala.tsv')})
hit = lambda k: sum(dec(c, k) in V for c in K)
report(f'distinct forms, list of {len(V)}', len(K), hit(REAL), [hit(rand_key()) for _ in range(N)])
print('     found:', ' '.join(dec(c, REAL) for c in K if dec(c, REAL) in V))

print('C. digit headings against the index word at the same riddle')
place = {r['place']: r['cipher'] for r in rows('digits.tsv')}
P = [(place[r['heading_place']], dec(r['cipher'], REAL)) for r in I if r['heading_system'] == 'digits']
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

print('D. counts')
for f in ('kemsala.tsv', 'digits.tsv'):
    R = rows(f); c = {}
    for r in R: c[r['confidence']] = c.get(r['confidence'], 0) + 1
    print(' ', f, len(R), 'headings:', c)
