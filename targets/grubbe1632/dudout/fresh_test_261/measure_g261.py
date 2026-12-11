# measure_g261.py -- PREREG-G261 : ONE execution, output -> MESURE-G261.txt
import json, random, re
NORM = {'å': 'a', 'ä': 'a', 'ö': 'o', 'ü': 'y', 'v': 'w', 'j': 'i'}
def n(c): return NORM.get(c, c)
# key = key.tsv of PR #1187 (commit 28afbb9612), frozen as key-PR1187.tsv
K, NULLS = {}, set()
for line in open('key-PR1187.tsv', encoding='utf-8'):
    if line.startswith('#') or line.startswith('code\t'): continue
    f = line.rstrip('\n').split('\t')
    if not f[0].isdigit() or int(f[0]) >= 100: continue
    c, v = int(f[0]), f[1].strip()
    if '(null)' in v: NULLS.add(c); continue
    if v == '-': continue
    alts = set(n(x) for x in re.findall(r'[a-zåäöü]', v))
    K[c] = frozenset(alts)
T = json.load(open('TRANS-261.json', encoding='utf-8'))
G = json.load(open('GLOSS-263.json', encoding='utf-8'))
seq = [g for s in T['segments'] for g in s['groups']]
# D: letter groups only (int < 100, or '?'); word codes and nomenclators dropped; key nulls dropped
codes = [g for g in seq if (isinstance(g, int) and g < 100 and g not in NULLS) or g == '?']
P = ''.join(n(ch) for r in G['rows'] for ch in r['letters'])
def dec(key): return [key.get(c, None) if c != '?' else None for c in codes]
def nw(D, P, m=2, x=-1, g=-2):
    a, b = len(D), len(P)
    ok = lambda i, j: D[i] is not None and P[j] in D[i]
    S = [[0] * (b + 1) for _ in range(a + 1)]
    for i in range(1, a + 1): S[i][0] = i * g
    for j in range(1, b + 1): S[0][j] = j * g
    for i in range(1, a + 1):
        for j in range(1, b + 1):
            S[i][j] = max(S[i-1][j-1] + (m if ok(i-1, j-1) else x), S[i-1][j] + g, S[i][j-1] + g)
    i, j, same = a, b, 0
    while i > 0 and j > 0:
        s = m if ok(i-1, j-1) else x
        if S[i][j] == S[i-1][j-1] + s: same += (s == m); i -= 1; j -= 1
        elif S[i][j] == S[i-1][j] + g: i -= 1
        else: j -= 1
    return same
A = lambda key: nw(dec(key), P) / len(P)
a0 = A(K)
rng = random.Random(20261203)
cs, vs = list(K), list(K.values())
W = []
for _ in range(200):
    p = vs[:]; rng.shuffle(p); W.append(A(dict(zip(cs, p))))
ok = a0 >= 0.85 and a0 >= max(W) + 0.30
show = ''.join('?' if d is None else '/'.join(sorted(d)) if len(d) > 1 else next(iter(d)) for d in dec(K))
print(f'key-PR1187 : {len(K)} letter codes, nulls {sorted(NULLS)} ; 261 : {len(codes)} letter groups ; P (sheet 263/264) : {len(P)} letters')
print(f'D = {show}')
print(f'P = {P}')
cov = sum(1 for c in codes if c in K) / len(codes)
print(f'coverage of key on the 261 letter groups = {cov:.3f}')
print(f'A = {a0:.4f} ; controls max {max(W):.4f} mean {sum(W)/len(W):.4f} (200) -> {"PASS" if ok else "FAIL"}')
print(f'volume: {len(P)} letters < 300 -> indicative only (declared in PREREG)')
