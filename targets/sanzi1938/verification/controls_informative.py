"""Informative controls added AFTER the frozen run (not pre-registered): which characters the control keys
reproduce, and whether any control key reproduces a whole example. See NOTES.md."""
import os, sys, random, collections
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import decode as D
key, ex, tw = D.load()
rnd = random.Random(1938)
pos = collections.Counter(); whole = 0; n = 0
for _ in range(1000):
    rows = key['rows'][:]; rnd.shuffle(rows)
    cols = []
    for _c in range(7):
        perm = key['rows'][:]; rnd.shuffle(perm); cols.append({r: str(d) for d, r in enumerate(perm)})
    for e in ex:
        _g, t = D.plain(D.quotient(e, key, rows, cols), key['divisor'], e['remainder'], tw)
        n += 1; whole += t == e['clear']
        for i, (a, b) in enumerate(zip(t, e['clear'])):
            if a == b: pos[(e['n'], i + 1)] += 1
print('shuffled tables: whole examples reproduced', whole, 'of', n)
print('matches by (example, character position):', dict(sorted(pos.items())))
dw = 0; dpos = collections.Counter()
for d in range(9000, 9999):
    for e in ex:
        _g, t = D.plain(D.quotient(e, key), d, e['remainder'], tw)
        dw += t == e['clear']
        for i, (a, b) in enumerate(zip(t, e['clear'])):
            if a == b: dpos[(e['n'], i + 1)] += 1
print('wrong divisors: whole examples reproduced', dw, 'of', 999 * 3)
print('matches by (example, character position):', dict(sorted(dpos.items())))
