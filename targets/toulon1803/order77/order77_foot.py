# By Team CIARA (written by Claude Opus 5.5, Anthropic), issue #4090, 26 Dec 2026, CC BY 4.0. Maintainers' change: the data files are read from the folder, not through the GitHub API.
# The foot rows (62-77) of the columns of 77 in the toulon1803 key: listing and same-row tests.
# HIGH (key_item34313_stpetersburg.tsv) + SURE (key_additions_2026-12-24.tsv), read from this folder; nothing saved.
import pathlib, re, collections, itertools, random, unicodedata, sys
def fetch(f):
    return (pathlib.Path(__file__).resolve().parent.parent / f).read_text(encoding='utf-8')
def parse_code(c):
    m = re.match(r'^(\d+)([~^"=+\-]?)(_?)$', c.strip())
    return (int(m.group(1)), m.group(2).replace('=', '-') or '_') if m else None
def norm(w):
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(ch for ch in w if not unicodedata.combining(ch))
    return re.sub(r"[^a-z]", '', w.replace('ij', 'y'))
V = []
for l in fetch('key_item34313_stpetersburg.tsv').splitlines():
    if l.startswith('#') or not l.strip(): continue
    p = l.split('\t')
    if len(p) >= 4 and p[3].strip() == 'HIGH':
        pc = parse_code(p[0]); w = p[2].strip()
        if pc and w and not w.startswith('<'): V.append((pc[0], pc[1], w, 'H'))
for l in fetch('key_additions_2026-12-24.tsv').splitlines():
    if l.startswith('#') or l.startswith('code_canonical') or not l.strip(): continue
    p = l.split('\t')
    if len(p) >= 3 and p[2].strip() == 'SURE':
        pc = parse_code(p[0]); w = p[1].strip()
        if pc and w: V.append((pc[0], pc[1], w, 'S'))
