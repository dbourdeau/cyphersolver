#!/usr/bin/env python3
"""Write the solver inputs into DIR: the target, six shuffled targets, two real messages with known labels (F43, F47),
and one text enciphered here under random labels with 21% of its groups damaged (the rate of the target)."""
import sys, re, random, pathlib
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent)); import decode as D
O = pathlib.Path(sys.argv[1]); O.mkdir(exist_ok=True)
inv = lambda s: ''.join(str(s.index(str(d))) for d in range(10))
def fmt(b, p, c): ps = sorted(p); return f"{inv(b)} {''.join(str(p.index(x)) for x in ps)} {inv(c)}", ','.join(ps)
T = {}; rep = None
for l in (H.parent / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('['): rep = l[1:4]; n = 0; continue
    if not l or l[0] == '#' or not rep: continue
    n += 1; g = [x for x in l.split() if re.fullmatch(r'[\d.]{4}', x) and x not in ('.163', '4744')]
    if rep == '108' and n == 8: continue
    if rep == '108' and n == 9: g[3] = '0975'
    T.setdefault(('A107' if n <= 2 else 'B107') if rep == '107' else 'R' + rep, []).extend(g)
w = lambda f, t: (O / f).write_text(''.join(f"{k} {' '.join(v)}\n" for k, v in t.items()))
w('target.txt', T)
allg = [g for v in T.values() for g in v if '.' not in g]
for s in range(6):
    random.seed(s); cols = [[g[k] for g in allg] for k in (0, 3)]; mid = [g[1:3] for g in allg]
    for x in cols + [mid]: random.shuffle(x)
    it = iter(a + m + d for a, m, d in zip(cols[0], mid, cols[1])); w(f'shuffled{s}.txt', {k: [g if '.' in g else next(it) for g in v] for k, v in T.items()})
M = {}
for l in (H / 'known_messages.tsv').read_text(encoding='utf-8').splitlines():
    if l[0] != '#': key, k, _, g = l.split('\t'); M[k] = (key, g.split())
for k in ('F43', 'F47'): w(k + '.txt', {k: M[k][1]}); print(k, 'true:', *fmt(*D.KEYS[M[k][0]]))
random.seed(20261228); seq = [D.index(g, 'jan28-1920') for g in M['BRZ'][1]][:200]
b, c = [''.join(map(str, random.sample(range(10), 10))) for _ in range(2)]
p = [f'{x}{y}' for x, y in zip(random.sample(range(10), 10), random.sample(range(10), 10))]; out = []
for i in seq:
    g = '0.00' if i is None else b[i // 100] + p[i // 10 % 10] + c[i % 10]
    if random.random() < .21: k = random.randrange(4); g = g[:k] + random.choice('.0123456789') + g[k+1:]
    out.append(g)
w('self.txt', {'X1': out[:100], 'X2': out[100:]}); print('self true:', *fmt(b, p, c))
print('target pages:', ','.join(sorted(D.KEYS['feb23-1920'][1])), ' key in key.txt:', fmt(*D.KEYS['feb23-1920'])[0])
