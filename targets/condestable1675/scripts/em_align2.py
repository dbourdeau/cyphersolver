"""Monotone EM alignment of cipher tokens to plaintext letters (each token emits 0..LMAX letters).
Usage: python3 -I em_align.py PAIRS.json OUTPREFIX
PAIRS.json: list of {"tokens": [...], "plain": "letters"}.
Writes OUTPREFIX_viterbi.tsv (token, segment, pair, index) and OUTPREFIX_theta.tsv (token, segment, prob)."""
import sys, json, math, collections, unicodedata, re
import os
LMAX = int(os.environ.get('LMAX', '4'))
P0 = float(os.environ.get('P0', '0.2'))
LAM = float(os.environ.get('LAM', '0.5'))
import json as _j
SEED = _j.load(open(os.environ['SEED'])) if os.environ.get('SEED') else {}
def lenprior(l):
    return P0 if l == 0 else ([0, .25, .35, .25, .12][l] if l <= 4 else 0.02 * (0.75 ** (l - 5))) / (26 ** (l - 1))
def run(pairs, iters=40, band=220):
    # init theta: uniform per token over segments with length prior
    theta = collections.defaultdict(lambda: collections.defaultdict(float))
    def th(c, s):
        d = theta.get(c)
        if it == 0 and c in SEED:
            return 0.9 if s == SEED[c] else 0.1 * lenprior(len(s))
        if d is None or it == 0:
            return lenprior(len(s))
        return d.get(s, 0.0) + LAM * lenprior(len(s)) / norms.get(c, 1.0)
    global it
    norms = {}
    for it in range(iters):
        counts = collections.defaultdict(lambda: collections.defaultdict(float))
        tot_ll = 0
        for pr in pairs:
            T, P = pr['tokens'], pr['plain']
            N, M = len(T), len(P)
            r = M / N
            lo = lambda i: max(0, int(i * r) - band)
            hi = lambda i: min(M, int(i * r) + band)
            alpha = [dict() for _ in range(N + 1)]
            alpha[0][0] = 1.0
            scale = [1.0] * (N + 1)
            for i in range(1, N + 1):
                c = T[i - 1]
                a = {}
                prev = alpha[i - 1]
                for j in range(lo(i), hi(i) + 1):
                    v = 0.0
                    for l in range(0, min(LMAX, j) + 1):
                        pv = prev.get(j - l)
                        if pv:
                            v += pv * th(c, P[j - l:j])
                    if v > 0:
                        a[j] = v
                s = sum(a.values()) or 1e-300
                for j in a:
                    a[j] /= s
                alpha[i] = a
                scale[i] = s
            if M not in alpha[N]:
                print('pair failed to reach end', file=sys.stderr)
                continue
            tot_ll += sum(math.log(x) for x in scale[1:]) + math.log(alpha[N][M])
            zz = alpha[N][M]
            beta = [dict() for _ in range(N + 1)]
            beta[N][M] = 1.0
            for i in range(N, 0, -1):
                c = T[i - 1]
                b = {}
                for j, bv in beta[i].items():
                    for l in range(0, min(LMAX, j) + 1):
                        k = j - l
                        av = alpha[i - 1].get(k)
                        if av is None:
                            continue
                        t = th(c, P[k:j])
                        b[k] = b.get(k, 0.0) + bv * t / scale[i]
                        # posterior of segment
                        post = av * t * bv / scale[i] / zz
                        if post > 1e-9:
                            counts[c][P[k:j]] += post
                beta[i - 1] = b
            # normalise posteriors per position: alpha*beta at each i sums to alpha[N][M]-ish; divide
            z = alpha[N][M]
        # M step with light smoothing
        newt = {}
        for c, d in counts.items():
            tot = sum(d.values())
            newt[c] = {s: v / (tot + LAM) for s, v in d.items()}
            norms[c] = (tot + LAM)
        theta.clear(); theta.update(newt)
        print(f'iter {it} loglik {tot_ll:.1f}', file=sys.stderr)
    return theta
def viterbi(pairs, theta):
    out = []
    for pi, pr in enumerate(pairs):
        T, P = pr['tokens'], pr['plain']
        N, M = len(T), len(P)
        r = M / N; band = 260
        best = [dict() for _ in range(N + 1)]
        best[0][0] = (0.0, None)
        for i in range(1, N + 1):
            c = T[i - 1]; d = theta.get(c, {})
            for j in range(max(0, int(i * r) - band), min(M, int(i * r) + band) + 1):
                bv = None
                for l in range(0, min(LMAX, j) + 1):
                    p = best[i - 1].get(j - l)
                    if p is None:
                        continue
                    t = d.get(P[j - l:j], 0) + 1e-3 * lenprior(l)

                    v = p[0] + math.log(t)
                    if bv is None or v > bv[0]:
                        bv = (v, j - l)
                if bv:
                    best[i][j] = bv
        j = M; segs = []
        if M not in best[N]:
            print('viterbi failed', pi, file=sys.stderr); continue
        for i in range(N, 0, -1):
            k = best[i][j][1]
            segs.append((T[i - 1], P[k:j], pi, i - 1, k))
            j = k
        out.extend(reversed(segs))
    return out
if __name__ == '__main__':
    pairs = json.load(open(sys.argv[1]))
    iters = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    theta = run(pairs, iters)
    vit = viterbi(pairs, theta)
    with open(sys.argv[2] + '_viterbi.tsv', 'w') as f:
        for t, s, pi, i, k in vit:
            f.write(f'{t}\t{s}\t{pi}\t{i}\t{k}\n')
    with open(sys.argv[2] + '_theta.tsv', 'w') as f:
        for c in sorted(theta, key=lambda x: (len(x), x)):
            for s, v in sorted(theta[c].items(), key=lambda x: -x[1])[:4]:
                if v > 0.05:
                    f.write(f'{c}\t{s}\t{v:.3f}\n')
