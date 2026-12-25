"""Offline cipher detector for newspaper OCR. find(text) -> [(score, kind, start, end)].
Kinds: L letter cipher, C Caesar/Atbash/reversed that reads as English, D digit groups, M mixed letter-digit groups. No network."""
import re, sys, glob, functools
from collections import Counter
sys.path.insert(0, 'C:/Users/dbour/cypher-hunt500b')
from lang import lm
M = lm.load('en-modern', order=4, spaces=False)
AZ = 'abcdefghijklmnopqrstuvwxyz'
P = dict(minl=13.0, z=1.0, eng=1.3, digits=5, dens=0.16, minm=10.0)   # set on the development pages by detect_test.py

@functools.lru_cache(1)
def words():
    c = Counter()
    for f in glob.glob('C:/Users/dbour/cypher-hunt500b/lang/corpora/en-*.txt'):
        c.update(re.findall('[a-z]+', open(f, encoding='utf8', errors='ignore').read(12_000_000).lower()))
    return c
@functools.lru_cache(1)
def fuzzy():
    s = set()
    for w, n in words().items():
        if n >= 60 and len(w) >= 4:
            s.add(w)
            for i in range(len(w)): s.add(w[:i] + w[i+1:])
    return s
@functools.lru_cache(200000)
def english(a):
    n = words()[a]
    if len(a) <= 3: return n >= 1500
    if n >= 8: return True
    F = fuzzy()
    if a in F or any(a[:i] + a[i+1:] in F for i in range(len(a))): return True
    if len(a) >= 6:
        for i in range(2, len(a) - 1):
            if words()[a[:i]] >= 400 and words()[a[i:]] >= 400: return True
    return False
TR = {f'shift{k}': str.maketrans(AZ, AZ[k:] + AZ[:k]) for k in range(1, 26)}; TR['atbash'] = str.maketrans(AZ, AZ[::-1])
def simple(s):
    base = M.per_char(s); best = max([(M.per_char(s.translate(t)), k) for k, t in TR.items()] + [(M.per_char(s[::-1]), 'reversed')])
    return best if best[0] > -2.45 and best[0] - base > 1.6 else None
def wordwise(T):
    """windows of 12 tokens in which 4 or more turn into common words under one and the same reversal, shift or Atbash; survives OCR slips"""
    A = [re.sub('[^A-Za-z]', '', w).lower() for w, _, _ in T]; hit = {}
    for i, a in enumerate(A):
        if len(a) < 3 or words()[a] >= 300: continue
        for k, b in [('reversed', a[::-1])] + [(k, a.translate(x)) for k, x in TR.items()]:
            if words()[b] >= 500 and b != a: hit.setdefault(k, []).append(i)
    for k, H in hit.items():
        j = 0
        while j < len(H):
            e = j
            while e + 1 < len(H) and H[e + 1] - H[max(j, e - 2)] <= 11: e += 1
            L = sum(len(A[x]) for x in H[j:e+1])
            if e - j >= 3 and L >= 15: yield 90 + L / 10, 'C:' + k, T[H[j]][1], T[H[e]][2]
            j = e + 1
def tokens(t):
    for m in re.finditer(r'\S+', t):
        for x in re.finditer(r"[A-Za-z0-9'’?*^~#$|\\/<>{}\[\]!&%@]+", m.group()): yield x.group(), m.start() + x.start(), m.start() + x.end()
FE = []
VOW = set('aeiouy')
def features(T, cls, i, e, L, best):
    seg = [(T[k][0], cls[k]) for k in range(i, e + 1)]; txt = ' '.join(w for w, _ in seg); n = len(seg)
    around = [k for k in list(range(max(0, i - 50), i)) + list(range(e + 1, min(len(T), e + 51)))]
    bg = sum(cls[k] in 'umy' for k in around) / max(1, len(around))                      # how bad the print around it is
    sym = sum(not c.isalnum() and not c.isspace() for c in txt) / len(txt)
    salad = sum(bool(re.search(r'[a-z][A-Z]', w)) for w, _ in seg) / n
    prop = sum(bool(re.fullmatch(r'[A-Z][a-z]+', w)) for w, _ in seg) / n
    run = r = 0
    for _, c in seg: r = r + 1 if c in 'us' else 0; run = max(run, r)
    return [min(len(L), 80) / 10, -M.per_char(L), bg, sym * 10, salad, prop, sum(c == 'e' for _, c in seg) / n, min(run, 12) / 4,
            abs(sum(c in VOW for c in L) / len(L) - 0.4) * 5, sum(c in 'jkqvwxz' for c in L) / len(L) * 10]
