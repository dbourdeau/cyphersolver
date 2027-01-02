# -*- coding: utf-8 -*-
"""Control for anneal.py: a real 37-letter Russian sentence encoded in the same
free-keyword design with a random keyword is given to the same solver.

Run: python anneal_control.py > anneal_control_output.txt
"""
import sys, math, random, os

sys.stdout.reconfigure(encoding='utf-8')
H = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(H, 'anneal.py'), encoding='utf-8').read().split('def run(')[0])

A = A35
nums_pattern = slip[1:]
toks = [(int(t.split('/')[0]), int(t.split('/')[1])) for t in nums_pattern]
nums = sorted(set(a for a, b in toks))
src = norm(' '.join(corp))
start = len(src) // 3
plain = src[start:start + len(toks)]
print('control plain:', plain, 'score', round(score_text(plain), 3))
rnd = random.Random(42)
base_true = {n: rnd.choice(A) for n in nums}


def decode(base, toks):
    out = []
    for n, m in toks:
        i = A.index(base[n]) + m - 1
        out.append(A[i] if i < len(A) else '?')
    return ''.join(out)


adj = []
okc = 0
for (n, m), p in zip(toks, plain):
    d = A.index(p) - A.index(base_true[n]) + 1
    if d >= 1 and A.index(p) < len(A):
        adj.append((n, d))
        okc += 1
    else:
        adj.append((n, m))
print('encodable letters', okc, 'of', len(toks), 'decode check:', decode(base_true, adj) == plain)


def run2(A, toks, iters=60000, restarts=6, seed=0):
    nums = sorted(set(a for a, b in toks))
    best_all = None
    for r in range(restarts):
        rnd2 = random.Random(seed + r)
        base = {n: rnd2.choice(A) for n in nums}

        def sc(base):
            t = decode(base, toks)
            pen = t.count('?')
            return score_text(t.replace('?', 'а')) - 0.3 * pen

        cur = sc(base)
        best = cur
        bb = dict(base)
        for it in range(iters):
            Temp = 1.2 * (1 - it / iters) + 0.02
            n = rnd2.choice(nums)
            old = base[n]
            base[n] = rnd2.choice(A)
            new = sc(base)
            if new >= cur or rnd2.random() < math.exp((new - cur) / Temp):
                cur = new
                if new > best:
                    best = new
                    bb = dict(base)
            else:
                base[n] = old
        t = decode(bb, toks)
        if best_all is None or best > best_all[0]:
            best_all = (best, t)
    return best_all


res = run2(A, adj, iters=60000, restarts=6, seed=5)
print('SA on control: %.3f %s' % res)
print('true base:', ''.join(base_true[n] for n in nums))
