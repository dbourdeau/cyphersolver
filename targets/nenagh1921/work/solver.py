"""Substitution solver for RIC letter ciphers, 1920-21.
Modes: 'inv'  - reciprocal (involutive) substitution, as described by Archer (BMH WS 819 p.18),
                Sharkey (WS 1100 p.9) and GHQ to Tipperary No.1, 22 Jan 1921 (IE-MA-CP-05-02-18 p.6);
       'gen'  - general monoalphabetic substitution (covers the 'double transposition' with two
                keywords that Archer describes, a product of two reciprocal alphabets).
Score: sum of log10 quadgram probabilities (quadgrams.json, floor for unseen).
Usage: python3 solver.py CIPHERTEXT MODE RESTARTS SEED [--strip 3]
"""
import json, math, random, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'quadgrams.json'))); Q = D['q']; FL = D['floor']
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def score(t):
    return sum(Q.get(t[i:i+4], FL) for i in range(len(t)-3))
def apply(key, ct):
    return ''.join(key[A.index(c)] for c in ct)
def rand_inv(rng):
    l = list(A); rng.shuffle(l); k = list(A)
    for i in range(0, 26, 2):
        a, b = A.index(l[i]), A.index(l[i+1]); k[a], k[b] = A[b], A[a]
    return k
def inv_move(k, rng):
    # re-pair four letters a-b, c-d -> a-c, b-d (or a-d, b-c); handles fixed points too
    k = k[:]
    x, y = rng.sample(range(26), 2)
    px, py = A.index(k[x]), A.index(k[y])
    if px == y:  # x,y are a pair: split into two fixed points
        k[x], k[y] = A[x], A[y]; return k
    # unpair x and y from partners, pair x with y, partners with each other
    k[px], k[py] = A[px], A[py]
    k[x], k[y] = A[y], A[x]
    if px != x and py != y:
        k[px], k[py] = A[py], A[px]
    return k
def gen_move(k, rng):
    k = k[:]; x, y = rng.sample(range(26), 2); k[x], k[y] = k[y], k[x]; return k
def climb(ct, mode, rng, iters=20000, T0=8.0):
    k = rand_inv(rng) if mode == 'inv' else (lambda l: (rng.shuffle(l), l)[1])(list(A))
    s = score(apply(k, ct)); best = (s, k)
    for i in range(iters):
        T = T0 * (1 - i/iters) + 0.05
        nk = inv_move(k, rng) if mode == 'inv' else gen_move(k, rng)
        ns = score(apply(nk, ct))
        if ns > s or rng.random() < math.exp((ns - s)/T):
            k, s = nk, ns
            if s > best[0]: best = (s, k)
    return best
def solve(ct, mode, restarts, seed):
    rng = random.Random(seed); res = []
    for r in range(restarts):
        s, k = climb(ct, mode, rng); res.append((s, ''.join(k)))
    res.sort(reverse=True); return res
if __name__ == '__main__':
    ct = sys.argv[1].upper(); mode = sys.argv[2]; R = int(sys.argv[3]); seed = int(sys.argv[4])
    strip = int(sys.argv[sys.argv.index('--strip')+1]) if '--strip' in sys.argv else 0
    body = ''.join(c for c in ct if c.isalpha())
    if strip: body = body[strip:-strip]
    res = solve(body, mode, R, seed)
    for s, k in res[:5]:
        print('%.2f %.3f %s %s' % (s, s/len(body), k, apply(k, body)))