FOOT = range(62, 78)
cell = collections.defaultdict(list)
for n, mk, w, t in V:
    r = (n - 1) % 77 + 1
    if r in FOOT: cell[(mk, r)].append(((n - 1) // 77, w + ('' if t == 'H' else '*')))
if 'grid' in sys.argv:
    for mk in ['+', '~', '"', '^', '-', '_']:
        print(f'=== mark {mk}')
        for r in FOOT:
            e = sorted(cell.get((mk, r), []))
            if e: print(f'  row {r}: ' + '  '.join(f'c{c}:{w}' for c, w in e))
    sys.exit()
fv = [(mk, (n - 1) % 77 + 1, (n - 1) // 77, norm(w)) for n, mk, w, t in V if (n - 1) % 77 + 1 in FOOT]
print(f'{len(fv)} foot values (rows 62-77)')
def rates(vals):
    s_same = s_tot = d_same = d_tot = x_same = x_tot = xd_same = xd_tot = 0
    for (m1, r1, c1, w1), (m2, r2, c2, w2) in itertools.combinations(vals, 2):
        eq = w1 == w2
        if m1 == m2 and c1 != c2:
            if r1 == r2: s_tot += 1; s_same += eq
            else: d_tot += 1; d_same += eq
        elif m1 != m2:
            if r1 == r2: x_tot += 1; x_same += eq
            else: xd_tot += 1; xd_same += eq
    return s_same, s_tot, d_same, d_tot, x_same, x_tot, xd_same, xd_tot
a = rates(fv)
print(f'same mark, other column: same row {a[0]}/{a[1]} = {a[0]/max(1,a[1]):.1%} share the word; different rows {a[2]}/{a[3]} = {a[2]/max(1,a[3]):.1%}')
print(f'different marks:         same row {a[4]}/{a[5]} = {a[4]/max(1,a[5]):.1%};                  different rows {a[6]}/{a[7]} = {a[6]/max(1,a[7]):.1%}')
# neighbouring columns only
def near(vals, maxd):
    s = t = 0
    for (m1, r1, c1, w1), (m2, r2, c2, w2) in itertools.combinations(vals, 2):
        if m1 == m2 and r1 == r2 and 0 < abs(c1 - c2) <= maxd: t += 1; s += w1 == w2
    return s, t
for d in (1, 2, 3):
    s, t = near(fv, d); print(f'same mark, same row, columns at most {d} apart: {s}/{t} = {s/max(1,t):.1%}')
# alphabetical order inside the foot of one column
by = collections.defaultdict(list)
for mk, r, c, w in fv: by[(mk, c)].append((r, w))
con = dis = 0
for e in by.values():
    for (r1, w1), (r2, w2) in itertools.combinations(e, 2):
        if r1 != r2 and w1 != w2: con += (r1 < r2) == (w1 < w2); dis += (r1 < r2) != (w1 < w2)
print(f'alphabetical order inside the foot of one column: {con}/{con+dis} = {con/max(1,con+dis):.1%}')
# shuffle null for the same-mark same-row rate: shuffle rows among foot values within each mark
rng = random.Random(64); null = []
bym = collections.defaultdict(list)
for i, v in enumerate(fv): bym[v[0]].append(i)
for _ in range(2000):
    sh = list(fv)
    for mk, idx in bym.items():
        rs = [fv[i][1] for i in idx]; rng.shuffle(rs)
        for i, r in zip(idx, rs): sh[i] = (fv[i][0], r, fv[i][2], fv[i][3])
    b = rates(sh); null.append(b[0] / max(1, b[1]))
print(f'null (rows shuffled among foot values of the same mark, 2,000 runs): same-mark same-row rate mean {sum(null)/len(null):.1%}, max {max(null):.1%}')
# row profile: for each foot row, the words across all marks and columns
prof = collections.defaultdict(collections.Counter)
for mk, r, c, w in fv: prof[r][w] += 1
print('row profile (all marks):')
for r in FOOT: print(f'  {r}: ' + ', '.join(f'{w} {k}' for w, k in prof[r].most_common(8)))
# two runs? alphabetical concordance inside sub-ranges of the foot, one column at a time
def conc_range(lo, hi, vals=fv):
    by = collections.defaultdict(list)
    for mk, r, c, w in vals:
        if lo <= r <= hi: by[(mk, c)].append((r, w))
    con = dis = 0
    for e in by.values():
        for (r1, w1), (r2, w2) in itertools.combinations(e, 2):
            if r1 != r2 and w1 != w2: con += (r1 < r2) == (w1 < w2); dis += (r1 < r2) != (w1 < w2)
    return con, dis
print('alphabetical order inside sub-ranges of the foot (one column at a time):')
for lo, hi in ((62, 77), (64, 77), (62, 70), (64, 70), (71, 77), (64, 69), (70, 77), (64, 71), (72, 77)):
    c, d = conc_range(lo, hi); print(f'  rows {lo}-{hi}: {c}/{c+d} = {c/max(1,c+d):.1%}')
# pairs that straddle row 70/71 (one row in 64-70, the other in 71-77): order?
by = collections.defaultdict(list)
for mk, r, c, w in fv: by[(mk, c)].append((r, w))
c2 = d2 = 0
for e in by.values():
    for (r1, w1), (r2, w2) in itertools.combinations(e, 2):
        if w1 == w2: continue
        if (64 <= r1 <= 70 and 71 <= r2 <= 77) or (64 <= r2 <= 70 and 71 <= r1 <= 77):
            c2 += (r1 < r2) == (w1 < w2); d2 += (r1 < r2) != (w1 < w2)
print(f'  pairs across the 70/71 line: {c2}/{c2+d2} = {c2/max(1,c2+d2):.1%}')
# null for the two-run figure: shuffle rows among foot values (64-77) within each mark, recompute the within-run concordance
rng2 = random.Random(71); nn = []
f2 = [v for v in fv if 64 <= v[1] <= 77]
bym2 = collections.defaultdict(list)
for i, v in enumerate(f2): bym2[v[0]].append(i)
def within_runs(vals):
    a, b = conc_range(64, 70, vals); c, d = conc_range(71, 77, vals); return (a + c) / max(1, a + b + c + d), a + b + c + d
obs, npairs = within_runs(f2)
for _ in range(2000):
    sh = list(f2)
    for mk, idx in bym2.items():
        rs = [f2[i][1] for i in idx]; rng2.shuffle(rs)
        for i, r in zip(idx, rs): sh[i] = (f2[i][0], r, f2[i][2], f2[i][3])
    nn.append(within_runs(sh)[0])
print(f'  within the two runs (64-70, 71-77) together: {obs:.1%} of {npairs} pairs; null (rows shuffled within mark, 2,000 runs) mean {sum(nn)/len(nn):.1%}, max {max(nn):.1%}, runs >= observed: {sum(x >= obs for x in nn)}')
# different marks: same row AND same column number?
s1 = t1 = s2 = t2 = 0
for (m1, r1, c1, w1), (m2, r2, c2, w2) in itertools.combinations(fv, 2):
    if m1 != m2 and r1 == r2:
        if c1 == c2: t1 += 1; s1 += w1 == w2
        else: t2 += 1; s2 += w1 == w2
print(f'different marks, same row: same column {s1}/{t1} = {s1/max(1,t1):.1%}; other column {s2}/{t2} = {s2/max(1,t2):.1%}')
