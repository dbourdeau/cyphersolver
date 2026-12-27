"""Frozen measurement for view 546, second pass (prereg0406b.md). Consensus of two new blind copies, no number changed.
Usage: python measure0406b.py   (needs measure0406.py, explore0406.py's rule as keep24, bigrams_nl.tsv, copy0406b_A.txt, copy0406b_B.txt)"""
import pathlib, random, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from measure0406 import A, load, merge, score

MARGIN = ('trevor seer inclineert koning tegemoet gaen resolutelijck niet twijfelt ordres auctoriseeren haer gelijcke '
          'last geven resident keijser spanjen sluijten').split()

def fold(w):
    w = w.replace('ij', 'y').replace('j', 'i').replace('u', 'v').replace('w', 'v')
    return re.sub(r'(a)a|(e)e', lambda m: m.group(1) or m.group(2), w)

def keep24(seq):
    out, on = [], False
    for n, brk in seq:
        if n == 24 and not on: on = True; out.append((24, brk)); continue
        if not on: continue
        out.append((None if n is not None and n < 28 else n, brk))
    return out

def passages(seq):
    out = []
    for n, brk in seq:
        if n is not None and n <= 24: out.append([])
        if out: out[-1].append((n, brk))
    return out

def margin_hits(text):
    # settings inside a word are removed so that the word stays whole
    words = [fold(w) for w in re.sub(r'<\d+>', '', text).split()]
    hit = []
    for m in MARGIN:
        f = fold(m)
        if any(f[i:i + 4] in w for i in range(len(f) - 3) for w in words) or (len(f) < 4 and f in words): hit.append(m)
    return hit

def test(name, seq):
    t, n, text = score(seq); rnd = random.Random(16680407); ctl, mh = [], []
    for _ in range(1000):
        z = list(A); rnd.shuffle(z); s, _, w = score(seq, ''.join(z)); ctl.append(s); mh.append(len(margin_hits(w)))
    sh = [score(seq, shift=s)[0] for s in range(1, 24)]
    h = margin_hits(text)
    print('%s: %d letter pairs, %.3f; 1000 shuffled alphabets: best %.3f, at or above %d; 23 other settings: best %.3f, at or above %d'
          % (name, n, t, max(ctl), sum(c >= t for c in ctl), max(sh), sum(c >= t for c in sh)))
    print('  margin words found: %d of %d (%s); shuffled alphabets: best %d, at or above %d'
          % (len(h), len(MARGIN), ' '.join(h), max(mh), sum(c >= len(h) for c in mh)))
    print('  ' + text)

if __name__ == '__main__':
    M, same = merge(load('copy0406b_A.txt'), load('copy0406b_B.txt'))
    print('numbers aligned %d, the same in both copies %d (%d%%)' % (len(M), same, 100 * same // len(M)))
    test('H1, setting 24 to the end', keep24(M))
    test('H2, every number 1-24 sets', M)
    for i, p in enumerate(passages(M), 1):
        k = p[0][0]; r = {(k - 1 + s) % 24 + 1: score(p, shift=s)[0] for s in range(24)}
        o = sorted(r, key=r.get, reverse=True)
        print('passage %d: stated setting %d scores %.3f, rank %d of 24; next best setting %d with %.3f; setting 24 has %.3f'
              % (i, k, r[k], o.index(k) + 1, [x for x in o if x != k][0], r[[x for x in o if x != k][0]], r[24]))
