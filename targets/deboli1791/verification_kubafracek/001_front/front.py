"""Despatch 001 (4 Jan 1791), groups 0-625, against its decipherment ZbPop 421 item 088. Run from targets/deboli1791:
python verification_kubafracek/001_front/front.py [--write]. Method, score and normalisation of verification_dudout_001 (Brice Dudout, PR #3642),
with his aligner align_dp.c written again in Python (numba). Protocol: PROTOCOL_001_front.md."""
import collections, os, random, re, statistics, sys
import numpy as np
from numba import njit
sys.path.insert(0, 'scripts')
from decode_019 import key_a, key_k4, key_new, PUNCT
D = 'verification_kubafracek/001_front/'
T = str.maketrans('ąćęłńóśźżyj', 'acelnoszzii')
nm = lambda s: re.sub('[^a-z]', '', s.lower().translate(T))
def clean(f):
    t = ''.join(re.sub(r'^L\d+: ', '', l) for l in open(f, encoding='utf8') if l[0] not in '#{' and l.strip())
    return nm(re.sub(r'\{[^}]*\}|\[[^\]]*\]', '', t))
def cipher(f=D + 'blind_transcription_001.txt'):
    return [(l.split()[0] + ' ' + l.split()[1], g) for l in open(f, encoding='utf8') if l[0] != '#' for g in l.split()[2:]]
def key_d():
    """D: letters of Dudout's alignment of groups 626-2201, rows with status key or framed, commonest per group."""
    c = collections.defaultdict(collections.Counter)
    for l in open('verification_dudout_001/align_001_k113-114.tsv', encoding='utf8'):
        f = l.rstrip('\n').split('\t')
        if l[0] != '#' and f[4] in ('key', 'framed') and f[2]: c[f[1]][f[2]] += 1
    return {g: x.most_common(1)[0][0] for g, x in c.items()}
def val(g, ks):
    g = g.replace('_u', '')
    if g in PUNCT or g == '1776': return 'P'
    for x in (g, re.sub('[a-z]$', '', g)):
        for k in ks:
            if x in k and nm(k[x]): return '=' + nm(k[x])
    return '?'
MX = 12
@njit(cache=False)
def dp(c, W, n, kind, L, free_end):
    m = len(c); I = 1e9
    d = np.full((n + 1, m + 1), I, np.float32); b = np.full((n + 1, m + 1), -1, np.int8); d[0, 0] = 0
    co = np.zeros(MX + 1, np.float32); r = np.zeros(64, np.int64)
    for i in range(n):
        for j in range(m + 1):
            x = d[i, j]
            if x >= 1e8: continue
            q = min(m - j, MX)
            if kind[i] == 0:
                for k in range(q + 1): co[k] = 0 if k == 0 else I
            elif kind[i] == 1:
                for k in range(q + 1): co[k] = 1.5 if k == 0 else 1 if k <= 8 else I
            else:
                l = L[i]
                for a in range(l + 1): r[a] = a
                co[0] = l
                for k in range(1, q + 1):
                    p = r[0]; r[0] = k
                    for a in range(1, l + 1):
                        t = r[a]; v = p + (W[i, a - 1] != c[j + k - 1])
                        v = min(v, r[a] + 1, r[a - 1] + 1); p = t; r[a] = v
                    co[k] = r[l]
            for k in range(q + 1):
                if x + co[k] < d[i + 1, j + k]: d[i + 1, j + k] = x + co[k]; b[i + 1, j + k] = k
    e = n
    if free_end:
        for i in range(n + 1):
            if d[i, m] < d[e, m]: e = i
    s = np.full(n, -1, np.int64); ln = np.zeros(n, np.int64); i = e; j = m
    while i > 0:
        k = b[i, j]; j -= k; i -= 1; s[i] = j; ln[i] = k
    return d[e, m], s, ln
def al(vs, c, free_end):
    n = len(vs); W = np.zeros((n, 40), np.uint8); L = np.zeros(n, np.int64); kind = np.zeros(n, np.int64)
    for i, v in enumerate(vs):
        if v == 'P': continue
        kind[i] = 1 if v == '?' else 2
        if v[0] == '=': w = v[1:].encode(); L[i] = len(w); W[i, :len(w)] = list(w)
    cost, s, l = dp(np.frombuffer(c.encode(), np.uint8), W, n, kind, L, free_end)
    return cost, list(zip(s.tolist(), l.tolist()))
def score(vs, sp, c):
    ok = t = 0
    for v, (s, l) in zip(vs, sp):
        if s < 0 or v[0] != '=': continue
        t += 1; ok += c[s:s + l] == v[1:]
    return ok, t, ok / max(1, t)
def test(name, ks, G, C, n=500, free=True):
    vs = [val(g, ks) for g in G]; _, sp = al(vs, C, free); r = score(vs, sp, C)
    end = max(i for i, (s, l) in enumerate(sp) if s >= 0)
    ty = {g: v for g, v in zip(G, vs) if v[0] == '='}; k = sorted(ty); rnd = random.Random(1088); sh = []
    for _ in range(n):
        v = [ty[x] for x in k]; rnd.shuffle(v); m = dict(zip(k, v)); w = [m.get(g, x) for g, x in zip(G, vs)]
        sh.append(score(w, al(w, C, free)[1], C)[2])
    print(f'{name}: {r[0]} of {r[1]} valued groups exact = {r[2]:.3f}; last group used {end}; {n} shuffles mean {statistics.mean(sh):.3f} best {max(sh):.3f}; '
          f'{"PASS" if r[2] >= .6 and r[2] >= max(sh) + .3 else "FAIL"}', flush=True)
    return vs, sp, end
if __name__ == '__main__':
    A, K, N, Dk = key_a(), key_k4(), key_new(), key_d()
    G = [g for _, g in cipher()]; C = clean(D + 'clear_088.txt')
    print(len(G), 'groups on the pages;', len(C), 'letters of clear text')
    test('F1 key A alone', (A,), G, C)
    test('F2 A + K4 + our 20 additions, as merged', (N, A, K), G, C)
    test('F3 values of groups 626-2201 alone', (Dk,), G, C)
