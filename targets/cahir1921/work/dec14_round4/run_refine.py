"""Frozen refinement test (round 4, v2). Low-temperature Playfair annealing started from the best candidate square of
run_bt.py (every restart from that square). Usage: python3 run_refine.py plants | target | controls"""
import sys, os, random, subprocess, pf, run_bt
R, IT, T0 = 20, 300000, 2.0
def refine(ct, start, seed):
    o = subprocess.run(['./pfsa_refine', 'quad.bin', str(seed), str(R), str(IT), str(T0), ct], capture_output=True, text=True,
                       env=dict(os.environ, START=start)).stdout
    r = sorted((l.split() for l in o.split('\n') if l), key=lambda x: -float(x[0]))
    n = sum(1 for x in r if abs(float(x[0]) - float(r[0][0])) < 1e-4)
    return float(r[0][0]), r[0][1], n
def swaps(sq, k, rng):
    s = list(sq)
    for _ in range(k):
        i, j = rng.sample(range(25), 2); s[i], s[j] = s[j], s[i]
    return ''.join(s)
if __name__ == '__main__':
    w = sys.argv[1]
    if w == 'target':
        c = run_bt.o4(); s0, w0, sq0 = run_bt.test(c)[0]
        s, sq, n = refine(c, sq0, 1); print('start %s %.3f -> %.3f (restarts at top %d)' % (w0, s0, s, n)); print(sq); print(pf.decrypt(sq, c))
    elif w == 'plants':
        pts = [l.strip() for l in open('../nenagh1921/plants.txt') if l.strip()]; rng = random.Random(1217); hits = 0
        for i in range(8):
            sq = ''.join(rng.sample(pf.A25, 25)); p = pf.prep(pts[i])[:54]; c = pf.encrypt(sq, p)
            st = swaps(sq, 3 + i % 3, rng); s, bsq, n = refine(c, st, 50 + i); ok = pf.decrypt(bsq, c) == p; hits += ok
            print(i, 'swaps', 3 + i % 3, ok, '%.3f' % s)
        print('RECALL', hits, '/ 8')
    elif w == 'controls':
        c = run_bt.o4(); best = -99
        for seed in range(9200, 9210):
            l = list(c); random.Random(seed).shuffle(l); sh = ''.join(l); s0, w0, sq0 = run_bt.test(sh)[0]
            s, sq, n = refine(sh, sq0, seed); best = max(best, s); print('null', seed, '%.3f -> %.3f' % (s0, s), flush=True)
        print('BEST NULL %.3f' % best)
