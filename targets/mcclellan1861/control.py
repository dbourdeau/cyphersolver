#!/usr/bin/env python3
"""control.py CORPUS.txt [CORPUS.txt ...]   needs numpy; output kept in control.txt
Test 1: every six-column route (6! column orders x 2^6 directions = 46,080) is scored on every telegram by word pairs; where does the rule stand?
Test 2: the words of each telegram are shuffled 200 times and the best of the 46,080 routes is taken each time.
Test 3: the route printed by Plum (1882) for Stager's first cipher: up 6, down 1, up 5, down 2, up 4, down 3.
Test 4: telegram J (Stager, July), whose path is the mirror of the others. Its text is printed in volume 2, so only the other volumes are used for it.
Test 6: telegram R (Stager, 1 July), mirror path with a check word after 12: which interval and which of the 46,080 routes score best?
        The first word (nine lines, 54 words) and the 60 words sent leave room for a check word after 10, 11, 12 or 13 words only.
Test 7: telegrams S to Z and AA to AD (2 to 20 July), read with the setting of R as it stood: the mirror path, a check word after 12. All together
        are scored on all 46,080 routes; Y counts as three grids. U has one word too many: each of the 13 words between the two struck words is left out in turn.
Test 8: telegram AE (22 July), path of form 1, scored like those of test 1.
Test 5: telegrams K, N and O, five columns; all 5! x 2^5 = 3,840 orders.
Word pairs come from printed military correspondence of the same war that does not contain these telegrams: Official Records, series 1,
volumes 2, 5 and 51 part 1 (archive.org texts warofrebellion02secrrich, warofrebellion05unit, warofrebellion511unit; 1.8 million words)."""
import sys, re, math, itertools, collections, numpy as np
from route import HERE, LINES, clean
FIX = {'billair': 'bellaire', 'binham': 'benham', 'benhall': 'benham', 'lett': 'tell', 'postions': 'positions', 'larn': 'learn', 'havy': 'heavy', 'quanties': 'quantities', '&': 'and', 'gen': 'general', 'phillippi': 'philippi', 'mannington': 'mannington', 'propiety': 'propriety', 'neutrallity': 'neutrality'}
def w_(w): w = w.replace('[', '').replace(']', '').strip('~').lower(); return FIX.get(w, w)
uni, big, uniJ, bigJ = (collections.Counter() for _ in range(4))
for f in sys.argv[1:]:
    t = re.sub(r'-\s*\n\s*', '', open(f, encoding='utf-8', errors='replace').read().lower()).replace('&', ' and ')
    t = re.findall(r"[a-z]+", t); uni.update(t); big.update(zip(t, t[1:]))
    if 'warofrebellion02' not in f: uniJ.update(t); bigJ.update(zip(t, t[1:]))
N = sum(uni.values()); V = len(uni)
def lp(a, b):
    pb = (uni[b] + .5) / (N + .5 * V); return math.log((big[a, b] + 5 * pb) / (uni[a] + 5)) - math.log(pb)
P = list(itertools.product(itertools.permutations(range(6)), itertools.product((0, 1), repeat=6)))
perm = np.array([p[0] for p in P]); way = np.array([p[1] for p in P])       # perm[k] = grid column taken by the k-th run sent; way 1 = upward
at = np.argsort(perm, 1); d = np.take_along_axis(way, at, 1); node = at * 2 + d   # node[c] = run*2+direction standing in column c
def score_all(body, M):
    rows = len(body) // 6; runs = [body[k * rows:(k + 1) * rows] for k in range(6)]; n = [r for x in runs for r in (x, x[::-1])]
    I = np.array(n); S = M[I[:, None, :], I[None, :, :]].sum(2); Wr = M[I[:, None, :-1], I[None, :, 1:]].sum(2)
    return sum(S[node[:, c], node[:, c + 1]] for c in range(5)) + Wr[node[:, 5], node[:, 0]]
