"""Test 1: frozen key K6 against the words written above the numbers (Wien 245, image 253).
Usage: python3 -I -B epreuve1.py KEY.tsv GLOSSED_COPY.txt"""
import csv, random, re, sys, unicodedata


def norm(t):
    t = t.lower().replace('ſ', 's')
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z]+', '', t.replace('j', 'i').replace('y', 'i').replace('v', 'u').replace('w', 'u'))


def clean(v):
    if v.startswith('(nulle') or v.startswith('(signe'):
        return None
    v = re.sub(r'\(.*?\)', '', v).split('/')[0].strip().rstrip('?').strip()
    return norm(v) or None


key = {}
for row in list(csv.reader(open(sys.argv[1], encoding='utf-8'), delimiter='\t'))[1:]:
    if len(row) >= 5 and row[4] in ('sûr', 'probable', 'restitué', 'hypothèse') and '@' not in row[0]:
        v = clean(row[1])
        if v:
            key[row[0]] = (v, row[2], row[4])
txt = ''.join(l for l in open(sys.argv[2], encoding='utf-8') if not l.startswith('#'))
txt = re.sub(r'\[:\*.*?:\]', ' ', txt)
pairs = [(g.replace('.', ''), norm(w)) for g, w in re.findall(r'((?:[A-Za-z]\.)?\d+)\{([^}]*)\}', txt)]
# "V.E." in the key, "v: Exc" / "v: Ex" above the number: same title
pairs = [(g, 'ue' if g == 'O140' else w) for g, w in pairs]
print('glossed places', len(pairs), 'distinct', len({g for g, _ in pairs}))


def acc(k, ps):
    return sum(k[g][0] == w for g, w in ps) / len(ps)


def large(a, b):
    return a == b or (min(len(a), len(b)) >= 3 and (a.startswith(b) or b.startswith(a)))


for name, lev in (('all grades', ('sûr', 'probable', 'restitué', 'hypothèse')), ('sure+probable', ('sûr', 'probable'))):
    k = {g: v for g, v in key.items() if v[2] in lev}
    ps = [p for p in pairs if p[0] in k]
    a = acc(k, ps)
    rnd = random.Random(245)
    by = {}
    for g, v in k.items():
        by.setdefault(v[1], []).append(g)
    best = 0
    for _ in range(5000):
        s = {}
        for gs in by.values():
            vals = [k[g] for g in gs]
            rnd.shuffle(vals)
            s.update(zip(gs, vals))
        best = max(best, acc(s, ps))
    d = sorted(set(ps))
    print(f'{name}: places in key {len(ps)}, strict {sum(k[g][0]==w for g,w in ps)}/{len(ps)} = {a:.3f}, '
          f'large {sum(large(k[g][0],w) for g,w in ps)}/{len(ps)}; best of 5000 shuffled {best:.3f}; '
          f'distinct pairs {sum(k[g][0]==w for g,w in d)}/{len(d)}')
    print('  PASS' if a >= .70 and a >= best + .30 else '  FAIL')
    if lev[-1] == 'hypothèse':
        for g, w in d:
            if k[g][0] != w:
                print('  conflict', g, 'key', k[g][0], k[g][2], 'gloss', w)
