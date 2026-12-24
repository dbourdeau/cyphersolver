"""Measure announced in protocol_fr.md. python3 -I -B measure.py KEY.tsv PAIRS.txt [HEEMSKERCK_KEY.tsv] (standard library only)
KEY.tsv is wolfsen1673/key.tsv as on origin/main (commit 3ad3984d31d): tables 36 and 44; table 43 too if a later file is given."""
import re, sys, random, unicodedata
from collections import defaultdict, Counter
CODES = {'268', '163', '118', '464', '114', '76', '521'}
def split(d):
    if d in CODES: return [int(d)]
    out = []
    while d:
        n = 1 if d[0] == '5' else 2          # 5 is the only one-figure number on the pages
        out.append(int(d[:n])); d = d[n:]
    return out
norm = lambda s: re.sub('[^a-z]', '', s.lower()).translate(str.maketrans('jyv', 'iiu'))
KEY = defaultdict(dict)
for l in open(sys.argv[1], encoding='utf-8'):
    t, c, v = l.rstrip('\n').split('\t')[:3]
    if t.isdigit() and len(norm(v)) == 1 and len(v) == 1: KEY[t].setdefault(int(c), norm(v))
W = []; drop = []; run = []
for l in open(sys.argv[2], encoding='utf-8'):
    if l[0] == '#': continue
    lab, *ws = l.split()
    for w in ws:
        d, g = w.split('=', 1)
        if g == '~' or g[0] == '<' or d[0] == '[': continue
        if '1?3' in d: drop.append((lab, d, g)); continue      # figure doubtful in the copies
        ns = split(d.replace('?', '')); g2 = norm(g)
        (W if len(ns) == len(g2) else drop).append((lab, ns, g2) if len(ns) == len(g2) else (lab, d, g))
P = [(lab, n, e) for lab, ns, g in W for n, e in zip(ns, g)]
def score(k, P=P): return sum(k.get(n) == e for _, n, e in P), len(P), sum(n in k for _, n, _ in P)
def show(name, k, seed=274, P=P):
    ok, n, cov = score(k, P); r = random.Random(seed); S = []; ks = list(k)
    for _ in range(200):
        v = list(k.values()); r.shuffle(v); S.append(score(dict(zip(ks, v)), P)[0])
    print(f'{name}: strict {ok} of {n} ({ok/n:.3f}); on the {cov} numbers the table has {ok}/{cov} ({ok/max(cov,1):.3f}); '
          f'200 shuffled: mean {sum(S)/200/n:.3f}, best {max(S)/n:.3f}')
print('words measured', len(W), '| left out, unequal length or doubtful', len(drop))
for d in drop: print('   ', *d)
print('\n1. Tables taken from other letters, unchanged')
for t in sorted(KEY, key=lambda t: t != '44'): show('table ' + t, KEY[t])
if len(sys.argv) > 3:
    H = {}
    for l in open(sys.argv[3], encoding='utf-8'):
        c, v = l.rstrip('\n').split('\t')[:2]
        if c.isdigit() and len(v.split('/')[0]) == 1: H[int(c)] = norm(v.split('/')[0])
    show('heemskerck1675', H)
k = KEY['44']; print('misses of table 44:', Counter((n, e, k.get(n, '-')) for _, n, e in P if k.get(n) != e).most_common())
print('\n2. Table read off the pair (a fit to a known text)')
def fit(P):
    m = defaultdict(Counter)
    for _, n, e in P: m[n][e] += 1
    return m
m = fit(P)
for n in sorted(m): print(n, dict(m[n].most_common()))
A = [p for p in P if p[0][0] in 'ABC' and not p[0].startswith('C2')]; B = [p for p in P if p not in A]
KA = {n: c.most_common(1)[0][0] for n, c in fit(A).items()}
print('fit:', score({n: c.most_common(1)[0][0] for n, c in m.items()})[:2])
show('views 0116-0117 -> 0118-0119', KA, P=B)
