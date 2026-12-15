"""Rebuild the Carpi sign table from glossed sibling lines only (hard-EM alignment of signs to gloss letters).
Input: settled TSV (letter image line y grp signs gloss); only rows of the letters named are used.
A chunk = a glossed group plus the unglossed groups after it on the same line (up to the next glossed group);
its gloss letters (normalized as in build_lexicon.norm; [] brackets and ? dropped) are aligned to its sign tokens
by dynamic programming with costs: match -log P(letter|sign), sign unused NULL, letter unwritten SKIP,
one sign for a doubled letter DOUBLE extra. 12 rounds, add-0.5 smoothing.
Key rule (fixed before any test): a sign gets the letter it was matched with most often if that letter has at least
2 matches and at least 40% of the sign's matches; otherwise the sign has no value. One value per sign.
Codes pass through decode_test.COLLAPSE and tokens_pair (circle pairs -> OO) first.
usage: build_key_pair.py settled.tsv letters out_key.tsv out_counts.tsv"""
import csv, sys, math, re, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from tokens_pair import toks
from decode_test import COLLAPSE
NULL, SKIP, DOUBLE = 3.0, 3.0, 1.5
def norm(w):
    w = w.lower().replace('j', 'i').replace('v', 'u').replace('y', 'i').replace('k', 'c').replace('ae', 'e').replace('oe', 'e')
    return re.sub('[^a-z]', '', w)
src, letters, okey, ocnt = sys.argv[1], set(sys.argv[2].split(',')), sys.argv[3], sys.argv[4]
rows = [r for r in csv.DictReader(open(src, encoding='utf8'), delimiter='\t') if r['letter'] in letters]
lines = collections.OrderedDict()
for r in rows: lines.setdefault((r['letter'], r['image'], r['line']), []).append(r)
chunks = []
for k, rs in lines.items():
    cur = None
    for r in rs:
        g = (r.get('gloss') or '').strip()
        if g and g != '>':
            if cur and cur[0] and cur[1]: chunks.append(cur)
            gl = norm(re.sub(r'\[[^\]]*\]', '', g).replace('?', ''))
            cur = [toks(' '.join(COLLAPSE.get(t, t) for t in r['signs'].split())), gl, k]
        elif cur is not None:
            cur[0] = cur[0] + toks(' '.join(COLLAPSE.get(t, t) for t in r['signs'].split()))
    if cur and cur[0] and cur[1]: chunks.append(cur)
signs = sorted({t for c in chunks for t in c[0]}); LET = 'abcdefghilmnopqrstuxz'
P = {s: {l: 1.0 / len(LET) for l in LET} for s in signs}
def align(S, L):
    n, m = len(S), len(L); INF = 1e9
    D = [[INF] * (m + 1) for _ in range(n + 1)]; B = [[None] * (m + 1) for _ in range(n + 1)]; D[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            d = D[i][j]
            if d >= INF: continue
            if i < n and D[i + 1][j] > d + NULL: D[i + 1][j] = d + NULL; B[i + 1][j] = ('null', i, j)
            if j < m and D[i][j + 1] > d + SKIP: D[i][j + 1] = d + SKIP; B[i][j + 1] = ('skip', i, j)
            if i < n and j < m:
                c = d - math.log(P[S[i]].get(L[j], 1e-4))
                if D[i + 1][j + 1] > c: D[i + 1][j + 1] = c; B[i + 1][j + 1] = ('m', i, j)
            if i < n and j + 1 < m and L[j] == L[j + 1]:
                c = d - math.log(P[S[i]].get(L[j], 1e-4)) + DOUBLE
                if D[i + 1][j + 2] > c: D[i + 1][j + 2] = c; B[i + 1][j + 2] = ('m2', i, j)
    i, j, pairs = n, m, []
    while (i, j) != (0, 0):
        op, pi, pj = B[i][j]
        if op in ('m', 'm2'): pairs.append((S[pi], L[pj]))
        i, j = pi, pj
    return pairs, D[n][m]
for rnd in range(12):
    C = collections.defaultdict(collections.Counter); tot = 0
    for S, L, k in chunks:
        pairs, cost = align(S, L); tot += cost
        for s, l in pairs: C[s][l] += 1
    P = {s: {l: (C[s][l] + 0.5) / (sum(C[s].values()) + 0.5 * len(LET)) for l in LET} for s in signs}
key = {}
w = csv.writer(open(ocnt, 'w', encoding='utf8'), delimiter='\t'); w.writerow(['sign', 'n', 'counts'])
for s in signs:
    n = sum(C[s].values()); w.writerow([s, n, ' '.join('%s:%d' % x for x in C[s].most_common())])
    if n:
        l, c = C[s].most_common(1)[0]
        if c >= 2 and c / n >= 0.4: key[s] = l
w = csv.writer(open(okey, 'w', encoding='utf8'), delimiter='\t'); w.writerow(['sign', 'value'])
for s in sorted(key): w.writerow([s, key[s]])
print('chunks', len(chunks), 'signs', len(signs), 'keyed', len(key), 'cost', round(tot))
