"""Mesure PREREG law-lauriston-c2-099-1767 (reprise de missions-f5a45/cryptanalysis/validate_norm.py).
Ajouts : entrées à plusieurs nombres (a.b.c) appliquées par plus long appariement en tête ; témoins graine 20261221 ;
critère PREREG : S >= 0,85 ET S >= meilleur témoin + 0,30.
usage: measure.py KEY.tsv H.txt [N=200]"""

import sys, re, random, unicodedata
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()).replace('œ', 'oe').replace('æ', 'ae')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = s.replace('j', 'i').replace('v', 'u').replace('y', 'i')
    return re.sub(r'[^a-z]', '', s)
key = {}
for l in open(sys.argv[1], encoding='utf-8'):
    if l.startswith('group') or l.startswith('#'): continue
    f = l.rstrip('\n').split('\t'); key[f[0]] = f[1]
gl, groups = [], []
for l in open(sys.argv[2], encoding='utf-8'):
    if l.startswith('#') or '|' not in l: continue
    a, b = l.split('|', 1); gl.append(a)
    groups += [t for t in b.split() if re.fullmatch(r'\d+', t)]
# mots en clair intercalés : retirés côté chiffre (ignorés ci-dessus) ; côté glose ils ne figurent pas (glose = clair des groupes)
words = [norm(w) for w in re.split(r"[\s'’\-]+", ' '.join(gl))]
words = [w for w in words if w]
ref = ''.join(words)
wspan = []; p = 0
for w in words: wspan.append((p, p + len(w))); p += len(w)
BAND = 80
def nw(dec, ref):
    n, m = len(dec), len(ref)
    NEG = -10**9
    # banded DP over i (dec) ; j around i*m/n
    prev = {}; back = []
    cur = {0: 0}; bk = {0: None}
    rows = [(cur, bk)]
    for j in range(1, m + 1):
        if j - 0 > BAND + abs(0): break
    # simple full-band implementation
    D = [dict() for _ in range(n + 1)]; B = [dict() for _ in range(n + 1)]
    for i in range(n + 1):
        c = int(i * m / max(n, 1)); lo, hi = max(0, c - BAND), min(m, c + BAND)
        for j in range(lo, hi + 1):
            if i == 0 and j == 0: D[0][0] = 0; B[0][0] = None; continue
            best = NEG; bb = None
            if i > 0 and j > 0 and (j - 1) in D[i - 1]:
                v = D[i - 1][j - 1] + (1 if dec[i - 1] == ref[j - 1] else -1)
                if v > best: best, bb = v, 'M'
            if i > 0 and j in D[i - 1]:
                v = D[i - 1][j] - 1
                if v > best: best, bb = v, 'I'   # lettre décodée insérée
            if j > 0 and (j - 1) in D[i]:
                v = D[i][j - 1] - 1
                if v > best: best, bb = v, 'D'   # lettre de glose non couverte
            if bb: D[i][j] = best; B[i][j] = bb
    # traceback
    i, j = n, m
    if j not in D[n]: j = max(D[n], key=D[n].get)
    match = [False] * m; ins_before = [0] * (m + 1)
    while i > 0 or j > 0:
        op = B[i].get(j)
        if op == 'M':
            if dec[i - 1] == ref[j - 1]: match[j - 1] = True
            i -= 1; j -= 1
        elif op == 'I': ins_before[j] += 1; i -= 1
        elif op == 'D': j -= 1
        else: break
    return match, ins_before
MAXL = 6
def decode(k):
    out = []; i = 0; known = 0
    while i < len(groups):
        for L in range(MAXL, 0, -1):
            kk = '.'.join(groups[i:i + L])
            if i + L <= len(groups) and kk in k:
                out.append(norm(k[kk])); i += L; known += L; break
        else:
            out.append('#'); i += 1
    return ''.join(out), known
def score(k):
    dec, _ = decode(k)
    match, ins = nw(dec, ref)
    c = sum(match) / len(ref)
    ok = 0
    for a, b in wspan:
        if all(match[a:b]) and not any(ins[x] for x in range(a + 1, b)): ok += 1
    return c, ok / len(wspan)
c, w = score(key)
_, known = decode(key)
print(f'clé : caractères {c:.4f}  mots {w:.4f}  (glose {len(ref)} lettres, {len(wspan)} mots, {len(groups)} groupes, couverts {known} = {known/len(groups):.3f})', flush=True)
print('déchiffrement :', decode(key)[0])
N = int(sys.argv[3]) if len(sys.argv) > 3 else 200
random.seed(20261221); gs = list(key); vals = [key[g] for g in gs]; C = []; W = []
for _ in range(N):
    random.shuffle(vals); a, b = score(dict(zip(gs, vals))); C.append(a); W.append(b)
C.sort(); W.sort()
if N:
    print(f'témoins ({N}) : caractères médiane {C[N//2]:.4f} max {C[-1]:.4f} ; mots médiane {W[N//2]:.4f} max {W[-1]:.4f}')
    print('SUCCÈS selon le PREREG' if c >= 0.85 and c >= C[-1] + 0.30 else 'ÉCHEC selon le PREREG')
