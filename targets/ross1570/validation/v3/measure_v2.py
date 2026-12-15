# PREREG-v2 — MESURE UNIQUE : part des mots SÛRS du déchiffrement f. 474 confirmés par la copie en clair f. 102.
# Usage : /usr/bin/python3 -I measure_v2.py DECHIFFREMENT-APPLIQUE.json CLAIR-CONSENSUS.json EQUIVALENCES.tsv ../mesure/KEY.json [200] [20261205102]
# Tout est figé dans PREREG-v2.md §4-6 ; ne pas modifier après le hachage.
import json, re, sys, random, functools
D = json.load(open(sys.argv[1])); CL = json.load(open(sys.argv[2]))['mots']
NW = int(sys.argv[5]) if len(sys.argv) > 5 else 200
SEED = int(sys.argv[6]) if len(sys.argv) > 6 else 20261205102
def norm(w):
    w = w.lower().replace('ſ', 's').replace('&', 'and')
    w = re.sub(r'[^a-z]', '', w)                     # crochets d'abréviation, ponctuation, chiffres
    w = w.replace('quh', 'wh').replace('sch', 'sh').replace('ck', 'k')
    w = w.translate(str.maketrans('vwjy', 'uuii'))   # u/v/w ; i/j/y
    if len(w) >= 5 and w.endswith('it'): w = w[:-2] + 'ed'   # participe écossais -it ↔ -ed
    w = re.sub(r'(.)\1+', r'\1', w)                  # lettres doublées
    if len(w) >= 4 and w.endswith('e'): w = w[:-1]   # e final
    return w
EQ = set()
for l in open(sys.argv[3], encoding='utf-8'):
    if l.strip() and not l.startswith('#'):
        a, b = l.rstrip('\n').split('\t')[:2]; EQ.add((norm(a), norm(b))); EQ.add((norm(b), norm(a)))
def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[j-1] + 1, p[j-1] + (x != y)))
        p = q
    return p[-1]
@functools.lru_cache(maxsize=None)          # cache pur (aucun effet sur le résultat)
def confirm(d, c):
    a, b = norm(d), norm(c)
    if not a or not b: return False
    if a == b or (a, b) in EQ: return True
    m = min(len(a), len(b))
    return (m >= 4 and lev(a, b) <= 1) or (m >= 8 and lev(a, b) <= 2)
CN = CL
def run(toks):
    n, m = len(toks), len(CN)
    def sub(i, j):
        t = toks[i]
        if t['st'] == 'CODE' or not t['w']: return 0
        return 3 if confirm(t['w'], CN[j]) else -1
    S = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): S[i][0] = -i
    for j in range(1, m + 1): S[0][j] = -j
    for i in range(1, n + 1):
        Si, Sp = S[i], S[i-1]
        for j in range(1, m + 1):
            Si[j] = max(Sp[j-1] + sub(i-1, j-1), Sp[j] - 1, Si[j-1] - 1)
    i, j, al = n, m, {}
    while i > 0 or j > 0:
        if i > 0 and j > 0 and S[i][j] == S[i-1][j-1] + sub(i-1, j-1):
            al[i-1] = j-1; i -= 1; j -= 1
        elif i > 0 and S[i][j] == S[i-1][j] - 1:
            i -= 1
        else:
            j -= 1
    res = []
    for k, t in enumerate(toks):
        if t['st'] != 'SUR': continue
        c = CN[al[k]] if k in al else None
        res.append((t['L'], t['w'], c, bool(c is not None and confirm(t['w'], c))))
    return res
def score(res, lo=1, hi=23):
    r = [x for x in res if lo <= int(x[0][1:]) <= hi]
    return (sum(x[3] for x in r) / len(r)) if r else 0.0, len(r)
key = json.load(open(sys.argv[4]))
ALPHA = sorted({x for v in key.values() if v and not v.startswith('[') for x in v.split('/')})
res = run(D); M, N = score(res)
rng = random.Random(SEED); W = []
for _ in range(NW):
    perm = ALPHA[:]; rng.shuffle(perm); tr = str.maketrans(''.join(ALPHA), ''.join(perm))
    T2 = [dict(t, w=t['w'].translate(tr)) if t['st'] != 'CODE' else t for t in D]
    W.append(score(run(T2))[0])
mx = max(W)
out = {'M': round(M, 4), 'M_exact': M, 'n_surs': N, 'confirmes': sum(x[3] for x in res),
       'max_temoins': round(mx, 4), 'moy_temoins': round(sum(W) / len(W), 4), 'n_temoins': NW, 'graine': SEED,
       'seuil_abs': 0.85, 'seuil_rel': round(mx + 0.30, 4),
       'VALIDEE': bool(M >= 0.85 and M >= mx + 0.30),
       'secondaire_non_decisionnel': {'L01-L12': score(res, 1, 12), 'L13-L23': score(res, 13, 23)},
       'surs_non_confirmes': [[x[0], x[1], x[2]] for x in res if not x[3]]}
print(json.dumps(out, ensure_ascii=False))
