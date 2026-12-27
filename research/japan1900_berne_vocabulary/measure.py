"""Tests 1-3 of PROTOCOL-fr.md (SHA-256 25200d35...). Same logic as the frozen run; file paths are arguments.

python3 -I -B measure.py LIST TABLE G2 G3 G4 KEY_VALUES ENGLISH FRENCH LATIN
  LIST        list.tsv written by extract.py (rank, word, in_order)
  TABLE       George Lasry's ordered table, one "code_word value" per line (not published here)
  G2 G3 G4    one code word per line: other words of images 597/611; the 8 telegrams to Tientsin; bank code C
  KEY_VALUES  research/japan1900_nishi_values/key_values.tsv
  ENGLISH     /usr/share/dict/web2 ; FRENCH, LATIN: word lists, first token of each line
"""
import re, random, bisect, unicodedata, math, sys
LIST, TABLE, F2, F3, F4, KVF, EN, FR, LA = sys.argv[1:10]
def norm(w):
    w = unicodedata.normalize('NFKD', w).lower()
    return re.sub('[^a-z]', '', ''.join(c for c in w if not unicodedata.combining(c)))
rank = {}
for l in open(LIST):
    k, w, _ = l.split('\t'); rank.setdefault(w, int(k))
LW = set(rank); byl = {}
for w in LW: byl.setdefault(len(w), set()).add(w)
def near(w):
    for n in (len(w) - 1, len(w), len(w) + 1):
        for x in byl.get(n, ()):
            if n == len(w):
                if sum(a != b for a, b in zip(w, x)) == 1: return x
            else:
                a, b = (w, x) if len(w) < len(x) else (x, w)
                if any(a == b[:i] + b[i+1:] for i in range(len(b))): return x
    return None
T = [l.split(None, 1) for l in open(TABLE) if l.strip() and l[0] != '#']
G1 = list(dict.fromkeys(norm(a) for a, _ in T))
words = lambda f: list(dict.fromkeys(norm(l.strip()) for l in open(f) if l.strip()))
G2 = [w for w in words(F2) if w not in G1]; G3 = words(F3); G4 = words(F4)
def pres(G): return [w for w in G if w in LW]
print('=== Test 1: G1 = %d distinct code words' % len(G1))
k = len(pres(G1)); print('present, exact: %d / %d = %.1f %%' % (k, len(G1), 100 * k / len(G1)))
r = random.Random(1894); W1 = []
for _ in range(200):
    c = 0
    for w in G1:
        pos = [i for i, ch in enumerate(w) if ch in 'aeiou']
        if not pos: c += w in LW; continue
        i = r.choice(pos); x = w[:i] + r.choice([v for v in 'aeiou' if v != w[i]]) + w[i+1:]; c += x in LW
    W1.append(c)
def load(p, skip='#'):
    return [norm(l.split()[0]) for l in open(p, encoding='utf-8', errors='ignore') if l.strip() and not l.startswith(skip)]
srcs = [load(EN), load(FR), load(LA)]
idx = [{} for _ in srcs]
for d, s in zip(idx, srcs):
    for w in set(s):
        if 4 <= len(w) <= 10: d.setdefault(len(w), []).append(w)
for d in idx:
    for n in d: d[n].sort()
r = random.Random(1895); W2 = []
for _ in range(200):
    c = 0
    for j, w in enumerate(G1):
        d = idx[j % 3]; n = len(w)
        while n not in d: n -= 1
        c += r.choice(d[n]) in LW
    W2.append(c)
print('W1 one vowel changed: max %d, mean %.1f, >= true: %d/200' % (max(W1), sum(W1) / 200, sum(x >= k for x in W1)))
print('W2 real words: max %d, mean %.1f, >= true: %d/200' % (max(W2), sum(W2) / 200, sum(x >= k for x in W2)))
for nom, s in zip(('English', 'French', 'Latin'), srcs):
    x = [w for w in sorted(set(s)) if 5 <= len(w) <= 10]; random.Random(7).shuffle(x); x = x[:2000]
    print('   base rate %s (2000 words of 5-10 letters): %.1f %%' % (nom, 100 * sum(w in LW for w in x) / len(x)))
