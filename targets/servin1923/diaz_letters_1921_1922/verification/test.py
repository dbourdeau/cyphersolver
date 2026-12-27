"""Letters-only test of PROTOCOL.md. usage: python3 -I -B test.py transcription.tsv key.tsv lexicon.txt"""
import sys, random, unicodedata

def norm(s):
    s = s.lower().replace('ñ', '\x00')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
    return ''.join(c for c in s.replace('\x00', 'ñ') if c.isalpha())

tr, kf, lf = sys.argv[1:4]
K = {}
for line in open(kf, encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    p = line.rstrip('\n').split('\t')
    K[p[0]] = p[1]
LEX = set()
for line in open(lf, encoding='utf-8'):
    w = norm(line.split('\t')[0])
    if len(w) >= 4:
        LEX.add(w)
MAXL = max(map(len, LEX))
runs = []
for line in open(tr, encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    p = line.rstrip('\n').split('\t')
    runs.append((p[0], p[1], p[2].split(), p[3] if len(p) > 3 else ''))
shelves = list(dict.fromkeys(r[0] for r in runs))

def is_letter(v):
    return len(v) == 1 or v in ('ch', 'll', 'rr')

def covered(s):
    n = len(s)
    best = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        b = best[i + 1]
        for l in range(4, min(MAXL, n - i) + 1):
            if l + best[i + l] > b and s[i:i + l] in LEX:
                b = l + best[i + l]
        best[i] = b
    return best[0]

def score(k, rs):
    c = t = 0
    for _, _, gr, _ in rs:
        seg = ''
        for x in gr + ['|']:
            v = k.get(x.rstrip('?')) if x != '|' else None
            if x != '|' and v is not None and is_letter(v):
                seg += v
                continue
            c += covered(seg)
            t += len(seg)
            seg = ''
            if x != '|' and v is None:
                t += 1
    return c / max(t, 1)

def coverage(rs):
    g = [x for _, _, gr, _ in rs for x in gr]
    return sum(x.rstrip('?') in K for x in g) / len(g), len(g)

def shuffled():
    r = random.Random(2712)
    lc = [c for c in K if is_letter(K[c])]
    A, B = [], []
    for _ in range(200):
        v = [K[c] for c in lc]
        r.shuffle(v)
        q = dict(K)
        q.update(zip(lc, v))
        A.append(q)
    for _ in range(200):
        v = list(K.values())
        r.shuffle(v)
        B.append(dict(zip(K, v)))
    return A, B

A, B = shuffled()
for sm in shelves + ['pooled']:
    rs = [r for r in runs if sm == 'pooled' or r[0] == sm]
    cov, n = coverage(rs)
    s = score(K, rs)
    a = max(score(q, rs) for q in A)
    b = max(score(q, rs) for q in B)
    ok = cov >= .9 and s >= .5 and s >= a + .2 and s >= b + .2
    verdict = 'PASS' if ok else 'fail'
    if sm != 'pooled' and n < 40:
        verdict = 'under 40 groups (cannot pass alone; would %s)' % ('pass' if ok else 'fail')
    print(f'{sm}\tgroups {n}\tvalued {cov:.3f}\tscore {s:.3f}\tbestA {a:.3f}\tbestB {b:.3f}\t{verdict}')

# independent check against the typed clear of 7.667.1
tot = good = 0
print('\n# 7.667.1 check')
for sh, run, gr, clear in runs:
    if not clear:
        continue
    c = norm(clear.replace('(part)', ''))
    vals = [K.get(x.rstrip('?'), '#') for x in gr]
    n, m = len(vals), len(c)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    bk = {}
    for i in range(n, -1, -1):
        for j in range(m, -1, -1):
            opts = []
            if i < n and c.startswith(vals[i], j):
                opts.append((1 + D[i + 1][j + len(vals[i])], 'm'))
            if i < n and j < m:
                opts.append((D[i + 1][j + 1], 's'))
            if i < n:
                opts.append((D[i + 1][j], 'g'))
            if j < m:
                opts.append((D[i][j + 1], 'c'))
            if opts:
                D[i][j], bk[i, j] = max(opts, key=lambda o: o[0])
    i = j = 0
    bad = []
    while (i, j) in bk:
        op = bk[i, j]
        if op == 'm':
            good += 1
            j += len(vals[i])
            i += 1
        elif op == 's':
            bad.append(f'{gr[i]}={vals[i]}!{c[j]}')
            i += 1
            j += 1
        elif op == 'g':
            bad.append(f'{gr[i]}={vals[i]}!-')
            i += 1
        else:
            j += 1
    tot += n
    print(run, ''.join(vals), '|', clear, '|', ' '.join(bad))
print(f'agree {good}/{tot} = {good / tot:.3f}')

print('\n# decode')
for sh, run, gr, _ in runs:
    print(sh, run, ' '.join(K.get(x.rstrip('?'), '<' + x + '>') for x in gr))
