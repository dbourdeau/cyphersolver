"""Control on pages never copied before (Wien 227, images 096 to 124). Usage: python3 -I -B epreuve4.py FRENCH_CORPUS.txt COPYDIR
2a the 1735 key against shuffled keys; 2b only the values added in 1735 shuffled; 2c only the new values shuffled; 2d the whole new key shuffled."""
import collections, csv, math, os, random, re, statistics, sys, unicodedata
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from copies import bare
from seq import pages, null
V = os.path.dirname(H) + '/verification/'
D = V


def norm(t):
    t = t.lower().replace('ſ', 's')
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z]+', '', t.replace('j', 'i').replace('y', 'i').replace('v', 'u').replace('w', 'u'))


def clean(v):
    if v.startswith('('):
        return ''
    return norm(re.sub(r'\(.*?\)', '', v).split('/')[0].strip().rstrip('?')) or None


def series(g):
    m = re.fullmatch(r'\d+', g)
    if not m:
        return g[0]
    for a in (49, 99, 1399, 2099, 3099):
        if int(g) <= a:
            return a
    return 5000


def rd(p):
    return list(csv.reader(open(p, encoding='utf-8'), delimiter='\t'))[1:]


def keyof(rows, i, j=None, bad=()):
    k = {}
    for r in rows:
        if len(r) > i and '@' not in r[0] and not re.search('[=_]$', r[0]) and (j is None or r[j] not in bad):
            v = clean(r[i])
            if v:
                k[r[0]] = v
    return k


K7 = keyof(rd(D + 'K7.tsv'), 1, 4, ('irrésolu',))
AD1 = {r[0]: norm(r[1]) for r in rd(D + 'additions.tsv') if r[2] == 'probable'}
K1 = keyof(rd(V + 'key.tsv'), 1)
K2 = keyof(rd(V + 'key-2.tsv'), 1)
AD2 = {r[0]: K2[r[0]] for r in rd(V + 'additions-2.tsv') if r[2] != 'A' and r[0] in K2 and K1.get(r[0]) != K2[r[0]]}
toks = []
for p, l in pages(sys.argv[2]).items():
    toks += [(a, norm(x) if a == 'T' else bare(x)) for a, x in l] + [('C', '|')]
corp = '^^^^' + norm(open(sys.argv[1], encoding='utf-8', errors='replace').read())
c, h = collections.Counter(), collections.Counter()
for i in range(4, len(corp)):
    c[corp[i-4:i+1]] += 1
    h[corp[i-4:i]] += 1


def score(k):
    tot = n = 0
    seg, has = '', False
    for a, x in toks:
        v = x if a == 'T' else '' if x != '|' and null(x) else k.get(x)
        if v is None:
            if has and len(seg) >= 4:
                s = '^^^^' + seg
                tot += sum(math.log((c[s[i-4:i+1]] + .05) / (h[s[i-4:i]] + 1.35)) for i in range(4, len(s)))
                n += len(seg)
            seg, has = '', False
        else:
            seg += v
            has |= a == 'C' and bool(v)
    return tot / max(n, 1), n


nums = [x for a, x in toks if a == 'C' and x != '|' and not null(x)]
occ = set(nums)
print('numbers', len(nums), 'distinct', len(occ), 'with a value: 1735 key', sum(x in K1 for x in nums), 'new key', sum(x in K2 for x in nums))


def test(name, fixed, moved, seed):
    s0, n = score({**fixed, **moved})
    by = collections.defaultdict(list)
    for g in moved:
        by[series(g)].append(g)
    rnd = random.Random(seed)
    ss = []
    for _ in range(2000):
        q = {}
        for l in by.values():
            vs = [moved[g] for g in l]
            rnd.shuffle(vs)
            q.update(zip(l, vs))
        ss.append(score({**fixed, **q})[0])
    print(f'{name}: places {sum(x in moved for x in nums)} values met {len(occ & set(moved))} of {len(moved)}; {s0:.4f} per letter ({n} letters); shuffled mean {statistics.mean(ss):.4f} best {max(ss):.4f}; rank {1 + sum(s >= s0 for s in ss)}/2001; z {(s0 - statistics.mean(ss)) / statistics.pstdev(ss):.2f}')


print(f'before the added values: K7 {score(K7)[0]:.4f}; 1735 key {score(K1)[0]:.4f}; new key {score(K2)[0]:.4f}')
test('2a 1735 key', {}, K1, 41)
test('2b values added in 1735', {k: v for k, v in K7.items() if k not in AD1}, AD1, 42)
test('2c new values of this reading', {k: v for k, v in K2.items() if k not in AD2}, AD2, 43)
test('2d whole new key', {}, K2, 44)