WT = [1.4541, 1.5499, -12.3988, -4.4164, -0.7527, -1.1527, -7.2847, -2.39, 2.3011, 1.6846, -11.5684]   # detect_fit.py
def find(t, P=P):
    T = list(tokens(t)); W = []; cls = []
    for w, a, b in T:
        al = re.sub('[^A-Za-z]', '', w).lower(); dg = sum(c.isdigit() for c in w); sy = sum(not c.isalnum() and c not in "'’" for c in w)
        if dg and not al: k, s = 'd', 0.0
        elif dg and al: k, s = 'm', 0.4 * len(al)
        elif not al: k, s = 'y', -1.0
        elif len(al) == 1: k, s = 's', 0.0
        elif english(al): k, s = 'e', -P['eng'] * len(al)
        else:
            k, s = 'u', float(min(len(al), 14)) - 3.0 * sy
            if re.fullmatch(r'[A-Z][a-z]+', w): s *= 0.6            # surnames and places
            if re.search(r'[a-z][A-Z]', w): s *= 0.3                # case salad is OCR, not cipher
        W.append(s); cls.append(k)
    out = []; i = 0; n = len(T)
    while i < n:                                                    # maximal positive stretches
        if W[i] <= 0: i += 1; continue
        cur = best = 0.0; j = i; e = i
        while j < n:
            cur += W[j]
            if cur > best: best, e = cur, j
            if cur <= 0 or best - cur > 9: break
            j += 1
        L = ''.join(re.sub('[^A-Za-z]', '', T[k][0]).lower() for k in range(i, e + 1) if cls[k] in 'usm')
        if len(L) >= 11:
            c = simple(L) if len(L) >= 18 else None
            if c: out.append((100 + 10 * c[0], 'C:' + c[1], T[i][1], T[e][2]))
            elif best >= P['minl']:
                f = features(T, cls, i, e, L, best); z = WT[-1] + sum(a * b for a, b in zip(WT, f))
                if z > P['z']: out.append((z, 'L', T[i][1], T[e][2])); FE.append(f)
        i = e + 1
    dig = [k in 'dm' for k in cls]; i = 0
    while i < n:                                                    # digit and mixed groups
        if not dig[i]: i += 1; continue
        j = i; e = i; gap = 0
        while j < n and gap < 2:
            if dig[j]: e = j; gap = 0
            else: gap += 1
            j += 1
        k = e - i + 1; nd = sum(dig[i:e+1]); lo, hi = max(0, i - 45), min(n, e + 46)
        around = [dig[x] for x in list(range(lo, i)) + list(range(e + 1, hi))]
        dens = sum(around) / max(1, len(around)); s = t[T[i][1]:T[e][2]]; money = len(re.findall(r'[$¢£%@/½¼¾]|\b\d+[ -]\d/\d', s))
        mixed = sum(cls[x] == 'm' for x in range(i, e + 1))
        if nd >= P['digits'] and dens < P['dens'] and money <= nd * 0.15:
            if mixed >= 3 and mixed >= 0.3 * nd: out.append((nd * 6 + mixed * 4, 'M', T[i][1], T[e][2]))
            elif mixed < 0.3 * nd: out.append((nd * 6, 'D', T[i][1], T[e][2]))
        i = e + 1
    out += wordwise(T)
    for m in re.finditer(r'\b(?=\w*\d\w*[A-Za-z]\w*\d|\w*[A-Za-z]\w*\d\w*[A-Za-z])\w{12,}\b', t):   # one long alphanumeric string
        out.append((60, 'M', m.start(), m.end()))
    return sorted(out, reverse=True)
