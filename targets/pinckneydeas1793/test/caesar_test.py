"""Score all Caesar shifts of the two printed cipher lines of CCP to Thomas Pinckney, 16 Apr 1793 (see TEST_PLAN.md)."""
import math, random, sys
L = {'line1': 'yluj lgld lu eru zdu zlwk hqjoqg', 'line2': 'rlu sxleu wxerew jsu riyxuepmrc'}
F = dict(zip('abcdefghijklmnopqrstuvwxyz', [8.2,1.5,2.8,4.3,12.7,2.2,2.0,6.1,7.0,.15,.77,4.0,2.4,6.7,7.5,1.9,.095,6.0,6.3,9.1,2.8,.98,2.4,.15,2.0,.074]))
W = set(w.strip().lower() for w in open('/usr/share/dict/words') if len(w.strip()) >= 2 and w.strip().isalpha())
def near(w):
    if w in W: return True
    a = 'abcdefghijklmnopqrstuvwxyz'
    for i in range(len(w)+1):
        for c in a:
            if w[:i]+c+w[i:] in W: return True
            if i < len(w) and w[:i]+c+w[i+1:] in W: return True
        if i < len(w) and w[:i]+w[i+1:] in W and len(w) > 2: return True
    return False
def dec(s, m): return ''.join(m.get(c, c) for c in s)
def scores(s, m):
    t = dec(s, m); ll = sum(math.log(F[c]/100) for c in t if c.isalpha())
    return ll, sum(near(w) for w in t.split()), t
for name, s in L.items():
    rows = []
    for k in range(26):
        m = {chr(97+i): chr(97+(i-k) % 26) for i in range(26)}
        rows.append((k,) + scores(s, m))
    print(name, s)
    for k, ll, nw, t in sorted(rows, key=lambda r: (-r[2], -r[1]))[:5]:
        print(f'   shift {k:2d}: words near English {nw}/{len(s.split())}, letter log-lik {ll:.1f}: {t}')
    best = max(rows, key=lambda r: (r[2], r[1]))
    random.seed(1793); hit = 0
    for _ in range(1000):
        p = list('abcdefghijklmnopqrstuvwxyz'); random.shuffle(p)
        if scores(s, dict(zip('abcdefghijklmnopqrstuvwxyz', p)))[1] >= best[2]: hit += 1
    print(f'   random keys reaching {best[2]} words near English: {hit}/1000')
