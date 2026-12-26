"""Count the words, before and after. Usage: python3 -I -B compter.py [-w]   (-w writes key-2.tsv and the word table)"""
import collections, csv, glob, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from copies import tokens, bare
from seq import pages, null
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = W + '/verification'


def rd(p):
    return list(csv.reader(open(p, encoding='utf-8'), delimiter='\t'))[1:]


def norm(t):
    t = re.sub(r'\(.*?\)', '', t.lower()).split('/')[0]
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z]+', '', t.replace('y', 'i').replace('j', 'i').replace('v', 'u'))


K1 = {r[0]: (r[1], r[2]) for r in rd(V + '/key.tsv')}
K6 = {}
for r in rd(V + '/K6.tsv'):
    if len(r) > 4 and '@' not in r[0] and r[4] != 'irrésolu':
        K6[r[0]] = (r[1], {'sûr': 'A', 'probable': 'B'}.get(r[4], 'D'))
ADD = {r[0]: (r[1], r[2]) for r in rd(V + '/additions-2.tsv')}
# entries that exist only through the open 8 read as 0, 00 or 01
FALSE8 = ['700', '1001', '1005', '1090_', '1190', '3002', '3012', '7500', '10005', '10015', '10100', '41000', '629', '1340_', '701_']
K2 = {k: v for k, v in K1.items() if k not in FALSE8}
K2.update(ADD)

new = pages(W + '/copies/nouvelles')
words = {}
page = None
for l in open(V + '/words.txt', encoding='utf-8'):
    l = l.strip()
    if l.startswith('@'):
        page = l[1:]
        words[page] = []
    elif l and not l.startswith('#'):
        for e in l.split():
            n, _, w = e.partition('=')
            words[page].append((n.split('+'), w))
err = 0
for v in ('215', '226', '227'):  # a word may run over a page
    a = [bare(x) for p, l in new.items() if p.startswith(v) for k, x in l if k == 'C' and not null(bare(x))]
    b = [x for p, l in words.items() if p.startswith(v) for n, _ in l for x in n]
    if a != b:
        i = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), min(len(a), len(b)))
        print('MISMATCH', v, a[max(0, i-4):i+5], b[max(0, i-4):i+5])
        err += 1
if err:
    sys.exit(1)

# old numbers, page by page
old = collections.defaultdict(list)
cur = None
SIDE = {'g': 'L', 'd': 'R', 'L': 'L', 'R': 'R'}
for f in sorted(glob.glob(W + '/copies/anciennes/*.txt')):
    vol = re.search(r'(215|226|227)', os.path.basename(f))[1]
    cur = {'A68': '215-067', 'C_2': '215-159 R'}.get(os.path.basename(f)[:3], cur)
    for l in open(f, encoding='utf-8'):
        m = re.match(r'# (\d{3})([gdLR])', l)
        if m:
            cur = f'{vol}-{m[1]} {SIDE[m[2]]}'
        elif l.startswith('# insertions'):
            cur = '215-157 L'
        elif not l.startswith('#'):
            old[cur] += [bare(x) for k, x in tokens(l, False) if k == 'C']


def ok(n, o):
    p = ''.join('(?:8|0|00|01|10|6|60|63|3|30|70|9|90|50|02)' if c == '8' else re.escape(c) for c in n)
    return n == o or bool(re.fullmatch(p, o)) or len(n) == len(o) > 1 and sum(a != b for a, b in zip(n, o)) == 1


def align(a, b):
    n, m = len(a), len(b)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            D[i][j] = max(D[i+1][j], D[i][j+1], D[i+1][j+1] + (3 if a[i] == b[j] else 2) if ok(a[i], b[j]) else 0)
    out, i, j = [None] * n, 0, 0
    while i < n and j < m:
        if ok(a[i], b[j]) and D[i][j] == D[i+1][j+1] + (3 if a[i] == b[j] else 2):
            out[i] = b[j]; i += 1; j += 1
        elif D[i][j] == D[i+1][j]:
            i += 1
        else:
            j += 1
    return out


