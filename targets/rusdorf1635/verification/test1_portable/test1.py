"""Test 1 of the protocol (letters, frozen key, blind copy A), in a form that runs outside the author's machine.
Usage: python test1.py            (needs only the standard library; about a second)
The hashed script (frozen/GEL-3.sha256, 97ac5e80...) reads two private corpora by absolute path. Here the same letter
counts are read from fr_la_counts.json.gz. Key, copies, scoring, seed and number of permutations are unchanged.
To rebuild the counts: python test1.py --build FRENCH.txt LATIN.txt
"""
import collections, gzip, json, math, pathlib, random, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent; F = H.parent / 'frozen'; M = H / 'fr_la_counts.json.gz'
AL = 'abcdefghilmnopqrstuxyz'

def norm(t):
    i = t.find('*** START'); t = t[i:t.find('*** END')] if i >= 0 else t
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if not unicodedata.combining(c))
    t = t.replace('j', 'i').replace('v', 'u').replace('\u00df', 'ss')
    return re.sub('[^' + AL + ']+', ' ', t)

if sys.argv[1:2] == ['--build']:
    t = norm(' '.join(open(f, encoding='utf-8', errors='replace').read() for f in sys.argv[2:])).replace(' ', '')
    c = [dict(sorted(collections.Counter(t[i:i + n] for i in range(len(t) - n + 1)).items())) for n in range(1, 5)]
    with open(M, 'wb') as raw, gzip.GzipFile(fileobj=raw, mode='wb', mtime=0, filename='') as g:
        g.write(json.dumps(dict(N=len(t), counts=c), separators=(',', ':')).encode())
    sys.exit()

class LM:
    """Letters, order 4, no spaces; each order smoothed with 5 units of the one below."""
    def __init__(s):
        d = json.loads(gzip.decompress(M.read_bytes())); s.N = d['N']; s.m = {}
        s.c = [collections.Counter(x) for x in d['counts']]
    def p(s, h, x):
        if (h, x) in s.m: return s.m[h, x]
        q = (s.c[0][x] + 1) / (s.N + len(AL))
        for n in range(1, len(h) + 1):
            g = h[-n:]; q = (s.c[n][g + x] + 5 * q) / (s.c[n - 1][g] + 5)
        s.m[h, x] = math.log10(q); return s.m[h, x]
    def sc(s, w):  # list of letters or None; None cuts the run
        t = 0; h = ''; k = 0
        for x in w:
            if x is None: h = ''; continue
            t += s.p(h, x); k += 1; h = (h + x)[-3:]
        return t, k

lm = LM()
def groups(f): return [[int(x) for x in m.split('.') if x] for m in re.findall(r'\{([\d.]+)\}', open(F / f, encoding='utf-8').read())]
GA, GB = groups('copie-A.txt'), groups('copie-B.txt')
print('groups the same in both copies', sum(a == b for a, b in zip(GA, GB)), '/', len(GA), len(GB))
key = {}
for l in open(F / 'cle-lettres.tsv', encoding='utf-8'):
    if l[0] != '#': a, b, c = l.rstrip().split('\t'); key[int(a)] = b
S = [g for g in GA if g[0] < 100]
# a null (-) does not cut the run; a number outside the key does; k is scored as c (the model has no k)
def dec(k): return [[(k.get(x) or None) for x in g if k.get(x) != '-'] for g in S]
def score(k):
    t = n = 0
    for w in dec(k):
        a, b = lm.sc([('c' if c == 'k' else c) for c in w]); t += a; n += b
    return t / n, n
real, n = score(key); nums = [x for x in key if key[x] != '-']; vals = [key[x] for x in nums]
bl = []
for x in nums:
    if not bl or key[bl[-1][-1]] != key[x] or x - bl[-1][-1] > 1: bl.append([])
    bl[-1].append(x)
rd = random.Random(20261223); a = []; b = []
for _ in range(5000):
    v = vals[:]; rd.shuffle(v); a.append(score({**key, **dict(zip(nums, v))})[0])
    L = [key[q[0]] for q in bl]; rd.shuffle(L); b.append(score({**key, **{x: l for q, l in zip(bl, L) for x in q}})[0])
r = dict(lettres=n, score=round(real, 3), A_max=round(max(a), 3), A_moy=round(sum(a) / 5000, 3), A_ge=sum(x >= real for x in a),
         B_max=round(max(b), 3), B_moy=round(sum(b) / 5000, 3), B_ge=sum(x >= real for x in b))
r['REUSSI'] = n >= 40 and r['A_ge'] <= 5 and r['B_ge'] <= 5
print(json.dumps(r, indent=1))
same = r == json.load(open(F / 'resultat-test1.json', encoding='utf-8'))
print('same as frozen/resultat-test1.json:', same); sys.exit(not same)
