"""Validation tenue à l'écart (PROTOCOL.md) : clé gelée appliquée aux lignes B ; score trigrammes + couverture lexicale ;
200 témoins = valeurs de la clé permutées entre jetons (graine 1645)."""
import sys, re, math, random, unicodedata, collections
key_f, tr_f, corpus_f, lines = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
a, b = map(int, lines.split('-'))
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c))
    return s.replace('v', 'u').replace('j', 'i').replace('y', 'i').replace('ç','z')
K = {}
for l in open(key_f, encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    p = l.rstrip('\n').split('\t'); K[p[0]] = p[1]
toks = []
n = 0
for l in open(tr_f, encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    n += 1
    if a <= n <= b: toks += [t for t in l.split() if t not in (',', '✗', '[?]')]
txt = norm(open(corpus_f, encoding='utf-8', errors='replace').read())
txt = re.sub(r'[^a-zñ]+', ' ', txt)
words = collections.Counter(txt.split())
lex = {w for w, c in words.items() if c >= 3 and (len(w) >= 2 or w in ('a', 'e', 'o', 'i', 'u'))}
s = re.sub(' +', '', txt)
tri = collections.Counter(s[i:i+3] for i in range(len(s)-2)); bi = collections.Counter(s[i:i+2] for i in range(len(s)-1))
V = 27
def tscore(x):
    if len(x) < 3: return -99
    return sum(math.log((tri[x[i:i+3]]+0.1)/(bi[x[i:i+2]]+0.1*V)) for i in range(len(x)-2))/(len(x)-2)
def cover(x):
    best = [0]*(len(x)+1)
    for i in range(1, len(x)+1):
        best[i] = best[i-1]
        for j in range(max(0, i-14), i-1 if i>=2 else i):
            if x[j:i] in lex: best[i] = max(best[i], best[j]+(i-j))
        if x[i-1:i] in lex: best[i] = max(best[i], best[i-1]+1)
    return best[-1]/max(1, len(x))
def dec(Kx):
    return norm(''.join(Kx.get(t, '') for t in toks)).replace(' ', '')
real = dec(K); r = (tscore(real), cover(real))
rng = random.Random(1645); keys = list(K); W = []
classes = collections.defaultdict(list)
for k in keys: classes[1 if len(K[k]) == 1 else 2 if len(K[k]) <= 3 else 3].append(k)  # même classe (protocole)
for _ in range(200):
    Kx = {}
    for cls in classes.values():
        v = [K[k] for k in cls]; rng.shuffle(v); Kx.update(zip(cls, v))
    d = dec(Kx); W.append((tscore(d), cover(d)))
for i, name in enumerate(('trigrammes/car', 'couverture lexicale')):
    w = sorted(x[i] for x in W)
    print(f'{name}: réel {r[i]:.3f} | témoins médiane {w[100]:.3f} p99 {w[197]:.3f} max {w[-1]:.3f} -> {"OK" if r[i] > w[-1] else "ÉCHEC"}')
known = sum(1 for t in toks if t in K)
print(f'jetons B : {len(toks)} ; couverts par la clé : {known} ; clair B : {real}')
