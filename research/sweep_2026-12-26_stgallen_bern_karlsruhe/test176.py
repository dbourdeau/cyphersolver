"""Simple medieval systems tried on Karlsruhe, Aug. perg. 176, f. 32v, scored as Latin (lang model 'la'), with a control."""
import sys, itertools, random
sys.path.insert(0, '.'); sys.stdout.reconfigure(encoding='utf-8')
from lang import lm
m = lm.load('la'); A = 'abcdefghiklmnopqrstuxyz'          # 23 letters, i/j and u/v one letter
sc = lambda t: m.per_char(lm.norm(t, 'latin'))
def systems(t):
    ix = [A.index(c) for c in t]
    for d in (1, -1):
        for k in range(23): yield f'letters {"" if d > 0 else "reversed alphabet "}+{k}', ''.join(A[(d * i + k) % 23] for i in ix)
    for nm, mp in (('vowel = next letter', dict(zip('bfkpx', 'aeiou'))), ('vowel = letter before', dict(zip('zdhnt', 'aeiou')))):
        yield nm, ''.join(mp.get(c, c) for c in t)
def best(t):
    return max((sc(x), nm + d, x) for nm, u in systems(t) for d, x in (('', u), (', backwards', u[::-1])))
# doubtful signs in several copies: Y or r; z or 3 (= z/m); 2 or r; crossed d = d; M/W = m/u; H-like = h/k
res = []
for a, b, c, w, h, q in itertools.product('yr', 'zm', 'rz', 'mu', 'hk', 'te'):
    res.append(best(f'{a}i{a}pp' + f'eb{"u"}{b}y{c}dddn{q}g' + f'bo{w}kf{h}'))
res.sort(reverse=True)
for r in res[:5]: print('%.2f  %-34s %s' % r)
random.seed(1)
print('control, Latin of the same length in the same systems:')
for p in ('nontibisitnostrasgratumxp', 'incipitliberaugustiniepis', 'orateprosscriptorepeccato'):
    p = ''.join({'v': 'u', 'j': 'i'}.get(c, c) for c in p)[:23]; k = random.randrange(1, 23)
    print('%.2f  %-34s %s' % best(''.join(A[(A.index(c) + k) % 23] for c in p)))
