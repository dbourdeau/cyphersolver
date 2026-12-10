"""mesure_B.py KEY HELDOUT [MINLEN MINCOUNT] -- the single held-out measurement of PROTOCOLE-B (key H2, "Quem novit").

Port of mesure_B.frozen.py (SHA-256 3f6ad892...). Same logic, same seed, same normalisation; the only change is that the
Merian word list is read from merian_1655_words.tsv (plain text) instead of the pickled lm_de.pkl, and the lexicon is
the repository's lang/lexicons/de.json.gz (byte-identical to the frozen copy, SHA-256 2f4b4152...).
Run from anywhere: python3 mesure_B.py KEY-H2.txt reserveB_466_L01-17.txt 3 5
Optional: CS_LEXICON=<path to de.json.gz> to override the lexicon location. Standard library only.
"""
import sys, gzip, json, random, unicodedata, os
R = os.path.dirname(os.path.abspath(__file__))
ML = int(sys.argv[3]) if len(sys.argv) > 3 else 2; MC = int(sys.argv[4]) if len(sys.argv) > 4 else 2
LEXICON = os.environ.get('CS_LEXICON', os.path.join(R, '..', '..', '..', 'lang', 'lexicons', 'de.json.gz'))
def N(w):
    w = w.lower()
    for a, b in (('ä','a'),('ö','o'),('ü','u'),('ß','ss'),('c','d'),('v','u'),('w','u'),('j','i'),('y','i')): w = w.replace(a, b)
    return ''.join(ch for ch in unicodedata.normalize('NFD', w) if 'a' <= ch <= 'z')
key = {}
for l in open(sys.argv[1], encoding='utf-8'):
    if l.startswith('#') or '=' not in l: continue
    s, v = l.strip().split('='); key[s] = N(v.split('/')[0])
lex = set()
d = json.load(gzip.open(LEXICON))
lex |= {N(w) for w, c in d.items() if c >= MC and len(w) >= ML}
words = {}
for l in open(os.path.join(R, 'merian_1655_words.tsv'), encoding='utf-8'):
    if l.startswith('#'): continue
    w, c = l.rstrip('\n').split('\t'); words[w] = int(c)
lex |= {N(w) for w, c in words.items() if c >= MC and len(w) >= ML}
lex2 = {N(w) for w, c in d.items() if c >= MC and len(w) == 2}
lex |= {N(w) for l in open(os.path.join(R, 'GAZETTEER.txt'), encoding='utf-8') if not l.startswith('#') for w in l.split() if len(w) >= ML}
W = [t for l in open(sys.argv[2], encoding='utf-8') if not l.startswith('#') for t in l.split()[1:] if not t.startswith('[')]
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
print('cipher words', len(W), 'letters', n, 'unknown signs', sum(1 for w in W for c in w if c not in key))
print('char coverage %.3f ; words %.3f ; best control %.3f ; mean control %.3f ; margin %.3f' % (M, wacc(key), mx, sum(T)/len(T), M - mx))
print('VERDICT', 'PASSED' if ok else 'NOT PASSED')
print(' '.join(dec(key)))
