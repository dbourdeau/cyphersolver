"""key_2.tsv, unchanged, on the two enciphered pieces of BayHStA, NL Montgelas 74. Same rule as verification/outils/mesure.py.
A grade A value counts when it is found, in order, in the clear text of its line or a line beside it; 200 permuted keys, seed 1799.
Run: python3 -I -B measure.py"""
import os, random, re, unicodedata
H = os.path.dirname(os.path.abspath(__file__))
def norm(s):
    s = s.replace('œ', 'oe').replace('ç', 'c')
    return re.sub('[^a-z0-9]', '', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)))
A = {}
for l in open(os.path.join(H, '..', '..', 'key_2.tsv'), encoding='utf8'):
    p = l.rstrip('\n').split('\t')
    if len(p) > 2 and p[1] == 'A' and p[2] != '(nul)': A[p[0]] = p[2]
def load(r, n, fix=None):
    G, T = [], []
    for l in open(os.path.join(H, 'copies', r, n + '.txt'), encoding='utf8'):
        if l[0] in '#@' or '|' not in l: continue
        a, b = l.rsplit('|', 1)
        if fix: a = a.replace(*fix)
        G.append(re.findall(r'\d+', b)); T.append(norm(re.sub(r'\[.*?\]', '', a)))
    return G, T
def score(G, T, key):
    off = [0]
    for t in T: off.append(off[-1] + len(t))
    X = ''.join(T); ptr = ok = n = 0
    for i, r in enumerate(G):
        lo, hi = off[max(0, i - 1)], off[min(len(T), i + 2)]
        for g in r:
            if g not in key: continue
            n += 1; j = X.find(key[g], max(ptr, lo), hi)
            if j >= 0: ok += 1; ptr = j + len(key[g])
    return ok, n
def report(name, G, T):
    ok, n = score(G, T, A); R = random.Random(1799); gs = list(A); v = [A[g] for g in gs]; P = []
    for _ in range(200):
        R.shuffle(v); a, b = score(G, T, dict(zip(gs, v))); P.append(a / b if b else 0)
    print(f'{name}: {sum(map(len, G))} groups, {ok}/{n} = {ok/n:.3f}, permuted keys max {max(P):.3f} mean {sum(P)/200:.3f}')
for n, w in (('M05', 'piece B'), ('M04', 'piece A')):
    for r in 'AB': report(f'{w}, copy {r}', *load(r, n))
report('piece B, copy A, "leste" read as "liste" (after the fact, not the test)', *load('A', 'M05', ('leste', 'liste')))
