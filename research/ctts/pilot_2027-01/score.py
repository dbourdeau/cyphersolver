"""Sign error rate of a transcription against a reference in another notation.

  python score.py REF.txt HYP.txt [HYP2.txt]      one manuscript line per text line, signs separated by spaces

The map from hypothesis types to reference types is learned by aligning, counting, and aligning again. Several
hypothesis types may map to one reference type; one hypothesis type maps to one reference type only, so a merged pair of
signs costs errors. With two hypotheses, also prints the difference and a 95% interval from resampled lines.
"""
import random
import sys
from collections import Counter, defaultdict


def align(ref, hyp, cost):
    """Least-cost pairs (r, h); None marks a gap. Gap cost 1."""
    n, m = len(ref), len(hyp)
    D = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        D[i][0] = i
    for j in range(1, m + 1):
        D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i-1][j-1] + cost(ref[i-1], hyp[j-1]), D[i-1][j] + 1, D[i][j-1] + 1)
    out, i, j = [], n, m
    while i or j:
        if i and j and abs(D[i][j] - D[i-1][j-1] - cost(ref[i-1], hyp[j-1])) < 1e-9:
            i -= 1; j -= 1; out.append((ref[i], hyp[j]))
        elif i and abs(D[i][j] - D[i-1][j] - 1) < 1e-9:
            i -= 1; out.append((ref[i], None))
        else:
            j -= 1; out.append((None, hyp[j]))
    return out[::-1]


def learn(refs, hyps, rounds=12):
    """Start from position in the line (soft counts), then iterate alignment."""
    soft = defaultdict(Counter); nr = Counter(); nh = Counter()
    for r, h in zip(refs, hyps):
        nr.update(r); nh.update(h)
        for j, b in enumerate(h):
            c = (j + .5) * len(r) / len(h)
            for i in range(max(0, int(c) - 3), min(len(r), int(c) + 4)):
                soft[b][r[i]] += 1 / (1 + abs(i + .5 - c))
    sim = {b: {a: 2 * v / (nr[a] + nh[b]) for a, v in soft[b].items()} for b in soft}
    mp = None
    for _ in range(rounds):
        top = {b: max(s.values()) for b, s in sim.items()}
        cost = lambda a, b: 1 - 0.95 * sim.get(b, {}).get(a, 0) / top[b] if b in top else 1
        cnt = defaultdict(Counter)
        for r, h in zip(refs, hyps):
            for a, b in align(r, h, cost):
                if a and b:
                    cnt[b][a] += 1
        sim = {b: {a: v / sum(c.values()) for a, v in c.items()} for b, c in cnt.items()}
        new = {b: max(sorted(c), key=lambda a: c[a]) for b, c in cnt.items()}
        if new == mp:
            break
        mp = new
    return mp


def errors(refs, hyps, mp):
    """Per line: (wrong, missing, extra, signs in reference)."""
    out = []
    for r, h in zip(refs, hyps):
        h = [mp.get(b, '#' + b) for b in h]
        p = align(r, h, lambda a, b: 0 if a == b else 1)
        out.append((sum(1 for a, b in p if a and b and a != b), sum(1 for a, b in p if b is None),
                    sum(1 for a, b in p if a is None), len(r)))
    return out


def rate(rows):
    return sum(sum(r[:3]) for r in rows) / sum(r[3] for r in rows)


def interval(x, y, n=4000, seed=1):
    """95% interval of rate(x) - rate(y), resampling lines in pairs."""
    R = random.Random(seed); k = range(len(x)); d = []
    for _ in range(n):
        s = [R.choice(k) for _ in k]
        d.append(rate([x[i] for i in s]) - rate([y[i] for i in s]))
    d.sort()
    return d[int(.025 * n)], d[int(.975 * n)]


def read(p):
    L = [l.split('#')[0].split() if l.startswith('#') else l.split() for l in open(p, encoding='utf-8')]
    return [l for l in L if l]


def main():
    ref = read(sys.argv[1]); res = []
    for p in sys.argv[2:4]:
        hyp = read(p)
        if len(hyp) != len(ref):
            sys.exit(f'{p}: {len(hyp)} lines, reference has {len(ref)}')
        mp = learn(ref, hyp); rows = errors(ref, hyp, mp); res.append(rows)
        w, m, e, n = (sum(r[i] for r in rows) for i in range(4))
        print(f'{p}: {100 * rate(rows):.1f}% ({w} wrong, {m} missing, {e} extra, of {n}); '
              f'extra types {len(mp) - len(set(mp.values()))}')
    if len(res) == 2:
        lo, hi = interval(*res)
        print(f'difference {100 * (rate(res[0]) - rate(res[1])):+.1f} points, 95% {100 * lo:+.1f} to {100 * hi:+.1f}')


if __name__ == '__main__':
    main()
