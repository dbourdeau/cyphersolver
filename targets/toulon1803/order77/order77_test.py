# By Team CIARA (written by Claude Opus 5.5, Anthropic), issue #4090, 26 Dec 2026, CC BY 4.0. Maintainers' change: the data files are read from the folder, not through the GitHub API.
# Tests the order inside columns of 77 in the toulon1803 key (Croiset 1803, item 34313).
# Data read from this folder; nothing saved. HIGH = key_item34313_stpetersburg.tsv tier HIGH;
# SURE / STAGE2 / CONFLICT / PROBABLE = key_additions_2026-12-24.tsv tiers.
import pathlib, re, collections, itertools, random, unicodedata, sys
def fetch(f):
    return (pathlib.Path(__file__).resolve().parent.parent / f).read_text(encoding='utf-8')
def parse_code(c):
    m = re.match(r'^(\d+)([~^"=+\-]?)(_?)$', c.strip())
    return (int(m.group(1)), m.group(2).replace('=', '-') or '_') if m else None
def norm(w):
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(ch for ch in w if not unicodedata.combining(ch))
    return re.sub(r"[^a-z]", '', w.replace('ij', 'y'))
V = []   # (n, mark, word, tier)
for l in fetch('key_item34313_stpetersburg.tsv').splitlines():
    if l.startswith('#') or not l.strip(): continue
    p = l.split('\t')
    if len(p) >= 4 and p[3].strip() == 'HIGH':
        pc = parse_code(p[0]); w = p[2].strip()
        if pc and w and not w.startswith('<'): V.append((pc[0], pc[1], w, 'HIGH'))
for l in fetch('key_additions_2026-12-24.tsv').splitlines():
    if l.startswith('#') or l.startswith('code_canonical') or not l.strip(): continue
    p = l.split('\t')
    if len(p) >= 3:
        pc = parse_code(p[0]); w = p[1].strip()
        if pc and w: V.append((pc[0], pc[1], w, p[2].strip()))
