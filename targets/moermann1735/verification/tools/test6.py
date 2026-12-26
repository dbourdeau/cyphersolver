"""Test 6: the frozen key against the words written above the numbers, Wien 253 images 071, 082, 083, 084.
Usage: python3 -I -B test6.py key.tsv COPY.txt..."""
import collections, csv, random, re, sys, unicodedata


def norm(t):
    t = t.lower().replace('ſ', 's')
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z]+', '', t.replace('j', 'i').replace('y', 'i').replace('v', 'u').replace('w', 'u'))


def clean(v):
    if v.startswith('(null'):
        return None
    return norm(re.sub(r'\(.*?\)', '', v).split('/')[0].strip().rstrip('?')) or None


key = {}
for r in list(csv.reader(open(sys.argv[1], encoding='utf-8'), delimiter='\t'))[1:]:
    if clean(r[1]):
        key[r[0]] = (clean(r[1]), r[2])


def value(g, k):
    n, s, c = re.fullmatch(r'([A-Za-z]?\d+)(?:([=_])(\d))?', g).groups()
    if s and n + s in k:
        return k[n + s]
    if g in k:
        return k[g]
    if n not in k:
        return None
    v = k[n]
    return (v[0][int(c):], v[1]) if s == '=' else v


SAME = {'come': 'comme', 'uex': 'ue'}   # tilde over the m; "V: Ex:" and "V: E:", the same title
pairs, left = [], []
for p in sys.argv[2:]:
    t = ''.join(l for l in open(p, encoding='utf-8') if not l.startswith('#'))
    for x in re.findall(r'\[:\*.*?:\]', t, flags=re.S):
        left += re.findall(r'\{([^}]*)\}', x)
    t = re.sub(r'\[:\*.*?:\]', ' ', t, flags=re.S)
    t = re.sub(r'\[x:[^\]]*\]', ' ', t)
    for g, w in re.findall(r'((?:[A-Za-z]\.)?\d+(?:[=_]\d)?)\{([^}]*)\}', t):
        w = norm(w)
        pairs.append((g.replace('.', ''), SAME.get(w, w)))
print('glossed places', len(pairs), 'distinct numbers', len({g for g, _ in pairs}), '; second code left out', len(left), left)
known = [(g, w) for g, w in pairs if value(g, key)]
print('places with a value in the key', len(known), '; without:', sorted({f'{g} {w}' for g, w in pairs if not value(g, key)}))


def run(name, grades):
    k = {g: v for g, v in key.items() if v[1] in grades}
    ps = [p for p in known if value(p[0], key)[1] in grades]
    a = sum(value(g, k)[0] == w for g, w in ps if value(g, k))
    rnd = random.Random(253)
    by = collections.defaultdict(list)
    for g, v in k.items():
        by[v[1]].append(g)
    best = 0
    for _ in range(5000):
        q = {}
        for l in by.values():
            vs = [k[g] for g in l]
            rnd.shuffle(vs)
            q.update(zip(l, vs))
        best = max(best, sum((value(g, q) or ('',))[0] == w for g, w in ps))
    print(f'{name}: {a}/{len(ps)} = {a/max(1,len(ps)):.3f}; best of 5000 shuffled {best/max(1,len(ps)):.3f}', 'PASS' if a >= .7 * len(ps) and a >= best + .3 * len(ps) else 'FAIL')


run('all grades', 'ABCD')
run('grades A and B', 'AB')
run('grade C', 'C')
run('grade D', 'D')
print('differences:', sorted({f'{g}: key {value(g, key)[0]} ({value(g, key)[1]}), above {w}' for g, w in known if value(g, key)[0] != w}))
