#!/usr/bin/env python3
# Corrected aligner, written AFTER the runs of align.py (PROTOCOL-AMENDMENT.md). Run: python3 -I -B align2.py
import re, math, random, unicodedata, collections

W = 14; BAND = 350; PASSES = 25; ALPHA = 1.0; SEEDW = 5.0

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if 'a' <= c <= 'z')

C = norm(' '.join(l for l in open('clear.txt', encoding='utf-8') if not l.startswith('#')))
L = len(C)
G = []; PAGE = []
for l in open('cipher.txt', encoding='utf-8'):
    if not l.strip() or l.startswith('#'): continue
    p = l.split()
    for t in p[1:]:
        G.append(t.rstrip('?')); PAGE.append(p[0].split('-')[0])
K7 = {}
for l in open('../../vienna_contribution/march/key.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if p[0] != 'code': K7[p[0]] = norm(p[1].split('|')[-1])

def chain(preds, lo, hi):
    """preds: list of (value, expected position). Max total letters of an ordered, non overlapping chain."""
    win = int(0.04 * L)
    front = [(0, 0, 0, frozenset())]  # (end, score, count, values), Pareto on end/score
    for v, x in preds:
        cands = []
        a = max(lo, int(x) - win); b = min(hi, int(x) + win)
        j = C.find(v, a)
        while j != -1 and j <= b:
            best = None
            for f in front:
                if f[0] <= j and (best is None or f[1] > best[1]): best = f
            if best: cands.append((j + len(v), best[1] + len(v), best[2] + 1, best[3] | {v}))
            j = C.find(v, j + 1)
        if cands:
            front = sorted(front + cands, key=lambda f: (f[0], -f[1]))
            out = []; top = -1
            for f in front:
                if f[1] > top: out.append(f); top = f[1]
            front = out
    f = max(front, key=lambda f: f[1])
    return f[1], f[2], len(f[3])

def controls(key, idx, pos, lo, hi, n=1000):
    R = random.Random(1806); codes = sorted(key); vals = [key[c] for c in codes]; out = []
    for _ in range(n):
        R.shuffle(vals); T = dict(zip(codes, vals))
        out.append(chain([(T[G[i]], pos(i)) for i in idx if G[i] in T], lo, hi)[0])
    return out

freq = collections.Counter(C)
LEN = [0.04, 0.05, 0.16, 0.14, 0.14, 0.12, 0.10, 0.08, 0.06, 0.04, 0.03, 0.015, 0.01, 0.008, 0.007]
def p0(s):
    p = LEN[len(s)]
    for c in s: p *= freq[c] / L
    return p

def u(s):
    p = 1.0
    for c in s: p *= freq[c] / L
    return p

def align(groups, ntot, end_free):
    """Soft EM over monotone segmentations. Returns (segments, end)."""
    n = len(groups); rate = L / ntot
    rng = []
    for i in range(n + 1):
        d = i * rate
        lo = max(0, int(d) - BAND); hi = min(L, int(d) + BAND)
        if i == 0: lo = hi = 0
        if i == n and not end_free: lo = hi = L
        rng.append((lo, hi))
    counts = collections.defaultdict(lambda: collections.defaultdict(float))
    for c, v in K7.items():
        if len(v) <= W: counts[c][v] += SEEDW
    tot = {c: sum(d.values()) for c, d in counts.items()}
    cache = {}
    def p0c(s):
        r = cache.get(s)
        if r is None: r = cache[s] = p0(s)
        return r
    def emit(c, s):
        d = counts.get(c)
        k = d.get(s, 0.0) if d else 0.0
        return (k / u(s) + ALPHA * LEN[len(s)]) / (tot.get(c, 0.0) + ALPHA)
    for it in range(PASSES):
        fwd = [{0: 1.0}]
        for i in range(n):
            c = groups[i]; lo, hi = rng[i + 1]; row = {}
            for j, a in fwd[i].items():
                for k in range(W + 1):
                    e = j + k
                    if lo <= e <= hi:
                        row[e] = row.get(e, 0.0) + a * emit(c, C[j:e])
            m = max(row.values()); assert m > 0; fwd.append({e: v / m for e, v in row.items()})
        bwd = [None] * (n + 1)
        bwd[n] = {e: 1.0 for e in fwd[n]}
        new = collections.defaultdict(lambda: collections.defaultdict(float))
        for i in range(n - 1, -1, -1):
            c = groups[i]; row = {}; trans = []
            for j, a in fwd[i].items():
                t = 0.0
                for k in range(W + 1):
                    b = bwd[i + 1].get(j + k)
                    if b:
                        s = C[j:j + k]; x = emit(c, s) * b; t += x
                        trans.append((s, a * x))
                if t: row[j] = t
            z = sum(x for _, x in trans); assert z > 0
            for s, x in trans: new[c][s] += x / z
            m = max(row.values()); bwd[i] = {j: v / m for j, v in row.items()}
        for c, v in K7.items():
            if it < PASSES // 2 and c in new and len(v) <= W: new[c][v] += SEEDW * (1 - 2 * it / PASSES)
        counts = new; tot = {c: sum(d.values()) for c, d in counts.items()}
    V = [{0: (0.0, None)}]
    for i in range(n):
        c = groups[i]; lo, hi = rng[i + 1]; row = {}
        for j, (a, _) in V[i].items():
            for k in range(W + 1):
                e = j + k
                if lo <= e <= hi:
                    x = a + math.log(emit(c, C[j:e]) + 1e-300)
                    if e not in row or x > row[e][0]: row[e] = (x, j)
        V.append(row)
    end = max(V[n], key=lambda e: V[n][e][0]) if end_free else L
    segs = []; e = end
    for i in range(n, 0, -1):
        j = V[i][e][1]; segs.append(C[j:e]); e = j
    return segs[::-1], end

def table(groups, segs):
    occ = collections.defaultdict(list)
    for c, s in zip(groups, segs): occ[c].append(s)
    T = {}
    for c, l in occ.items():
        v, k = collections.Counter(l).most_common(1)[0]
        sure = bool(v) and k >= 2 and 3 * k >= 2 * len(l)
        T[c] = (v, k, len(l), sure)
    return T

def write(name, T):
    with open(name, 'w', encoding='utf-8') as f:
        f.write('code\tvalue\tagree\toccurrences\tstatus\n')
        for c in sorted(T, key=lambda c: (int(re.match(r'\d+', c)[0]), c)):
            v, k, n, sure = T[c]
            f.write(f'{c}\t{v}\t{k}\t{n}\t{"sure" if sure else "probable"}\n')

def tableR(groups, segs):
    return table(groups, segs)

def main():
    N = len(G)
    print('groups', N, 'clear letters', L, 'letters per group %.2f' % (L / N))
    # test 1
    pos = lambda i: i * L / N
    idx = range(N)
    preds = [(K7[G[i]], pos(i)) for i in idx if G[i] in K7]
    sc, m, d = chain(preds, 0, L)
    ctl = controls(K7, idx, pos, 0, L)
    ok = len(preds) >= 8 and m >= 5 and d >= 4 and sc > max(ctl)
    print('TEST1 predictions', len(preds), 'matches', m, 'distinct', d, 'letters', sc,
          '| controls mean %.1f max %d' % (sum(ctl) / len(ctl), max(ctl)), '|', 'PASS' if ok else 'not passed', flush=True)
    # test 2 (same split as the protocol, post hoc because of the earlier runs) and test 3 (545R held out)
    global C
    for name, tr, ho, rev in (("TEST2 held out 547L+549R", ("545R","546L","546R"), ("547L","549R"), False),
                              ("TEST3 held out 545R", ("546L","546R","547L","549R"), ("545R",), True)):
        itr = [i for i in range(N) if PAGE[i] in tr]; iho = [i for i in range(N) if PAGE[i] in ho]
        g = [G[i] for i in itr]
        if rev:  # free start: align the reversed groups on the reversed text
            C = C[::-1]; k0 = dict(K7)
            for c in K7: K7[c] = K7[c][::-1]
            segs, E = align(g[::-1], N, True)
            C = C[::-1]; K7.update(k0)
            segs = [x[::-1] for x in segs[::-1]]; a, b = 0, L - E
        else:
            segs, E = align(g, N, True); a, b = E, L
        T = table(g, segs); S = {c: v[0] for c, v in T.items() if v[3]}
        write("table-train-%s.tsv" % ("545held" if rev else "547held"), T)
        at = {i: k for k, i in enumerate(iho)}
        pos = lambda i: a + at[i] * (b - a) / len(iho)
        preds = [(S[G[i]], pos(i)) for i in iho if G[i] in S]
        sc, m, d = chain(preds, a, b); ctl = controls(S, iho, pos, a, b)
        ok = len(preds) >= 30 and 2 * m >= len(preds) and sc > max(ctl)
        print("training groups", len(itr), "clear range of held out", a, b, "sure codes", len(S))
        print(name, len(iho), "predictions", len(preds), "matches", m, "distinct", d, "letters", sc,
              "| controls mean %.1f max %d" % (sum(ctl) / len(ctl), max(ctl)), "|", "PASS" if ok else "not passed", flush=True)
    # extension, untested
    segs, _ = align(G, N, False)
    T = table(G, segs)
    write('table-all.tsv', T)
    S = {c: v[0] for c, v in T.items() if v[3]}
    both = [c for c in S if c in K7]
    print('ALL sure codes', len(S), 'probable', len(T) - len(S), 'groups with a sure value %d of %d' % (sum(g in S for g in G), N))
    print('codes sure here and in the 1807 table', len(both), 'same value', sum(S[c] == K7[c] for c in both))
    with open('segmentation.tsv', 'w', encoding='utf-8') as f:
        for i in range(N): f.write(f'{i+1}\t{PAGE[i]}\t{G[i]}\t{segs[i]}\n')

main()
