# python3 -I measure.py <dir>  — single measurement per PROTOCOLE-LIMANTOUR.md
import sys, os, re, random, math, unicodedata, json
D = sys.argv[1]
def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z]', '', w)
def body(f):
    out = []
    for l in open(f, encoding='utf-8'):
        if l.startswith('==='):
            tel = l.split()[2]; continue
        out += [(tel, w) for w in l.split()]
    return out
A = body(os.path.join(D, 'transcription/lecteurA-corps.txt'))
B = body(os.path.join(D, 'transcription/lecteurB-corps.txt'))
assert len(A) == len(B)
toks = [(t, norm(a), norm(b)) for (t, a), (_, b) in zip(A, B) if not a.isdigit()]
N = len(toks)
key = {}
for l in open(os.path.join(D, 'cle/CLE-1908.tsv'), encoding='utf-8'):
    if l.startswith('#'): continue
    c, v, p, k = l.rstrip('\n').split('\t'); key[c] = (v, p, k)
K = len(key)
def cov(vocab, both=True):
    return sum(1 for _, a, b in toks if a in vocab or (both and b in vocab)) / N
C = cov(key); CB = cov(key, both=False)
Ccode = sum(1 for _, a, b in toks if (a in key and 'plain' not in key[a][2]) or (b in key and 'plain' not in key[b][2])) / N
# witnesses
corpus = open(os.path.join(D, '../montcalm-1758/sources/lesfranpcais00kerarich.txt'), encoding='utf-8', errors='ignore').read()
types = sorted({norm(w) for w in corpus.split() if norm(w)})
rng = random.Random(1457)
W = [cov(set(rng.sample(types, min(K, len(types))))) for _ in range(200)]
best = max(W)
if C >= 0.85 and C >= best + 0.30: verdict = 'la clé de 1908 s applique'
elif C >= best + 0.30: verdict = 'même code, clé partielle (décodage descriptif)'
else: verdict = 'la clé de 1908 ne s applique pas à 1907'
# M2 LM
txt = ' '.join(norm(w) for w in corpus.split() if norm(w))
from collections import Counter
tri = Counter(txt[i:i+3] for i in range(len(txt)-2)); bi = Counter(txt[i:i+2] for i in range(len(txt)-1))
def lp(s):
    s = ' ' + s + ' '
    return sum(math.log((tri[s[i:i+3]] + 1) / (bi[s[i:i+2]] + 27)) for i in range(len(s)-2)) / max(1, len(s)-2)
def first(v): return v.split(' | ')[0].rsplit('×', 1)[0]
def decode(k):
    words = []
    for _, a, b in toks:
        w = a if a in k else (b if b in k else None)
        if w: words.append(norm(first(k[w][0]).replace(' ', '_')).replace('_', ' ') or '')
    return ' '.join(x for x in words if x)
real = lp(decode(key))
vals = [key[c] for c in key]; codes = list(key)
sh = []
for i in range(200):
    rng.shuffle(vals); sh.append(lp(decode(dict(zip(codes, vals)))))
rank = 1 + sum(1 for s in sh if s >= real)
res = dict(N=N, K=K, C_AouB=round(C, 4), C_Bseul=round(CB, 4), C_motscodes_non_identiques=round(Ccode, 4),
           temoins_max=round(best, 4), temoins_moy=round(sum(W)/200, 4), seuil=round(best + 0.30, 4), verdict=verdict,
           M2_logp_reel=round(real, 4), M2_max_melanges=round(max(sh), 4), M2_rang=f'{rank}/201')
print(json.dumps(res, ensure_ascii=False, indent=1))
json.dump(res, open(os.path.join(D, 'MESURE.json'), 'w'), ensure_ascii=False, indent=1)
# per-telegram descriptive decode
with open(os.path.join(D, 'DECODAGE-DESCRIPTIF.tsv'), 'w', encoding='utf-8') as o:
    o.write('#tel\tlecteurA\tlecteurB\tclair(s) 1908\tpages 1908\n')
    for (t, a0), (_, b0) in zip(A, B):
        a, b = norm(a0), norm(b0)
        w = a if a in key else (b if b in key else None)
        o.write(f"{t}\t{a0}\t{b0}\t{key[w][0] if w else '‹?›'}\t{key[w][1] if w else ''}\n")
