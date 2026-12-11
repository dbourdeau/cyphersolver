"""mesure_B.py KEY RESERVE — mesure unique du PROTOCOLE-B (clé H2, lettres « Quem novit »)."""
import sys, gzip, json, pickle, random, unicodedata, os
R = __file__.rsplit('/', 2)[0]; ML = int(sys.argv[3]) if len(sys.argv) > 3 else 2; MC = int(sys.argv[4]) if len(sys.argv) > 4 else 2; sys.path.insert(0, R + '/scripts'); from lm_de import LM
def N(w):
    w = w.lower()
    for a, b in (('ä','a'),('ö','o'),('ü','u'),('ß','ss'),('c','d'),('v','u'),('w','u'),('j','i'),('y','i')): w = w.replace(a, b)
    return ''.join(ch for ch in unicodedata.normalize('NFD', w) if 'a' <= ch <= 'z')
key = {}
for l in open(sys.argv[1]):
    if l.startswith('#') or '=' not in l: continue
    s, v = l.strip().split('='); key[s] = N(v.split('/')[0])
lex = set()
d = json.load(gzip.open(R + '/../../_shared/cyphersolver/lang/lexicons/de.json.gz'))
lex |= {N(w) for w, c in d.items() if c >= MC and len(w) >= ML}
m, words = pickle.load(open(R + '/protocole/lm_de.pkl', 'rb')); lex |= {N(w) for w, c in words.items() if c >= MC and len(w) >= ML}
lex2 = {N(w) for w, c in d.items() if c >= MC and len(w) == 2}
lex |= {N(w) for l in open(R + '/protocole/GAZETTEER.txt') if not l.startswith('#') for w in l.split() if len(w) >= ML}
W = [t for l in open(sys.argv[2]) if not l.startswith('#') for t in l.split()[1:] if not t.startswith('[')]
def cov(s):
    if len(s) == 2 and s in lex2: return 2
    b = [0] * (len(s) + 1)
    for i in range(1, len(s) + 1):
        b[i] = b[i - 1]
        for L in range(ML, min(20, i) + 1):
            w = s[i - L:i]
            if '?' not in w and w in lex: b[i] = max(b[i], b[i - L] + L)
    return b[len(s)]
def dec(k): return [''.join(k.get(c, '?') for c in w) for w in W]
def car(k):
    ds = dec(k); tot = sum(len(x) for x in ds); return sum(cov(x) for x in ds) / tot
def wacc(k): ds = dec(k); return sum(x in lex for x in ds) / len(ds)
n = sum(len(w) for w in W); M = car(key)
rnd = random.Random(1626); syms = sorted(key); vals = [key[s] for s in syms]; T = []
for _ in range(200):
    v = vals[:]; rnd.shuffle(v); T.append(car(dict(zip(syms, v))))
mx = max(T); ok = M >= 0.85 and M >= mx + 0.30 and n >= 300
print('mots chiffrés', len(W), 'lettres', n, 'inconnus', sum(1 for w in W for c in w if c not in key))
print('car %.3f ; mots %.3f ; meilleur témoin %.3f ; moyenne témoins %.3f ; marge %.3f' % (M, wacc(key), mx, sum(T)/len(T), M - mx))
print('VERDICT', 'VALIDÉE' if ok else 'NON VALIDÉE')
print(' '.join(dec(key)))
