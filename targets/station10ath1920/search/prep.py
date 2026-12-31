#!/usr/bin/env python3
"""Write the score tables for ann.cpp.  python prep.py FREQ OUT [MESSAGE]
FREQ    = Russian word frequency list, "word count" per line (used: ru_50k.txt of github.com/hermitdave/FrequencyWords)
MESSAGE = a message id of known_messages.tsv to leave out: its sequence and the entries seen only in it are forgotten.
Conjectured entries of book.tsv are never used."""
import sys, re, math, collections, functools, pathlib
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent)); import decode as D
freq, out = sys.argv[1:3]; ex = sys.argv[3] if len(sys.argv) > 3 else None
S = {}
for l in (H / 'known_messages.tsv').read_text(encoding='utf-8').splitlines():
    if l[0] != '#': key, k, _, g = l.split('\t'); S[k] = [D.index(x, key) for x in g.split()]
T = {i: re.sub(r'\(.*', '', t).split('/')[0] for i, (t, s) in D.BOOK.items() if s != 'conjecture'}
if ex: rest = {i for k, s in S.items() if k != ex for i in s}; T = {i: t for i, t in T.items() if i in rest}
cnt = collections.Counter(i for k, s in S.items() if k != ex for i in s if i is not None); N = sum(cnt.values())
U = [math.log((cnt.get(i, 0) + (0.35 if i in T else 0.12)) / (N + 200) * 1000) for i in range(1000)]
g3 = collections.Counter(); g2 = collections.Counter(); g1 = collections.Counter(); c2 = collections.Counter()
for l in open(freq, encoding='utf-8'):
    w, c = l.split(); w = w.replace('ё', 'е'); c = int(c) ** .75
    if not re.fullmatch('[а-я]+', w): continue
    for a in range(len(w)):
        g1[w[a]] += c
        if a > 0: g2[w[a-1:a+1]] += c
        if a > 1: g3[w[a-2:a+1]] += c
for k, v in g3.items(): c2[k[:2]] += v
tot = sum(g1.values())
@functools.lru_cache(None)
def lp(ctx, ch):
    p1 = g1[ch] / tot; a = sum(g2[ctx[-1:] + x] for x in g1) if ctx else 0; bi = g2[ctx[-1:] + ch] / a if a else p1
    p = .15 * p1 + .35 * bi
    if len(ctx) > 1: b = c2[ctx[-2:]]; p += .5 * (g3[ctx[-2:] + ch] / b if b else p1)
    else: p += .5 * bi
    return math.log(p / p1)
def cls(i): t = T.get(i); return 'u' if t is None else 'd' if t.isdigit() else 'w' if re.match('[а-я]', t) else 'p'
cb = collections.Counter(); ca = collections.Counter()
for k, s in S.items():
    if k != ex:
        for a, b in zip(s, s[1:]):
            if a is not None and b is not None: cb[cls(a) + cls(b)] += 1; ca[cls(b)] += 1
ct = sum(ca.values()); cA = collections.Counter()
for k, v in cb.items(): cA[k[0]] += v
def J(i, j):
    a, b = cls(i), cls(j); s = math.log(((cb[a+b] + 1) / (cA[a] + 4)) / ((ca[b] + 1) / (ct + 4)))
    if a == b == 'w':
        x, y = T[i][-2:], T[j]; s += .6 * (lp(x, y[0]) + (lp((x + y[0])[-2:], y[1]) if len(y) > 1 else 0))
    return s
with open(out, 'w') as f:
    f.write(' '.join(f'{u:.4f}' for u in U) + '\n')
    for i in range(1000): f.write(' '.join(f'{J(i, j):.3f}' for j in range(1000)) + '\n')
print(out, 'known entries', len(T), 'groups in training', N, 'left out', ex)
