"""Check key.tsv against segmentation.tsv and the runs aligned to the print. Run in targets/anne1711/key_from_print.

values: letters = value; - = null; ? = not settled; ?x = tentative x (never counted as support); +x = letters that
stand in the print outside the aligned phrase; =x = printed word that is clear in the manuscript.
"""
import re, random, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent

def norm(s): return re.sub('[^a-z]', '', s.lower()).replace('j', 'i').replace('v', 'u')

U, S, H = {}, {}, []
printed = {}
for l in (HERE.parent / 'alignment.tsv').read_text(encoding='utf8').splitlines()[1:]:
    n, g, _, t = l.split('\t'); printed[n] = (g, t)
for l in (HERE / 'segmentation.tsv').read_text(encoding='utf8').splitlines()[1:]:
    n, part, g, v = l.split('\t'); v = v.split()
    text = 'him' if n == '48+49' else printed[n][1]
    assert g == '.'.join(printed[k][0] for k in n.split('+')), n
    assert ''.join(norm(x) for x in v if x[0] not in '+-' and x != '?') == norm(text), n
    v = [x for x in v if x[0] != '=']; g = g.split('.'); assert len(v) == len(g), n
    U[n] = (g, norm(text)); S[n] = v
    if part == 'held out': H.append(n)

def table(ns):
    occ = collections.defaultdict(list)
    for n in ns:
        for g, x in zip(U[n][0], S[n]): occ[g].append(x)
    if len(ns) == len(U):                       # the two runs without a printed word
        for g in ('91', '261'): occ[g].append('-')
    T = {}
    for g, o in occ.items():
        vals = [x for x in o if x[0] not in '+?']; seen = {x.lstrip('+?') for x in o if x != '?'}
        T[g] = ('uncertain figure' if '?' in g else 'not settled' if not vals else 'contradiction' if len(seen) > 1
                else 'attested' if len(vals) > 1 else 'single attestation', vals)
    return T

def place(gs, t, K):
    """Most groups with a value that fit the text in order; neighbours must touch unless an unvalued group is between."""
    items, free = [], False
    for g in gs:
        v = K.get(g)
        if v == '-': continue
        if v is None: free = True; continue
        items.append((norm(v), free)); free = False
    st = {(0, True): 0}
    for v, f in items:
        new = {}
        for (p, tight), b in st.items():
            new[p, False] = max(new.get((p, False), -1), b)
            for q in ([p] if tight and not f else range(p, len(t) + 1)):
                if t.startswith(v, q):
                    k = (q + len(v), True); new[k] = max(new.get(k, -1), b + 1)
        st = new
    best = max([b - (tight and not free and p != len(t)) for (p, tight), b in st.items()] + [0])
    return best, len(items)

def score(ns, K):
    r = [place(*U[n], K) for n in ns]; return sum(a for a, _ in r), sum(b for _, b in r)

T = table([n for n in U if n not in H]); K = {g: v[0] for g, (s, v) in T.items() if s == 'attested'}
print('training table:', len(K), 'attested values; held out:', *score(H, K))
gs = [g for g in K if K[g] != '-']; rnd = random.Random(3112); c = []
for _ in range(1000):
    vs = [K[g] for g in gs]; rnd.shuffle(vs); c.append(score(H, {**K, **dict(zip(gs, vs))})[0])
print('1000 permutations: max', max(c), 'mean', sum(c) / 1000)
F = table(list(U)); KF = {g: v[0] for g, (s, v) in F.items() if s == 'attested'}
print('full table:', dict(collections.Counter(s for s, _ in F.values())), '; whole set (circular):', *score(list(U), KF))
key = {}
for l in (HERE.parent / 'key.tsv').read_text(encoding='utf8').splitlines()[1:]:
    c = l.split('\t'); key[c[0]] = (c[1], c[3])
assert set(key) == set(F) and all(key[g][1].split(',')[0] == F[g][0] for g in F)
assert all(norm(key[g][0]) == norm(v) or (key[g][0], v) == ('(null)', '-') for g, v in KF.items())
print('key.tsv agrees with segmentation.tsv:', len(key), 'groups')
