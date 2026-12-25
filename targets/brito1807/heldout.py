"""Held-out test of the key: from the first two pages, tried on the third.

  python targets/brito1807/heldout.py

The program gets transcription.txt and contemporary.txt (the decipherment of the time) for the training part only. It starts from a flat table, lays
the two against each other forty times and gives each sign the letter it stands beside most often. It does not use key.tsv. The table is then applied to the part held
out and compared with the decipherment of that part. Small figures over a sign are treated as signs of their own.
Score: letters in the same order in both (longest common subsequence) divided by the longer length.
Pass mark, written before the first run: score at least 0.88, and at least 0.25 above the best of 1,000 tables with the values shuffled among the signs."""
import collections, math, pathlib, random, re, unicodedata

HERE = pathlib.Path(__file__).resolve().parent


def parts():
    """training: P1 and P2 with the clerk's text up to "levar o Despacho"; held out: P3 with the rest"""
    t = '\n'.join(l for l in (HERE / 'contemporary.txt').read_text(encoding='utf-8').splitlines() if l[:1] != '#')
    a, b = t.split('levar o Despacho', 1)
    return [(signs(['P1', 'P2']), norm(a + 'levar o Despacho'))], (signs(['P3']), norm(b))



def norm(s):
    return re.sub('[^a-z]', '', unicodedata.normalize('NFD', s.lower()))


def signs(prefixes):
    out = []
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#' and l.split('.')[0] in prefixes:
            for x in l.split(': ', 1)[1].split():
                s, _, fig = x.partition('^')
                out += [s] + (['^' + fig] if fig else [])
    return out


def align(S, T, C, band=45, gap=-4):
    lp = lambda s, c: math.log((C[s][c] + 2 / 26) / (sum(C[s].values()) + 2))
    n, m = len(S), len(T)
    D = [{} for _ in range(n + 1)]
    D[0][0] = (0, '')
    for i in range(n + 1):
        mid = int(i * m / n)
        for j in range(max(0, mid - band), min(m, mid + band) + 1):
            if i == j == 0:
                continue
            best = (-1e18, '')
            if i and j and j - 1 in D[i - 1]: best = max(best, (D[i - 1][j - 1][0] + lp(S[i - 1], T[j - 1]), 'd'))
            if i and j in D[i - 1]: best = max(best, (D[i - 1][j][0] + gap, 's'))
            if j and j - 1 in D[i]: best = max(best, (D[i][j - 1][0] + gap, 't'))
            if best[1]: D[i][j] = best
    i, j, out = n, m, []
    while i or j:
        op = D[i][j][1]
        if op == 'd': i -= 1; j -= 1; out.append((S[i], T[j]))
        elif op == 's': i -= 1; out.append((S[i], '-'))
        else: j -= 1
    return out


def build(pairs):
    C = collections.defaultdict(collections.Counter)
    for S, T in pairs:
        for i, s in enumerate(S):
            c = i * len(T) / len(S)
            for d in range(-12, 13):
                if 0 <= int(c) + d < len(T): C[s][T[int(c) + d]] += math.exp(-d * d / 40)
    for _ in range(40):
        N = collections.defaultdict(collections.Counter)
        for S, T in pairs:
            for s, c in align(S, T, C): N[s][c] += 1
        C = N
    return {s: c.most_common(1)[0][0] for s, c in C.items()}


def lcs(a, b):
    p = [0] * (len(b) + 1)
    for x in a:
        q = [0]
        for j, y in enumerate(b): q.append(p[j] + 1 if x == y else max(p[j + 1], q[j]))
        p = q
    return p[-1]


def decode(S, k):
    return ''.join(k.get(s, '?') for s in S).replace('-', '')


if __name__ == '__main__':
    train, (S, T) = parts()
    k = build(train)
    score = lambda k: lcs(decode(S, k), T) / max(len(decode(S, k)), len(T))
    s = score(k)
    random.seed(1)
    ks, vs, r = list(k), list(k.values()), []
    for _ in range(1000):
        random.shuffle(vs); r.append(score(dict(zip(ks, vs))))
    print('table from the training part: %d signs and figures; held out: %d signs and figures, of which %d not in the table' % (len(k), len(S), sum(x not in k for x in S)))
    print('held-out score %.3f; shuffled tables: mean %.3f, best %.3f; %s' % (s, sum(r) / 1000, max(r), 'PASS' if s >= .88 and s - max(r) >= .25 else 'FAIL'))
    print(decode(S, k))
