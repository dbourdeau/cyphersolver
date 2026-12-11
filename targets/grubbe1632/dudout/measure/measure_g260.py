# measure_g260.py — PREREG-G260 : UNE exécution, sortie -> MESURE-G260.txt
import json, random
K = {int(c): v['value'] for c, v in json.load(open('KEY-G259.json'))['key'].items()}
T = json.load(open('TRANS-260.json'))['lines']
G = json.load(open('GLOSS-259.json'))
NORM = {'å': 'a', 'ä': 'a', 'ö': 'o'}
# passage 260 = L1 + L2 + L3 + 8 premiers groupes de L4 (fixé dans PREREG)
passage = T[0] + T[1] + T[2] + T[3][:8]
codes = [g for g in passage if isinstance(g, int) and g < 100]
P = ''.join(NORM.get(v, v) for r in G['rows'] for (c, v, _) in r['pairs']
            if isinstance(c, int) and c < 100 and len(v) == 1)

def dec(key):
    return ''.join(key.get(c, '?') for c in codes)

def nw(a, b, m=2, x=-1, g=-2):
    n, k = len(a), len(b)
    S = [[0] * (k + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): S[i][0] = i * g
    for j in range(1, k + 1): S[0][j] = j * g
    for i in range(1, n + 1):
        for j in range(1, k + 1):
            S[i][j] = max(S[i-1][j-1] + (m if a[i-1] == b[j-1] and a[i-1] != '?' else x),
                          S[i-1][j] + g, S[i][j-1] + g)
    i, j, same = n, k, 0
    while i > 0 and j > 0:
        s = m if a[i-1] == b[j-1] and a[i-1] != '?' else x
        if S[i][j] == S[i-1][j-1] + s:
            same += (s == m); i -= 1; j -= 1
        elif S[i][j] == S[i-1][j] + g: i -= 1
        else: j -= 1
    return same

def A(key):
    return nw(dec(key), P) / len(P)

a0 = A(K)
rng = random.Random(20261202)
cs, vs = list(K), list(K.values())
W = []
for _ in range(200):
    p = vs[:]; rng.shuffle(p); W.append(A(dict(zip(cs, p))))
ok = a0 >= 0.85 and a0 >= max(W) + 0.30
print(f'KEY-G259 : {len(K)} codes ; passage 260 : {len(codes)} groupes lettres ; P (gloses 259) : {len(P)} lettres')
print(f'D = {dec(K)}')
print(f'P = {P}')
print(f'A = {a0:.4f} ; témoins max {max(W):.4f} moy {sum(W)/len(W):.4f} -> {"PASS" if ok else "ECHEC"}')
allc = [g for l in T for g in l if isinstance(g, int) and g < 100]
rest = [g for l in T[3:] for g in l if isinstance(g, int) and g < 100][8:]
cov = lambda L: sum(c in K for c in L) / len(L)
print(f'indicatif (sans verdict) : couverture KEY-G259 sur tout 260 = {cov(allc):.3f} ({len(allc)} groupes) ; hors passage = {cov(rest):.3f}')