true_r = [i for i in range(len(perm)) if tuple(perm[i]) == (0, 3, 1, 4, 2, 5) and tuple(way[i]) == (1, 0, 1, 0, 1, 0)][0]
plum = [i for i in range(len(perm)) if tuple(perm[i]) == (5, 0, 4, 1, 3, 2) and tuple(way[i]) == (1, 0, 1, 0, 1, 0)][0]
rng = np.random.default_rng(1861); tot = 0
print(f'{N} words of corpus')
print('telegram  words  rule   rank of 46,080   next best   Plum route   shuffled words: best route, mean and highest of 200')
names = lambda i: ' '.join(('up ' if w else 'down ') + str(c + 1) for c, w in zip(perm[i], way[i])); better = []
for f in sorted((HERE / 'transcription').glob('*.txt')):
    if f.stem not in list('ABCDEFGHIMPQ'): continue        # J: test 4; R: test 6; S to AD: test 7; AE: test 8; K, N, O: test 5; L has a printed key
    name = f.stem; s = ' '.join(l for l in f.read_text(encoding='utf-8').splitlines() if not l.startswith('#')).split(); rows = LINES[clean(s[0])]
    body = [w_(w) for i, w in enumerate(s[1:], 1) if i % 13][:rows * 6]
    M = np.array([[lp(a, b) for b in body] for a in body]); idx = np.arange(len(body)); sc = score_all(idx, M); tot = tot + sc
    nul = [score_all(rng.permutation(idx), M).max() for _ in range(200)]
    r = int((sc > sc[true_r]).sum()) + 1; nb = np.delete(sc, true_r).max(); better += [(name, names(i), sc[i]) for i in np.where(sc > sc[true_r])[0]]
    print(f'{name:8} {len(body):5} {sc[true_r]:6.1f} {r:10} {nb:15.1f} {sc[plum]:12.1f} {np.mean(nul):18.1f} {max(nul):8.1f}')
r = int((tot > tot[true_r]).sum()) + 1
print(f'all      sum   {tot[true_r]:6.1f} {r:10} {np.delete(tot, true_r).max():15.1f} {tot[plum]:12.1f}')
for b in better: print(f'better than the rule on {b[0]} alone: {b[1]} ({b[2]:.1f})')
s = ' '.join(l for l in (HERE / 'transcription/J.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')).split()
all_ = uni, big; body = [w_(w) for i, w in enumerate(s[1:], 1) if i % 11][:120]; uni, big = uniJ, bigJ; N = sum(uni.values()); V = len(uni)
M = np.array([[lp(a, b) for b in body] for a in body]); idx = np.arange(120); sc = score_all(idx, M); nul = [score_all(rng.permutation(idx), M).max() for _ in range(200)]
g = lambda cols: [i for i in range(len(perm)) if tuple(perm[i]) == cols and tuple(way[i]) == (1, 0, 1, 0, 1, 0)][0]
m, a = g((5, 2, 4, 1, 3, 0)), g((0, 3, 1, 4, 2, 5)); a_ = a
print(f'J, {N} words of corpus: mirror path {sc[m]:.1f}, rank {int((sc > sc[m]).sum()) + 1}; next best {np.delete(sc, m).max():.1f}; path of form 1 {sc[a]:.1f}; Plum route {sc[plum]:.1f}; shuffled words {np.mean(nul):.1f}, highest {max(nul):.1f}')

uni, big = all_; N = sum(uni.values()); V = len(uni)
def five(b, L):
    n = len(b) // 5; q = [b[k * n:k * n + n] for k in range(5)]; q = [(x, x[::-1]) for x in q]; res = {}
    for o in itertools.permutations(range(5)):
        for d5 in itertools.product((0, 1), repeat=5):
            t = [w for row in zip(*(q[k][d5[k]] for k in o)) for w in row]; res[o, d5] = sum(L[a, b_] for a, b_ in zip(t, t[1:]))
    return res
k = ((1, 3, 4, 2, 0), (1, 0, 1, 0, 1))
for name in 'KNO':
    s = [w_(w) for l in (HERE / f'transcription/{name}.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#') for w in l.split()][1:]
    L = {(a, b): lp(a, b) for a in s for b in s}; v = five(s, L); o = sorted(v.values(), reverse=True)
    nul = [max(five([s[i] for i in rng.permutation(len(s))], L).values()) for _ in range(50)]
    print(f'{name}: five-column route {v[k]:.1f}, rank {o.index(v[k]) + 1} of {len(o)}; next best {max(x for y, x in v.items() if y != k):.1f}; shuffled words {np.mean(nul):.1f}, highest of 50 {max(nul):.1f}')
    for y, x in v.items():
        if x > v[k]: print(f'  better on {name} alone ({x:.1f}):', ', '.join(('up ' if y[1][q] else 'down ') + str(y[0].index(q) + 1) for q in range(5)))

s = ' '.join(l for l in (HERE / 'transcription/R.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')).split(); res = []
def lay(body, i):
    n = len(body) // 6; q = [body[k * n:k * n + n] for k in range(6)]; q = [x[::-1] if way[i][k] else x for k, x in enumerate(q)]
    return ' '.join(w for row in zip(*(q[k] for k in at[i])) for w in row)
