import random, sys, solver
A = solver.A
def enc(pt, key): return ''.join(key[A.index(c)] for c in pt)
def compose(k1, k2): return [k2[A.index(k1[i])] for i in range(26)]
rng = random.Random(1921)
pts = [l.strip() for l in open('plants.txt') if l.strip()]
out = []
for mode in ('inv', 'gen'):
    ok = 0
    for i, pt in enumerate(pts):
        k = solver.rand_inv(rng) if mode == 'inv' else compose(solver.rand_inv(rng), solver.rand_inv(rng))
        ct = ''.join(rng.choice(A) for _ in range(3)) + enc(pt, k) + ''.join(rng.choice(A) for _ in range(3))
        body = ct[3:-3]
        res = solver.solve(body, mode, 12, 100 + i)
        dec = solver.apply(list(res[0][1]), body)
        acc = sum(a == b for a, b in zip(dec, pt)) / len(pt)
        ok += acc >= 0.9
        print(mode, i, len(pt), '%.2f' % acc, '%.3f' % (res[0][0]/len(body)), dec[:60])
    print('RECALL', mode, ok, '/', len(pts))
