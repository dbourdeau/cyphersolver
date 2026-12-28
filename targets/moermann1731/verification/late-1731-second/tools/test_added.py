"""test_added.py: do the proposed values of late 1731 (keys/proposed-frozen.tsv) help on new pages? Score of test_large.py, frozen key plus
proposals; control: the proposed values shuffled among the proposed numbers, 2,000 times.
Usage: python3 -I -B test_added.py FRENCH_CORPUS.txt key.tsv proposed.tsv COPY.txt..."""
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



k = load(sys.argv[2], 'ABCD')
P = {r[0]: (norm(r[1]), 'P') for r in list(csv.reader(open(sys.argv[3], encoding='utf-8'), delimiter='\t'))[1:]}
toks = [t for p in sys.argv[4:] for t in tokens(p)]
here = [x for a, x in toks if a == 'C' and x in P]
print('places of proposed numbers', len(here), 'different', len(set(here)), dict(collections.Counter(here)))
base = score(toks, k)
full = dict(k); full.update(P)
s0, n = score(toks, full)
rnd = random.Random(2812); ss = []
for _ in range(2000):
    vs = list(P.values()); rnd.shuffle(vs); q = dict(k); q.update(zip(P, vs)); ss.append(score(toks, q))
# total log-likelihood relative to the length differs with the values, so the mean per letter is compared
v = [a for a, b in ss]
print(f'key alone {base[0]:.3f} on {base[1]} letters; with proposals {s0:.3f} on {n}; shuffled mean {statistics.mean(v):.3f} best {max(v):.3f}; '
      f'rank {1 + sum(a >= s0 for a in v)}/2001, z {(s0 - statistics.mean(v)) / statistics.pstdev(v):.2f}')