for e in (10, 11, 12, 13):
    raw = [w for i, w in enumerate(s[1:], 1) if i % (e + 1)][:54]; body = [w_(w) for w in raw]
    M = np.array([[lp(a, b) for b in body] for a in body]); sc = score_all(np.arange(54), M); o = np.argsort(-sc)
    print(f'R, check word after {e}: mirror path {sc[m]:.1f}, rank {int((sc > sc[m]).sum()) + 1}; form 1 path {sc[a_]:.1f}; best route {sc[o[0]]:.1f} ({names(o[0])})')
    res += [(sc[i], e, i, raw) for i in o[:3]]
    if e == 12:
        for i in o[:int((sc > sc[m]).sum()) + 1]: print(f'   {sc[i]:.1f} {names(i)}')
        nul = [score_all(rng.permutation(np.arange(54)), M).max() for _ in range(200)]; print(f'   shuffled words {np.mean(nul):.1f}, highest of 200 {max(nul):.1f}')
res.sort(key=lambda x: -x[0])
for v, e, i, raw in res[:3]: print(f'R, {v:.1f}: check word after {e}; {names(i)}: {lay(raw, i)}')

tot = 0; print('telegram  words  mirror path   rank of 46,080   next best   path of form 1   Plum route   shuffled words: best route, mean and highest of 200')
def sheet(name): return ' '.join(l for l in (HERE / f'transcription/{name}.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
def fit(body):
    body = [w_(w) for w in body]; M = np.array([[lp(a, b) for b in body] for a in body]); return score_all(np.arange(len(body)), M), M
parts = {}
for name in 'S T U V W X Y Z AA AB AC AD'.split():
    p = [q.split() for q in re.split(r'(?:^|\s)=\s', sheet(name)) if q.strip()]
    for i, q in enumerate(p, 1): parts[name + (f' part {i}' if len(p) > 1 else '')] = [w for w in (q[2:] if q[0] == 'Section' else q) if w[0] != '{']
for name, s in parts.items():
    body = [w for i, w in enumerate(s[1:], 1) if i % 13][:LINES[clean(s[0])] * 6]
    sc, M = fit(body); tot = tot + sc; nul = [score_all(rng.permutation(np.arange(len(body))), M).max() for _ in range(200)]
    print(f'{name:8} {len(body):5} {sc[m]:9.1f} {int((sc > sc[m]).sum()) + 1:12} {np.delete(sc, m).max():15.1f} {sc[a_]:13.1f} {sc[plum]:14.1f} {np.mean(nul):18.1f} {max(nul):8.1f}')
    up = np.where(sc > sc[m])[0]
    if len(up): print(f'  better on {name} alone: {len(up)}, the best of them {names(up[sc[up].argmax()])} ({sc[up].max():.1f})')
print(f'all      sum   {tot[m]:9.1f} {int((tot > tot[m]).sum()) + 1:12} {np.delete(tot, m).max():15.1f} {tot[a_]:13.1f} {tot[plum]:14.1f}')
s = [w.strip('{}') for w in sheet('U').split()][1:]; at_ = [i for i, w in enumerate(s) if w[0] == '~']; gap = [(x, y) for x, y in zip(at_, at_[1:]) if y - x == 14][0]; out = []
for i in range(gap[0] + 1, gap[1]):
    sc, M = fit([w for j, w in enumerate(s) if j != i and w[0] != '~']); out.append((sc[m], int((sc > sc[m]).sum()) + 1, i - gap[0], s[i]))
print('U, the word left out (place among the 13), score of the mirror path and its rank among the 46,080: ' + '; '.join(f'{w} ({p}) {v:.1f}, {r}' for v, r, p, w in sorted(out, reverse=True)))
s = sheet('AE').split(); body = [w for i, w in enumerate(s[1:], 1) if i % 13]; sc, M = fit(body); nul = [score_all(rng.permutation(np.arange(24)), M).max() for _ in range(200)]
print(f'AE, 24 words: path of form 1 {sc[a_]:.1f}, rank {int((sc > sc[a_]).sum()) + 1}; next best {np.delete(sc, a_).max():.1f}; mirror path {sc[m]:.1f}; Plum route {sc[plum]:.1f}; shuffled words {np.mean(nul):.1f}, highest of 200 {max(nul):.1f}')
for i in np.where(sc > sc[a_])[0][:12]: print(f'  better on AE alone: {names(i)} ({sc[i]:.1f}): {lay(body, i)}')