def oldpage(p):
    """old numbers of the page, and the first ones of the next page (a word may run over)"""
    if p.startswith('215-06'):
        return old['215-067']
    ks = sorted(k for k in old if k[:3] == p[:3])
    if p not in ks:
        return []
    i = ks.index(p)
    return old[p] + (old[ks[i + 1]][:4] if i + 1 < len(ks) else [])


def status(nums, w, K, ref):
    if w.endswith('-'):
        return 'open'
    g = []
    for n, r in zip(nums, ref):
        e = K.get(n) if n else None
        if e:
            a, b = norm(e[0]), norm(ADDREF.get(r, ('', ''))[0])
            if not (a and b and (a == b or a.startswith(b) or b.startswith(a))) and a != b:
                e = None
        g.append(e[1] if e else None)
    miss = g.count(None)
    if miss:
        return 'weak' if miss * 2 < len(g) else 'open'
    if w.endswith('?'):
        return 'weak'
    return 'sure' if all(x in 'AB' for x in g) else 'probable'


ADDREF = dict(K2)
ADDREF['12'] = K2['b12']
K2['12'] = K2['b12']
C = {k: collections.Counter() for k in ('before', 'after-a', 'after-b')}
P = collections.defaultdict(lambda: {k: collections.Counter() for k in C})
rows, changed, nal = [], collections.Counter(), 0
for p, ws in words.items():
    flat = [x for n, _ in ws for x in n]
    al = align(flat, oldpage(p))
    i = 0
    for n, w in ws:
        o = al[i:i+len(n)]
        i += len(n)
        if w == '#':
            continue
        s = {'before': status(o, w, K6, n), 'after-a': status(n, w, K1, n), 'after-b': status(n, w, K2, n)}
        for k in C:
            C[k][s[k]] += 1
            P[p[:3]][k][s[k]] += 1
        for a, b in zip(n, o):
            if a != b:
                changed['not copied before' if b is None else 'other figures'] += 1
            else:
                changed['same'] += 1
        rows.append([p, ' '.join(n), ' '.join(x or '-' for x in o), w, s['before'], s['after-a'], s['after-b']])
tot = len(rows)
print('words', tot, 'numbers', sum(changed.values()), dict(changed))
for k in C:
    c = C[k]
    print(k, dict(c), 'sure %.3f' % (int(c['sure'] / tot * 1000) / 1000), 'with probable %.3f' % (int((c['sure'] + c['probable']) / tot * 1000) / 1000))
for v in P:
    t = sum(P[v]['before'].values())
    print(v, t, {k: (P[v][k]['sure'], P[v][k]['probable'], P[v][k]['weak'], P[v][k]['open']) for k in C})
# numbers without value in words read as such
miss = collections.Counter(x for _, n, _, w, *_ in rows for x in n.split() if x not in K2 and not w.endswith('-'))
print('no value though the word is read:', dict(miss))
print('key entries', len(K2) - 1, 'never seen in the new copies among the old key:', sorted(k for k in K1 if k in FALSE8))
if '-w' in sys.argv:
    with open(V + '/words.tsv', 'w', encoding='utf-8') as f:
        f.write('page\tnumbers\told copy\tword\tbefore\twith the 1735 key\twith the new values\n' + ''.join('\t'.join(r) + '\n' for r in rows))
    src = {r[0]: r[3] for r in rd(V + '/key.tsv')}
    why = {r[0]: r[3] for r in rd(V + '/additions-2.tsv')}

    def order(n):
        m = re.fullmatch(r'([A-Za-z]*)(\d*)([=_]?)', n)
        return (m[1], int(m[2] or 0), m[3])
    with open(V + '/key-2.tsv', 'w', encoding='utf-8') as f:
        f.write('number\tvalue\tgrade\tsource\n')
        for n in sorted((k for k in K2 if k != '12'), key=order):
            v, g = K2[n]
            s = (f'sense and order, Wien 215, 226, 227 read again: {why[n]}' if n in why and g != 'A' else why.get(n) or src[n])
            if n in why and n in K1 and norm(K1[n][0]) != norm(v):
                s += f' (before: {K1[n][0]}, {K1[n][1]})'
            f.write('\t'.join([n, v, g, s]) + '\n')
