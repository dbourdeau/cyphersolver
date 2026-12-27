"""Leave one page out: a key derived by align.py from the other eight pages decodes the page left out; compared with its period decipherment.

    python3 heldout.py 38v        one page (about 20 s); pages 38v 39r 39v 40r 40v 41r 41v 42r 42v
Errors are letters to change, add or drop (u/v, i/j/y alike); words cut by the binding and abbreviations count as errors.
"""
import sys, os, collections, random, json
from align import load, fit
def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j-1] + (x != y)))
        p = q
    return p[-1]
f = lambda s: s.replace('v', 'u').replace('j', 'i').replace('y', 'i')
pages = load(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'key_source', 'feb_18_1742.tsv')); pg = sys.argv[1]
use = fit(collections.OrderedDict((k, v) for k, v in pages.items() if k != pg), iters=16)
key = {t: collections.Counter(s for _, s in L).most_common(1)[0][0] for t, L in use.items()}
def score(key):
    d = g = 0
    for ln, ts, gl in pages[pg]:
        s = ''.join(t if k == 'clear' else key.get(t, '') if k == 'code' else '' for k, t in ts)
        d += lev(f(s), f(gl)); g += len(gl)
    return d, g
n = sum(k == 'code' for _, ts, _ in pages[pg] for k, t in ts); kn = sum(k == 'code' and t in key for _, ts, _ in pages[pg] for k, t in ts)
d, g = score(key); r = random.Random(1); rs = []
for _ in range(20):
    v = list(key.values()); r.shuffle(v); rs.append(score(dict(zip(key, v)))[0])
print(json.dumps(dict(page=pg, codes=n, with_value=kn, gloss_letters=g, errors=d, shuffled_mean=sum(rs)/20, shuffled_best=min(rs))))
