"""Structured-nonsense control for calib.py: order-1 and order-2 Markov chains trained on the Book XVII transcription
itself (reversed direction), solved with the Arabic rasm model. Scores as good as the text mean the solve score
reflects only local sign habits."""
import sys, random, collections
sys.argv = sys.argv[:1]; sys.path.insert(0, 'targets/sacromonte17')
import solve, stats
seq = [t for l in stats.load() for t in l[::-1] if t != '#']; n = len(seq); types = sorted(set(seq))
best = lambda s: max((solve.anneal(s, types) for _ in range(4)), key=lambda x: x[0])
for k in (1, 2):
    nxt = collections.defaultdict(list)
    for i in range(n - k): nxt[tuple(seq[i:i + k])].append(seq[i + k])
    out = seq[:k]
    while len(out) < n:
        c = nxt.get(tuple(out[-k:]))
        out.append(random.choice(c) if c else random.choice(seq))
    print('markov order', k, 'per-sign %.3f' % (best(out)[0] / n), flush=True)
