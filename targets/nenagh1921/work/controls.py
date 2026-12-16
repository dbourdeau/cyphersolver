import random, solver, sys
ct = ''.join(c for l in open('transcription.txt') if not l.startswith('#') for c in l if c.isalpha())
body = ct[3:-3]
res = solver.solve(body, 'inv', 40, 1)
top = res[0][1]
used = set(body)
def same(k): return all(k[solver.A.index(c)] == top[solver.A.index(c)] for c in used)
print('TARGET best %.3f per letter; restarts reaching top key: %d/40' % (res[0][0]/len(body), sum(same(k) for s, k in res)))
best_null = -99
for seed in range(1000, 1020):
    l = list(body); random.Random(seed).shuffle(l); sh = ''.join(l)
    r = solver.solve(sh, 'inv', 40, seed)
    s = r[0][0]/len(sh); best_null = max(best_null, s)
    print('null', seed, '%.3f' % s, solver.apply(list(r[0][1]), sh)[:70])
print('BEST NULL %.3f  margin %.3f' % (best_null, res[0][0]/len(body) - best_null))
