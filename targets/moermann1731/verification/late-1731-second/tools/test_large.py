"""Test 4: the frozen key.tsv on new drafts. Same score and controls as test 2 (epreuve2.py).
Usage: python3 -I -B test4.py FRENCH_CORPUS.txt key.tsv COPY.txt...
Marks: N=k, k strokes under the first figure (k first letters dropped); N_k, k strokes under the last figure."""
import collections, csv, math, random, re, statistics, sys, unicodedata


def norm(t):
    t = t.lower().replace('ſ', 's')
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z]+', '', t.replace('j', 'i').replace('y', 'i').replace('v', 'u').replace('w', 'u'))


def clean(v):
    if v.startswith('(null'):
        return ''
    v = re.sub(r'\(.*?\)', '', v).split('/')[0].strip().rstrip('?').strip()
    return norm(v) or None


def load(path, grades):
    k = {}
    for r in list(csv.reader(open(path, encoding='utf-8'), delimiter='\t'))[1:]:
        if r[2] in grades:
            v = clean(r[1])
            if v is not None:
                k[r[0]] = (v, r[2])
    return k


def tokens(path):
    t = ''.join(l for l in open(path, encoding='utf-8') if not l.startswith('#'))
    t = re.sub(r'\[:\*.*?:\]', ' | ', t, flags=re.S)
    t = re.sub(r'\[x:[^\]]*\]|\[x\]', ' ', t).replace('[ins:', ' ').replace(']', ' ')
    out = []
    for m in re.finditer(r'«([^»]*)»|(\S+)', t):
        out.append(('T', norm(m[1])) if m[1] is not None else ('C', m[2].replace('.', '')))
    return out + [('C', '|')]


def value(g, k):
    m = re.fullmatch(r'([A-Za-z]?\d+)(?:([=_])(\d))?', g)
    if not m:
        return k['Q'][0] if g == 'Q' and 'Q' in k else None
    n, s, c = m.groups()
    if s and n + s in k:
        return k[n + s][0]
    if n not in k:
        return None
    return k[n][0][int(c):] if s == '=' else k[n][0]


corp = '^^^^' + norm(open(sys.argv[1], encoding='utf-8', errors='replace').read())
c, h = collections.Counter(), collections.Counter()
for i in range(4, len(corp)):
    c[corp[i-4:i+1]] += 1
    h[corp[i-4:i]] += 1


def score(toks, k):
    tot = n = 0
    seg, has = '', False
    for a, x in toks + [('C', '|')]:
        v = x if a == 'T' else value(x, k)
        if v is None:
            if has and len(seg) >= 4:
                s = '^^^^' + seg
                tot += sum(math.log((c[s[i-4:i+1]] + .05) / (h[s[i-4:i]] + .05 * 27)) for i in range(4, len(s)))
                n += len(seg)
            seg, has = '', False
        else:
            seg += v
            has |= a == 'C'
    return tot / max(1, n), n


for lname, grades in (('all grades', 'ABCD'), ('grades A and B', 'AB')):
    k = load(sys.argv[2], grades)
    for sname, paths in [('all', sys.argv[3:])] + ([(p.split('/')[-1], [p]) for p in sys.argv[3:]] if grades == 'ABCD' else []):
        toks = [t for p in paths for t in tokens(p)]
        gs = [x for a, x in toks if a == 'C' and x != '|']
        if not gs:
            continue
        cov = sum(value(g, k) is not None for g in gs)
        s0, n = score(toks, k)
        rnd = random.Random(2612)
        by = collections.defaultdict(list)
        for g, v in k.items():
            by[v[1]].append(g)
        ss = []
        for _ in range(2000 if sname == 'all' else 200):
            q = {}
            for l in by.values():
                vs = [k[g] for g in l]
                rnd.shuffle(vs)
                q.update(zip(l, vs))
            ss.append(score(toks, q)[0])
        z = (s0 - statistics.mean(ss)) / statistics.pstdev(ss)
        print(f'{lname}, {sname}: numbers {len(gs)}, with value {cov} ({cov/len(gs):.3f}), letters {n}; score {s0:.3f}, '
              f'shuffled mean {statistics.mean(ss):.3f} best {max(ss):.3f}, rank {1+sum(s >= s0 for s in ss)}/{len(ss)+1}, z {z:.2f}')
