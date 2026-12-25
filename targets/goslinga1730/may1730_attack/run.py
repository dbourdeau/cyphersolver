"""Tests G0, G0b, G1, G2 of PROTOCOL.md. Usage: python3 run.py NL_CORPUS.txt ./anneal"""
import sys, re, random, subprocess, collections, math, pathlib, statistics, os
H = pathlib.Path(__file__).resolve().parent; P = H.parent; random.seed(1730)
corp, exe = sys.argv[1:3]
def runs(path):
    out = [[]]
    for l in open(path, encoding='utf-8'):
        if l[0] == '#': continue
        for x in l.split()[1:]:
            if x.isdigit() and int(x) <= 160: out[-1].append(int(x))
            elif out[-1]: out.append([])
    return [r for r in out if r]
may = runs(P/'heldout_fontainebleau1730_transcription.txt'); jul = runs(P/'transcription_goslinga1730.txt')
J = {}; words = {}
for l in open(P/'key.tsv', encoding='utf-8'):
    if l[0] == '#': continue
    g, v, ty = l.split('\t')[:3]
    if ty == 'letter': J[int(g)] = v
    elif g.isdigit(): words[int(g)] = v
fold = lambda s: s.replace('v', 'u').replace('j', 'i')
txt = re.sub('[^a-z]', '', fold(open(corp, encoding='utf-8').read().lower()))
def solve(rs, seed, restarts=20):
    ids = {}; inp = ''.join(str(len(r)) + ' ' + ' '.join(str(ids.setdefault(g, len(ids))) for g in r) + '\n' for r in rs)
    o = subprocess.run([exe, corp, str(restarts), str(seed)], input=inp, capture_output=True, text=True).stdout.split()
    return float(o[0]), o[1]
flat = [g for r in may for g in r]; print('May: tokens', len(flat), 'distinct', len(set(flat)), 'runs', [len(r) for r in may])
fj = [g for r in jul for g in r]; print('July: tokens', len(fj), 'distinct', len(set(fj)))
def encipher(pt, counts):
    """group sizes = counts; each size is given to a letter that still has that many places, largest first"""
    left = collections.defaultdict(list)
    for i, c in enumerate(pt): left[c].append(i)
    for v in left.values(): random.shuffle(v)
    ct = [None]*len(pt); g = 0; rest = 0
    for n in sorted(counts, reverse=True):
        c = [x for x in left if len(left[x]) >= n]
        if not c: rest += n; continue
        x = random.choices(c, [len(left[y]) for y in c])[0]
        for _ in range(n): ct[left[x].pop()] = g
        g += 1
    for v in left.values():
        for i in v: ct[i] = g; g += 1
    return ct
from concurrent.futures import ThreadPoolExecutor
cs = list(collections.Counter(flat).values()); jobs = []
for s in range(40):
    i = random.randrange(len(txt)-200); pt = txt[i:i+len(flat)]; ct = encipher(pt, cs); rs = []; k = 0
    for r in may: rs.append(ct[k:k+len(r)]); k += len(r)
    jobs.append((pt, rs, s+1, len(set(ct))))
with ThreadPoolExecutor(6) as ex: res = list(ex.map(lambda j: solve(j[1], j[2]), jobs))
acc = sorted(sum(a == b for a, b in zip(j[0], r[1].replace('/', '')))/len(flat) for j, r in zip(jobs, res))
print('G0 accuracy median %.3f min %.3f max %.3f; distinct groups %s; solver score mean %.3f' % (statistics.median(acc), acc[0], acc[-1], sorted({j[3] for j in jobs}), statistics.mean(r[0] for r in res)))
known = [[g for g in r if g in J and len(J[g]) == 1] for r in jul]; known = [r for r in known if r]; truth = [fold(J[g]) for r in known for g in r]
sc, out = solve(known, 99); out = out.replace('/', ''); print('G0b July: tokens %d distinct %d accuracy %.3f score %.3f' % (len(truth), len({g for r in known for g in r}), sum(a == b for a, b in zip(truth, out))/len(truth), sc))
c = [collections.Counter() for _ in range(5)]
for n in range(5):
    for i in range(len(txt)-n+1): c[n][txt[i:i+n]] += 1
memo = {}
def p(x, y):
    if (x, y) not in memo: memo[x, y] = (c[len(x)+1][x+y] + 5*(p(x[1:], y) if x else 1/26))/(c[len(x)][x] + 5)
    return memo[x, y]
def fam(tab):
    best = (-99, None)
    F = [('g+%d' % k, lambda g, k=k: g+k) for k in range(-159, 160)] + [('%d-g' % k, lambda g, k=k: k-g) for k in range(2, 320)] + [('reversed', lambda g: int(str(g)[::-1]))]
    for name, f in F:
        s = n = 0
        for r in may:
            ctx = ''
            for g in r:
                v = tab.get(f(g))
                if v is None: ctx = ''; continue
                for y in v: s += math.log(p(ctx[-3:], y)); n += 1; ctx += y
        if n >= 40 and s/n > best[0]: best = (s/n, name)
    return best
T = {g: fold(v) for g, v in J.items()}; real = fam(T); ks = list(T); null = []
for _ in range(500):
    vs = list(T.values()); random.shuffle(vs); null.append(fam(dict(zip(ks, vs)))[0])
print('G1 July table: best %.3f (%s); controls mean %.3f best %.3f; controls at or above: %d of 500' % (*real, statistics.mean(null), max(null), sum(x >= real[0] for x in null)))
hi = sorted({int(x) for l in open(P/'heldout_fontainebleau1730_transcription.txt', encoding='utf-8') if l[0] != '#' for x in l.split()[1:] if x.isdigit() and int(x) > 160}); W = sorted(words)
print('G2'); [print(' ', g, words[g] if g in words else '%s < . < %s' % (words[max([w for w in W if w < g], default=W[0])] if g > W[0] else '-', words[min([w for w in W if w > g], default=W[-1])] if g < W[-1] else '-')) for g in hi]
sc, out = solve(may, 7); print('May, solver output kept for the record only: score %.3f' % sc, out)
