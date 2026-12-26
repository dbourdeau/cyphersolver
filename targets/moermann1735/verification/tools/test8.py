"""Test 8: values taken from the words above the numbers (additions-9.tsv), tried on pages without such words. Only these values are shuffled, inside each series.
Usage: python3 -I -B test8.py FRENCH_CORPUS.txt key.tsv additions-9.tsv COPY.txt..."""
import collections, csv, math, random, re, statistics, sys, unicodedata


def norm(t):
    t = t.lower().replace('ſ', 's')
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z]+', '', t.replace('j', 'i').replace('y', 'i').replace('v', 'u').replace('w', 'u'))


def series(g):
    if not g[0].isdigit():
        return 'names'
    for a in (49, 99, 1399, 2099, 3099):
        if int(re.match(r'\d+', g)[0]) <= a:
            return a
    return 5000


rows = lambda p: list(csv.reader(open(p, encoding='utf-8'), delimiter='\t'))[1:]
base = {}
for r in rows(sys.argv[2]):
    v = '' if r[1].startswith('(null') else norm(re.sub(r'\(.*?\)', '', r[1]).split('/')[0].strip().rstrip('?')) or None
    if v is not None:
        base[r[0]] = v
add = {r[0]: norm(r[1]) for r in rows(sys.argv[3])}


def entry(g, k):
    m = re.fullmatch(r'([A-Za-z]?\d+)(?:([=_])(\d))?', g)
    if not m:
        return None
    n, s, c = m.groups()
    return g if g in k else n + s if s and n + s in k else n if n in k else None


def value(g, k):
    e = entry(g, k)
    if e is None:
        return '' if g == 'Q' else None
    m = re.fullmatch(r'[A-Za-z]?\d+=(\d)', g)
    return k[e][int(m[1]):] if m and e != g and not e.endswith('=') else k[e]


toks = []
for p in sys.argv[4:]:
    t = ''.join(l for l in open(p, encoding='utf-8') if not l.startswith('#'))
    t = re.sub(r'\[:\*.*?:\]', ' | ', t, flags=re.S)
    t = re.sub(r'\[x:[^\]]*\]|\[x\]', ' ', t).replace('[ins:', ' ').replace(']', ' ')
    t = re.sub(r'\b([Jb])\.\s+(?=\d)', r'\1.', t)
    for m in re.finditer(r'«([^»]*)»|(\S+)', t):
        toks.append(('T', norm(m[1])) if m[1] is not None else ('C', m[2].replace('.', '')))
    toks.append(('C', '|'))
corp = '^^^^' + norm(open(sys.argv[1], encoding='utf-8', errors='replace').read())
c, h = collections.Counter(), collections.Counter()
for i in range(4, len(corp)):
    c[corp[i-4:i+1]] += 1
    h[corp[i-4:i]] += 1


def score(k):
    tot = n = 0
    seg, has = '', False
    for a, x in toks:
        v = x if a == 'T' else value(x, k)
        if v is None:
            if has and len(seg) >= 4:
                s = '^^^^' + seg
                tot += sum(math.log((c[s[i-4:i+1]] + .05) / (h[s[i-4:i]] + 1.35)) for i in range(4, len(s)))
                n += len(seg)
            seg, has = '', False
        else:
            seg += v
            has |= a == 'C'
    return tot / n, n


full = {**base, **add}
used = [entry(x, full) for a, x in toks if a == 'C']
occ = [e for e in used if e in add]
print('numbers', sum(a == 'C' and x != '|' for a, x in toks), 'places of the added values', len(occ), 'distinct', len(set(occ)), 'of', len(add))
s0, n = score(full)
b0, bn = score(base)
print(f'key without them {b0:.4f} ({bn} letters); with them {s0:.4f} ({n} letters)')
rnd = random.Random(9)
by = collections.defaultdict(list)
for g in add:
    if g in set(occ):
        by[series(g)].append(g)
print('series', {k: len(v) for k, v in by.items()})
ss = []
for _ in range(2000):
    q = dict(add)
    for l in by.values():
        vs = [add[g] for g in l]
        rnd.shuffle(vs)
        q.update(zip(l, vs))
    ss.append(score({**base, **q})[0])
print(f'shuffled additions: mean {statistics.mean(ss):.4f} best {max(ss):.4f}; rank {1+sum(s >= s0 for s in ss)}/2001; z {(s0-statistics.mean(ss))/statistics.pstdev(ss):.2f}')