print('values by tier:', dict(collections.Counter(v[3] for v in V)))
def conc(vals, L, body=None):
    by = collections.defaultdict(list)
    for n, mk, w, t in vals:
        r = (n - 1) % L + 1
        if body is None or r <= body: by[(mk, (n - 1) // L)].append((r, norm(w)))
    c = d = 0
    for e in by.values():
        for (r1, w1), (r2, w2) in itertools.combinations(e, 2):
            if r1 == r2 or w1 == w2: continue
            if (r1 < r2) == (w1 < w2): c += 1
            else: d += 1
    return c, d
base = [v for v in V if v[3] in ('HIGH', 'SURE')]
print('\n1. Concordance of row order with the alphabet inside one column, HIGH + SURE, by column length L')
print('   (all rows | rows in the top 79% of the column, i.e. 61 of 77)')
res = {}
for L in range(60, 101):
    c, d = conc(base, L); cb, db = conc(base, L, body=int(L * 61 / 77))
    res[L] = (c / (c + d), cb / (cb + db), cb + db)
best = sorted(res, key=lambda L: -res[L][1])[:5]
for L in [60, 65, 70, 74, 75, 76, 77, 78, 79, 80, 84, 90, 100]:
    print(f'   L={L:3d}: all {res[L][0]:.3f} | top part {res[L][1]:.3f} ({res[L][2]} pairs)')
print('   five best L by the top-part figure:', ', '.join(f'{L} ({res[L][1]:.3f})' for L in best))
print('\n   by mark at L=77, top 61 rows:')
for mk in ['+', '~', '"', '^', '-', '_']:
    c, d = conc([v for v in base if v[1] == mk], 77, body=61); print(f'   {mk}: {c}/{c+d} = {c/(c+d):.3f}')

print('\n2. The cut between the ordered rows and the foot, at L=77 (HIGH + SURE): concordance for rows 1..cut')
print('   ' + '  '.join(f'{cut}:{(lambda c,d: c/(c+d))(*conc(base, 77, body=cut)):.3f}' for cut in (40, 50, 55, 58, 60, 61, 62, 63, 64, 66, 70, 77)))

print('\n3. Held-out test: bounds from HIGH only, tested on SURE values (rows 1-61 of a column of 77)')
H = collections.defaultdict(list)
for n, mk, w, t in V:
    if t == 'HIGH' and (n - 1) % 77 + 1 <= 61: H[(mk, (n - 1) // 77)].append(((n - 1) % 77 + 1, norm(w), w))
def bounds(mk, n):
    c, r = (n - 1) // 77, (n - 1) % 77 + 1
    up = [x for x in H.get((mk, c), []) if x[0] < r]; dn = [x for x in H.get((mk, c), []) if x[0] > r]
    lo = max(up)[1:] if up else None; hi = min(dn)[1:] if dn else None
    same = [x for x in H.get((mk, c), []) if x[0] == r]
    return lo, hi, same
tests = []
for n, mk, w, t in V:
    if t != 'SURE' or (n - 1) % 77 + 1 > 61: continue
    lo, hi, same = bounds(mk, n)
    if same or (lo is None and hi is None): continue
    tests.append((n, mk, w, lo, hi))
def score(items):
    two = hit2 = one = hit1 = 0
    for n, mk, w, lo, hi in items:
        x = norm(w)
        ok = (lo is None or lo[0] <= x) and (hi is None or x <= hi[0])
        if lo is not None and hi is not None: two += 1; hit2 += ok
        else: one += 1; hit1 += ok
    return hit2, two, hit1, one
h2, t2, h1, t1 = score(tests)
print(f'   SURE values with HIGH neighbours on both sides in their column: {h2}/{t2} fall between them ({h2/t2:.1%})')
print(f'   SURE values with a HIGH neighbour on one side only: {h1}/{t1} on the right side of it ({h1/t1:.1%})')
rng = random.Random(77); nulls2 = []; nulls1 = []
bymk = collections.defaultdict(list)
for i, it in enumerate(tests): bymk[it[1]].append(i)
for _ in range(2000):
    sh = list(tests)
    for mk, idx in bymk.items():
        ws = [tests[i][2] for i in idx]; rng.shuffle(ws)
        for i, w in zip(idx, ws): sh[i] = (tests[i][0], mk, w, tests[i][3], tests[i][4])
    a, b, c, d = score(sh); nulls2.append(a / b); nulls1.append(c / d)
print(f'   null (SURE words shuffled among the tested values of the same mark, 2,000 runs): both sides mean {sum(nulls2)/len(nulls2):.1%}, max {max(nulls2):.1%}; one side mean {sum(nulls1)/len(nulls1):.1%}, max {max(nulls1):.1%}')
misses = [(n, mk, w, lo, hi) for n, mk, w, lo, hi in tests if not ((lo is None or lo[0] <= norm(w)) and (hi is None or norm(w) <= hi[0]))]
print('   the misses: ' + '; '.join(f'{n}{"" if mk=="_" else mk} {w} (row {(n-1)%77+1}; above: {lo[1] if lo else "-"}, below: {hi[1] if hi else "-"})' for n, mk, w, lo, hi in misses))

print('\n4. Same row, other column of the same mark: is the word the same? (HIGH-HIGH and HIGH-SURE pairs, rows 1-61)')
allv = [v for v in V if v[3] in ('HIGH', 'SURE') and (v[0] - 1) % 77 + 1 <= 61]
byrow = collections.defaultdict(list)
for n, mk, w, t in allv: byrow[(mk, (n - 1) % 77 + 1)].append(((n - 1) // 77, norm(w)))
for maxd in (1, 2, 3, 4, 12):
    same = tot = 0
    for e in byrow.values():
        for (c1, w1), (c2, w2) in itertools.combinations(e, 2):
            if 0 < abs(c1 - c2) <= maxd: tot += 1; same += (w1 == w2 or w1[:4] == w2[:4])
    print(f'   columns at most {maxd} apart: {same}/{tot} pairs share the word or its first four letters ({same/max(1,tot):.1%})')

print('\n5. Unmarked series by section (L=77, rows 1-61): concordance')
for name, cols in (('cols 0-3 (v-z words)', range(0, 4)), ('cols 4-11 (names and titles)', range(4, 12)), ('col 12', range(12, 13))):
    c, d = conc([v for v in base if v[1] == '_' and (v[0] - 1) // 77 in cols], 77, body=61); print(f'   {name}: {c}/{c+d} = {c/max(1,c+d):.3f}')
c, d = conc([v for v in base if v[1] == '_' and 4 <= (v[0] - 1) // 77 <= 8 and (v[0] - 1) % 77 + 1 <= 33], 77, body=33)
print(f'   cols 4-8, rows 1-33 only (the place names): {c}/{c+d} = {c/max(1,c+d):.3f}')
print('\n6. What the rows hold: share of values that are words of at most four letters (HIGH + SURE)')
for lo, hi in ((1, 61), (62, 63), (64, 77)):
    e = [norm(v[2]) for v in base if lo <= (v[0] - 1) % 77 + 1 <= hi]
    print(f'   rows {lo}-{hi}: {sum(len(x) <= 4 for x in e)}/{len(e)} = {sum(len(x) <= 4 for x in e)/len(e):.1%}')
