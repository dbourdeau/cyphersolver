"""Controls C1 and C2 of RULE.md (seed 1622, 5,000 draws). Writes controls.json.

    python controls.py DIR      # DIR holds the five Project Gutenberg texts pg56498, pg61704, pg61705, pg61706, pg45334 (.txt), not included here
Without DIR only C1 is run and nothing is written.
"""
import collections, hashlib, json, math, pathlib, random, re, statistics, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
sys.argv, argv = [str(H / 'decode.py'), '--check'], sys.argv
import runpy
try: g = runpy.run_path(str(H / 'decode.py'))
except SystemExit as e: g = None
LET = {r.split('\t')[0]: r.split('\t')[1] for r in (H / 'key-used.tsv').read_text(encoding='utf-8').splitlines()[1:] if r.split('\t')[2] == 'letter'}
first = json.loads((H.parent / 'B-mesure-cle/cle-etendue.json').read_text(encoding='utf-8'))['lettres']
S = collections.OrderedDict()
for p in json.loads((H.parent / 'C-lecture/positions.json').read_text(encoding='utf-8')):
    if p['lettre']: S.setdefault(p['serie'], []).append(p)
norm = lambda c: {'v': 'u', 'j': 'i', 'y': 'i'}.get(c, c)
N = 5000
# C1
pos, count = [], collections.Counter()
for f in ('L1.txt', 'L2.txt'):
    for l in (H.parent / 'C-lecture' / f).read_text(encoding='utf-8').splitlines():
        s, t = l.split('|')[:2]
        t = ''.join(t.split())
        if int(s) not in S or len(t) != len(S[int(s)]): count['line not aligned'] += 1; continue
        for p, c in zip(S[int(s)], t):
            if p['accord'] and p['num'] in LET and p['num'] not in first and c.isalpha(): pos.append((p['num'], norm(c.lower()), f[:2]))
new = sorted({n for n, _, _ in pos}, key=int)
rate = lambda k, P=pos: sum(k[n] == c for n, c, _ in P) / len(P)
rng = random.Random(1622)
base = {n: norm(LET[n]) for n in new}
allnew = [norm(LET[n]) for n in LET if n not in first]  # values of every number missing from the first key
wit = []
for _ in range(N):
    v = allnew[:]; rng.shuffle(v); wit.append(rate(dict(zip(new, v))))
r = {'C1': {'positions': len(pos), 'numbers': {n: [base[n], dict(collections.Counter(c for m, c, _ in pos if m == n))] for n in new},
            'agreement': round(rate(base), 4), 'agreement_without_15': round(rate(base, [p for p in pos if p[0] != '15']), 4), 'positions_without_15': sum(p[0] != '15' for p in pos),
            'best_shuffled': round(max(wit), 4), 'shuffled_as_high': sum(w >= rate(base) for w in wit), 'lines_not_aligned': count['line not aligned']}}
r['C1']['passed'] = rate(base) >= .8 and rate(base) > max(wit)
if len(argv) > 1:
    AL = 'abcdefghilmnopqrstuxyz'
    def clean(t):
        i = t.find('*** START'); t = t[i:t.find('*** END')] if i >= 0 else t
        t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if not unicodedata.combining(c)).replace('j', 'i').replace('v', 'u').replace('ß', 'ss')
        return re.sub('[^' + AL + ']+', '', t)
    files = [pathlib.Path(argv[1]) / ('pg%s.txt' % n) for n in ('56498', '61704', '61705', '61706', '45334')]
    t = clean(' '.join(f.read_text(encoding='utf-8', errors='replace') for f in files))
    C = [collections.Counter(t[i:i + n] for i in range(len(t) - n + 1)) for n in range(1, 5)]
    memo = {}
    def lp(h, x):
        if (h, x) not in memo:
            q = (C[0][x] + 1) / (len(t) + len(AL))
            for n in range(1, len(h) + 1): q = (C[n][h[-n:] + x] + 5 * q) / (C[n - 1][h[-n:]] + 5)
            memo[h, x] = math.log10(q)
        return memo[h, x]
    def score(k):
        s = n = 0
        for v in S.values():
            h = ''
            for p in v:
                x = k.get(p['num']) if p['accord'] else None
                if x is None: h = ''; continue
                s += lp(h, x); n += 1; h = (h + x)[-3:]
        return s / n, n
    K = {n: v for n, v in LET.items() if v in AL}
    real, n = score(K); names = list(K); vals = list(K.values()); w = []
    for _ in range(N): rng.shuffle(vals); w.append(score(dict(zip(names, vals)))[0])
    z = (real - statistics.mean(w)) / statistics.pstdev(w)
    r['C2'] = {'letters': n, 'score': round(real, 4), 'best_shuffled': round(max(w), 4), 'shuffled_as_high': sum(x >= real for x in w), 'z': round(z, 2),
               'left_out': 'k and w are not in the alphabet of the model of the first work', 'passed': real > max(w) and z >= 5,
               'texts_sha256': {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in files}}
    (H / 'controls.json').write_bytes((json.dumps(r, indent=1, ensure_ascii=False) + '\n').encode('utf-8'))
print(json.dumps(r, indent=1, ensure_ascii=False))
