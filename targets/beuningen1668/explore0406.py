"""EXPLORATORY, made after the planned measurement failed. Not a test.
One change: the setting 24, which both copies have in line 2, is kept from there to the end; other numbers under 28 are holes."""
import pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from measure0406 import A, load, merge, score, single

def keep24(seq):
    out, on = [], False
    for n, brk in seq:
        if n == 24 and not on: on = True; out.append((24, brk)); continue
        if not on: continue
        out.append((None if n is not None and n < 28 else n, brk))
    return out

a, b = load('copy0406_A.txt'), load('copy0406_B.txt')
for name, seq in (('consensus', merge(a, b)[0]), ('copy A alone', single(a)), ('copy B alone', single(b))):
    seq = keep24(seq); t, n, w = score(seq); rnd = random.Random(16680406); ctl = []
    for _ in range(200):
        z = list(A); rnd.shuffle(z); ctl.append(score(seq, ''.join(z))[0])
    sh = {(23 + s) % 24 + 1: score(seq, shift=s)[0] for s in range(1, 24)}
    best = max(sh, key=sh.get)
    print('%s: %d letter pairs, setting 24 %.3f; 200 shuffled alphabets: best %.3f, at or above %d; 23 other settings: best %.3f (setting %d), at or above %d'
          % (name, n, t, max(ctl), sum(c >= t for c in ctl), sh[best], best, sum(c >= t for c in sh.values())))
    print('  ' + w)
