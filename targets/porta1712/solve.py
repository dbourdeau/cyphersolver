"""Ciphertext-only attack on transcription.txt: one letter per figure, no crib, no word division.

Hill climbing with restarts on the project's Latin letter model ('la', order 4, no spaces).
Also scores the cabinet table no. 172 of the same volume as a frozen key, and runs the same
attack on shuffled figures as a control.

    python solve.py
"""
import pathlib, random, re, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
from lang import lm
M = lm.load('la', spaces=False)

def figures():
    runs = []
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip(): continue
        body = line[3:]
        for i, part in enumerate(re.split(r'\[[^\]]*\]', body)):
            f = [int(x) for x in part.split()]
            if i == 0 and runs and not body.startswith('['): runs[-1] += f
            else: runs.append(f)
    return [r for r in runs if r]

ALPHA = 'abcdefghilmnopqrstuxz'
# pale third row of the table no. 172 (Polish alphabet; 15 k, 29 w and 31 y kept as they stand)
TABLE172 = dict(zip(range(1, 35), 'a a a b c c d e e f f g h i k l l m n o p q r s s s t u w x y z _ n'.split()))

def score(runs, key):
    t = ''.join(key[x] for r in runs for x in r).replace('_', '')
    return M.per_char(t)

def climb(seq, seed, iters=14000):
    rng = random.Random(seed)
    syms = sorted(set(seq)); pos = {s: i for i, s in enumerate(syms)}
    arr = np.array([pos[x] for x in seq])
    code = {c: int(M.encode(c)[0]) for c in ALPHA}
    pool = list(ALPHA); rng.shuffle(pool)
    val = np.array([code[c] for c in pool])            # first len(syms) are in use, the rest spare
    n = len(syms)
    best = cur = M.score_idx(val[:n][arr]); bestv = val.copy()
    for k in range(iters):
        T = .12 * (1 - k / iters) + 1e-4
        i, j = rng.randrange(n), rng.randrange(len(val))
        if i == j: continue
        val[i], val[j] = val[j], val[i]
        s = M.score_idx(val[:n][arr])
        if s >= cur or rng.random() < np.exp((s - cur) / T * 2): 
            cur = s
            if s > best: best, bestv = s, val.copy()
        else: val[i], val[j] = val[j], val[i]
    inv = {v: c for c, v in code.items()}
    return best, {s: inv[int(bestv[pos[s]])] for s in syms}

if __name__ == '__main__':
    runs = figures(); seq = [x for r in runs for x in r]
    print(len(seq), 'figures,', len(set(seq)), 'different,', len(runs), 'passages')
    print('frozen table no. 172: %.3f' % score(runs, TABLE172), ''.join(TABLE172[x] for x in seq[:60]))
    res = sorted((climb(seq, s) for s in range(8)), key=lambda r: -r[0])
    print('solver, 8 starts:', ' '.join('%.3f' % (r[0] / len(seq)) for r in res))
    b, key = res[0]
    print('key:', ' '.join(f'{k}={v}' for k, v in key.items()))
    for r in runs: print('  ', ''.join(key[x] for x in r))
    rng = random.Random(1712); c = []
    for s in range(8):
        q = seq[:]; rng.shuffle(q); c.append(max(climb(q, s * 10 + d)[0] for d in range(2)))
    print('shuffled figures, 8 texts:', ' '.join('%.3f' % (x / len(seq)) for x in sorted(c, reverse=True)))
