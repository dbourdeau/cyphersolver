"""Do the 36 values of the telegram fit one alphabetical table, and what do the 17 repeated numbers alone fix?
   python targets/sanluis1879/verification/table_test.py > targets/sanluis1879/verification/table_test.txt
The pattern was seen after the key was made. This measures how regular the key is; it is not a held-out test."""
import collections, itertools, pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import decode
K = decode.key(); C = collections.Counter(t for t, _ in decode.signs())
ROW = {t: r for r, ts in enumerate(('135', '246', '789')) for t in ts}
A = 'a b c d e f g h i j k l ll m n ñ o p q r s t u v x y z'.split(); RANK = {a: i for i, a in enumerate(A)}

def fits(k):
    """True when some single order of the units figure is alphabetical in all three rows, one letter to a cell."""
    cell = {}
    for x, v in k.items():
        if cell.setdefault((ROW[x[0]], x[1]), v) != v: return False
    before = collections.defaultdict(set)
    for r in range(3):
        row = sorted((RANK[v], u) for (q, u), v in cell.items() if q == r)
        if len({a for a, _ in row}) < len(row): return False
        for (_, a), (_, b) in itertools.combinations(row, 2): before[b].add(a)
    left = set('0123456789')
    while left:
        free = {u for u in left if not before[u] & left}
        if not free: return False
        left -= free
    return True

print('1. Any table. Values that fit one order of the units figure in three alphabetical rows:', '36 of 36' if fits(K) else 'no')
random.seed(1879); v = list(K.values()); n = 200000; hits = 0
for _ in range(n):
    random.shuffle(v); hits += fits(dict(zip(K, v)))
print(f'   the same letters dealt at random to the 36 numbers: {hits} of {n} fit')

print('2. The full table of key.tsv: rows a-j, k-r with ll and ñ, s-z in seven neighbouring columns.')
R1, R2, R3 = A[:10], A[10:20], A[20:]
rep = {x: y for x, y in K.items() if C[x] > 1}; once = [x for x in K if C[x] == 1]
need = {}
for x, y in rep.items():
    if ROW[x[0]] < 2: need[x[1]] = (R1, R2)[ROW[x[0]]].index(y)
free_u = [u for u in '0123456789' if u not in need]; free_c = [c for c in range(10) if c not in need.values()]
sols = []
for p in itertools.permutations(free_c):
    col = {**need, **dict(zip(free_u, p))}
    for off in range(4):
        if all(R3.index(y) + off == col[x[1]] for x, y in rep.items() if ROW[x[0]] == 2): sols.append((col, off))
print(f'   tables of this kind that agree with the {len(rep)} repeated numbers: {len(sols)}')
def val(col, off, x):
    r, c = ROW[x[0]], col[x[1]]
    return R1[c] if r == 0 else R2[c] if r == 1 else R3[c - off] if 0 <= c - off < 7 else '-'
for col, off in sols:
    order = ' '.join(sorted(col, key=col.get)); good = [x for x in once if val(col, off, x) == K[x]]
    print(f'   units order {order}, s in column {off + 1}: gives {len(good)} of {len(once)} numbers used once as read;', 'differs at ' + ', '.join(f'{x} {val(col, off, x)} (read {K[x]})' for x in once if x not in good) if len(good) < len(once) else 'all')
same = [x for x in once if all(val(c, o, x) == K[x] for c, o in sols)]
print(f'   fixed by the repeated numbers alone, whichever table: {len(same)} of {len(once)}: {" ".join(same)}')