ok1 = k >= .6 * len(G1) and k > max(W1) and k > max(W2)
print('TEST 1:', 'PASS' if ok1 else 'FAIL')
abs1 = [w for w in G1 if w not in LW]
print('absent (exact): %d; within one letter: %d' % (len(abs1), sum(near(w) is not None for w in abs1)))
for nom, G in (('G2 other words of 597/611', G2), ('G3 telegrams to Tientsin', G3), ('G4 bank code C', G4)):
    p = pres(G); q = [w for w in G if w not in LW and near(w)]
    print('%s: %d / %d exact (%.0f %%), %d more within one letter' % (nom, len(p), len(G), 100 * len(p) / max(1, len(G)), len(q)))
if not ok1: raise SystemExit
print('=== Test 2')
E = sorted(set(srcs[0])); Ep = lambda w: bisect.bisect_left(E, norm(w))
seq2 = []
for a, v in ((norm(a), norm(v)) for a, v in T):
    if seq2 and seq2[-1][0] == a: continue
    seq2.append((a, v))
num = lambda w: sum((ord(c) - 96) * 27 ** -(i + 1) for i, c in enumerate(w[:8]))
trip = []
for (a, A), (b, B), (c, C) in zip(seq2, seq2[1:], seq2[2:]):
    if a in LW and b in LW and c in LW and A > B > C and rank[a] < rank[b] < rank[c]:
        trip.append(((rank[b] - rank[a]) / (rank[c] - rank[a]), (Ep(A) - Ep(B)) / max(1, Ep(A) - Ep(C)), (num(b) - num(a)) / (num(c) - num(a))))
def spear(x, y):
    rx = {v: i for i, v in enumerate(sorted(range(len(x)), key=lambda i: x[i]))}; ry = {v: i for i, v in enumerate(sorted(range(len(y)), key=lambda i: y[i]))}
    n = len(x); return 1 - 6 * sum((rx[i] - ry[i]) ** 2 for i in range(n)) / (n * (n * n - 1))
fb, fe, fa = zip(*trip); rho = spear(fb, fe); rha = spear(fa, fe)
r = random.Random(1896); P = []
for _ in range(200): y = list(fe); r.shuffle(y); P.append(spear(fb, y))
print('triplets %d; rho_berne %.3f; rho_alpha %.3f; permutations max %.3f, >= : %d/200' % (len(trip), rho, rha, max(P), sum(p >= rho for p in P)))
ok2 = rho > max(P) and rho > rha; print('TEST 2:', 'PASS' if ok2 else 'FAIL')
gaps = sorted(rank[b] - rank[a] for (a, _), (b, _) in zip(seq2, seq2[1:]) if a in LW and b in LW)
print('Berne rank gap between neighbouring code words: median %d, quartiles %d-%d, min %d' % (gaps[len(gaps) // 2], gaps[len(gaps) // 4], gaps[3 * len(gaps) // 4], gaps[0]))
if not ok2: raise SystemExit
print('=== Test 3')
KV = [l.rstrip('\n').split('\t') for l in open(KVF)][1:]
codes = sorted((a, v) for a, v in seq2 if a in LW); ck = [a for a, _ in codes]
win = n = 0; res = []; e_b = []; e_m = []
for row in KV:
    u, val = norm(row[0]), norm(row[2])
    if u not in LW: res.append((u, 'absent')); continue
    i = bisect.bisect_left(ck, u)
    if i == 0 or i >= len(ck): continue
    (a, A), (c, C) = codes[i - 1], codes[i]
    if not Ep(A) >= Ep(val) >= Ep(C) or rank[c] == rank[a]: res.append((u, 'outside gap')); continue
    f = (rank[u] - rank[a]) / (rank[c] - rank[a]); pred = Ep(A) - f * (Ep(A) - Ep(C)); mid = (Ep(A) + Ep(C)) / 2
    e1, e0 = abs(pred - Ep(val)), abs(mid - Ep(val)); n += 1; win += e1 < e0; e_b.append(e1); e_m.append(e0); res.append((u, '%.0f vs %.0f' % (e1, e0)))
p = sum(math.comb(n, j) for j in range(win, n + 1)) / 2 ** n if n else 1
med = lambda x: sorted(x)[len(x) // 2] if len(x) % 2 else sum(sorted(x)[len(x) // 2 - 1:len(x) // 2 + 1]) / 2
print('cases %d, Berne closer %d, sign test p %.4f; median error %.1f (Berne) vs %.1f (midpoint), in web2 entries' % (n, win, p, med(e_b), med(e_m))); print(res)
print('TEST 3:', 'PASS' if n and win >= .6 * n and p < .05 else 'FAIL')
