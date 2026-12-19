"""Mesure unique (PROTOCOLE.md) : décodage de V avec K1, NW contre V_ref ; 200 témoins (permutation des valeurs, graine 20261102).
usage: validate.py K1_key.tsv V.txt V_ref.tsv"""
import sys, re, random, unicodedata
def norm(s):
    s = re.sub(r'[\[\]]', '', s)
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = s.replace('ç','c').replace('j','i').replace('v','u').replace('y','i'); return re.sub(r'[^a-z ]', '', s)
key = {}
for l in open(sys.argv[1], encoding='utf-8'):
    if l.startswith('#') or l.startswith('group'): continue
    f = l.rstrip('\n').split('\t'); key[f[0]] = f[1]
segs = {}
for l in open(sys.argv[2], encoding='utf-8'):
    if l.startswith('#') or '|' not in l: continue
    p = [x.strip() for x in l.split('|')]
    if len(p) > 4 and 'COUPE' in p[4]: continue
    segs[p[0]] = [t.rstrip('?') for t in p[2].split() if t != ';']
ref = {}
for l in open(sys.argv[3], encoding='utf-8'):
    if l.startswith('#') or '\t' not in l: continue
    k, v = l.rstrip('\n').split('\t'); ref[k] = norm(v)
ids = [k for k in segs if k in ref]
words = []; R = ''
for k in ids:
    for w in ref[k].split(): words.append((len(R), len(R) + len(w))); R += w
def dec(k, K):
    out = ''
    for k2 in ids:
        for g in segs[k2]:
            if g in K: out += K[g]
            elif re.fullmatch(r'\d{3}', g): out += ''
            else: out += '#'
    return out
def nw(a, b):
    n, m = len(a), len(b)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): D[i][0] = -i
    for j in range(1, m + 1): D[0][j] = -j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = max(D[i-1][j-1] + (1 if a[i-1] == b[j-1] else -1), D[i-1][j] - 1, D[i][j-1] - 1)
    i, j = n, m; match = [False] * m; ins = [0] * (m + 1)
    while i > 0 and j > 0:
        if D[i][j] == D[i-1][j-1] + (1 if a[i-1] == b[j-1] else -1):
            match[j-1] = a[i-1] == b[j-1]; i -= 1; j -= 1
        elif D[i][j] == D[i-1][j] - 1: ins[j] += 1; i -= 1
        else: j -= 1
    return match, ins
def score(K):
    d = dec(None, K); m, ins = nw(d, R)
    c = sum(m) / len(R)
    w = sum(1 for a, b in words if all(m[a:b]) and not any(ins[x] for x in range(a + 1, b))) / len(words)
    return c, w, d
c, w, d = score(key)
ng = sum(len(segs[k]) for k in ids); unk = sum(1 for k in ids for g in segs[k] if g not in key and not re.fullmatch(r'\d{3}', g))
print(f'V : {len(ids)} passages, {ng} groupes, {unk} inconnus ; référence {len(R)} lettres, {len(words)} mots')
print(f'clé K1 : caractères {c:.3f}  mots {w:.3f}')
print('décodé :', d); print('référence :', R)
random.seed(20261102); gs = list(key); vals = [key[g] for g in gs]; C = []; W = []
for _ in range(200):
    random.shuffle(vals); a, b, _ = score(dict(zip(gs, vals))); C.append(a); W.append(b)
C.sort(); W.sort()
print(f'témoins (200) : caractères médiane {C[100]:.3f} max {C[-1]:.3f} ; mots médiane {W[100]:.3f} max {W[-1]:.3f}')
print(f'seuil décisif : caractères >= 0.85 ET >= max témoins + 0.30 = {C[-1] + 0.30:.3f}')
print('VALIDÉ' if c >= 0.85 and c >= C[-1] + 0.30 else 'NON VALIDÉ selon le protocole')
