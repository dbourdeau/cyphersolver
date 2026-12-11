"""Constraint search: find sign->letter keys (with nulls) under which each glossed run contains, as a contiguous
window with nulls dropped, its gloss text. A token decodes to one letter or to '' (null); a token may also stand for
a doubled letter (ll, ss, tt, ...). Prints every consistent key (up to a limit), most constrained first.
Usage: python gloss_csp.py glosses.txt
glosses.txt lines: <gloss letters> | <cipher tokens>
"""
import sys

pairs = []
for l in open(sys.argv[1], encoding='utf-8'):
    if not l.strip() or l.startswith('#'):
        continue
    g, c = l.split('|')
    pairs.append((g.strip().replace(' ', ''), c.split()))
pairs.sort(key=lambda p: -len(p[0]))
LIMIT = int(sys.argv[2]) if len(sys.argv) > 2 else 200
MAXNULL = 4  # nulls allowed inside one window
results = []


def align(gl, toks, key, gi, ti, nnull, out):
    """Align gloss gl[gi:] to toks[ti:] (window may end anywhere). Yields extended keys."""
    if gi == len(gl):
        out.append(dict(key))
        return
    if ti == len(toks):
        return
    t = toks[ti]
    v = key.get(t)
    if v is None:
        # try null
        if nnull < MAXNULL:
            key[t] = ''
            align(gl, toks, key, gi, ti + 1, nnull + 1, out)
            del key[t]
        # try single letter
        ch = gl[gi]
        if ch not in [key[k] for k in key if key[k] == ch and False]:
            key[t] = ch
            align(gl, toks, key, gi + 1, ti + 1, nnull, out)
            del key[t]
        # doubled letter
        if gi + 1 < len(gl) and gl[gi + 1] == ch:
            key[t] = ch + ch
            align(gl, toks, key, gi + 2, ti + 1, nnull, out)
            del key[t]
    else:
        if v == '':
            align(gl, toks, key, gi, ti + 1, nnull, out)
        elif gl.startswith(v, gi):
            align(gl, toks, key, gi + len(v), ti + 1, nnull, out)


def search(pi, key):
    if len(results) >= LIMIT:
        return
    if pi == len(pairs):
        results.append(dict(key))
        return
    gl, toks = pairs[pi]
    seen = set()
    for s in range(len(toks)):
        # window must start on a non-null letter matching gl[0]
        out = []
        align(gl, toks, dict(key), 0, s, 0, out)
        for k in out:
            sig = tuple(sorted(k.items()))
            if sig in seen:
                continue
            seen.add(sig)
            search(pi + 1, k)


search(0, {})
print(len(results), 'consistent keys (limit', LIMIT, ')')
for k in results[:30]: print(' '.join(f'{t}={v or "_"}' for t,v in sorted(k.items())))
from collections import Counter
cnt = Counter()
for k in results:
    for t, v in k.items():
        cnt[(t, v)] += 1
by = {}
for (t, v), n in cnt.items():
    by.setdefault(t, []).append((n, v if v else '_'))
for t in sorted(by, key=lambda t: -max(by[t])[0]):
    print(t, sorted(by[t], reverse=True)[:4])
