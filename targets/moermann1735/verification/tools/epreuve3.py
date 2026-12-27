"""Test 3: values added from the sense, tried on older copies of other volumes.
Usage: python3 -I -B epreuve3.py FRENCH_CORPUS.txt K7.tsv additions.tsv COPY.txt..."""
import collections, csv, math, random, re, statistics, sys, unicodedata

OUT = {'1626', '1013', '952', '1129', '1533', '324', '3043'}


def norm(t):
    t = t.lower().replace('ſ', 's')
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z]+', '', t.replace('j', 'i').replace('y', 'i').replace('v', 'u').replace('w', 'u'))


def clean(v):
    if v.startswith('(nulle') or v.startswith('(signe'):
        return ''
    return norm(re.sub(r'\(.*?\)', '', v).split('/')[0].strip().rstrip('?')) or None


def series(g):
    n = int(g)
    for a in (49, 99, 1399, 2099, 3099):
        if n <= a:
            return a
    return 5000


k7 = {}
for r in list(csv.reader(open(sys.argv[2], encoding='utf-8'), delimiter='\t'))[1:]:
    if len(r) >= 5 and r[4] != 'irrésolu' and '@' not in r[0]:
        v = clean(r[1])
        if v is not None:
            k7[r[0]] = v
add = {r[0]: norm(r[1]) for r in list(csv.reader(open(sys.argv[3], encoding='utf-8'), delimiter='\t'))[1:] if r[2] == 'probable' and r[0] not in OUT}
toks = []
for p in sys.argv[4:]:
    t = ''.join(l for l in open(p, encoding='utf-8') if not l.startswith('#'))
    t = re.sub(r'\[:\*.*?:\]', ' | ', t, flags=re.S)
    t = re.sub(r'\[x:[^\]]*\]|\[x\]|\[marge:[^\]]*\]|\{g:[^}]*\}', ' ', t)
    t = re.sub(r'\[ins\d?:?', ' ', t).replace(']', ' ')
    t = re.sub(r'\b([Obeuoc]) (?=\d)', r'\1', t)
    for m in re.finditer(r'«([^»]*)»|(\S+)', t):
        toks.append(('T', norm(m[1])) if m[1] is not None else ('C', m[2].strip('*:,;?')))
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
        v = x if a == 'T' else k.get(x)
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


occ = [x for a, x in toks if a == 'C' and x in add]
print('numbers', sum(a == 'C' and x != '|' for a, x in toks), 'places of added values', len(occ), 'distinct', len(set(occ)), 'of', len(add))
s0, n = score({**k7, **add})
print(f'K7 alone {score(k7)[0]:.4f}; with additions {s0:.4f} ({n} letters)')
rnd = random.Random(3)
by = collections.defaultdict(list)
for g in add:
    if g in set(occ):
        by[series(g)].append(g)
ss = []
for _ in range(2000):
    q = dict(add)
    for l in by.values():
        vs = [add[g] for g in l]
        rnd.shuffle(vs)
        q.update(zip(l, vs))
    ss.append(score({**k7, **q})[0])
print(f'shuffled additions: mean {statistics.mean(ss):.4f} best {max(ss):.4f}; rank {1+sum(s>=s0 for s in ss)}/2001; z {(s0-statistics.mean(ss))/statistics.pstdev(ss):.2f}')
