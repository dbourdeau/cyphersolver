"""Measure announced in protocol_fr.md. Usage: python3 -B measure.py (run once)."""
import os, random, sys
from collections import defaultdict, Counter
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from bruyninx_rule import decode
T = {}; cur = None
for l in open(os.path.join(H, 'copy_numbers.txt')):
    if l.startswith('#'): cur = l[1:].strip(); T[cur] = []
    else: T[cur] += [int(x.rstrip('?')) for x in l.split()]
# expected letters in order; * = not a letter (null or code word). i = j = y, u = v.
# ij/y is one number after e or u: 'dispariteyt', 'uytslach', 'onseeckerheyt'.
E = {'A': list('*dedispariteituansentimentenonderde*isoorsaeckedatdenuitslach'),
     'B': list('inonseeckerheitfluctueert')}
norm = lambda c: {'y': 'i', 'j': 'i', 'v': 'u'}.get(c, c)
for p in 'AB': print(p, 'numbers', len(T[p]), 'expected', len(E[p]))
assert all(len(T[p]) == len(E[p]) for p in 'AB')
print('\n1. Rule of bruyninx1672')
for p in 'AB':
    best = []
    for s in [None] + list(range(24)):
        if s is None: out, _ = decode([str(n) for n in T[p]])
        else: out = [decode([str(n)], setting=s)[0][0] if n >= 28 else None for n in T[p]]
        best.append((sum(bool(o) and norm(o) == e for o, e in zip(out, E[p])), 'as written' if s is None else 'setting %d' % (s+1)))
    print(p, 'as written: %d of %d' % (best[0][0], len(T[p])), '| best forced setting: %d of %d (%s)' % (max(best[1:])[0], len(T[p]), max(best[1:])[1]),
          '| numbers from 28 up: %d' % sum(n >= 28 for n in T[p]))
print('\n2. Key from passage A')
V = defaultdict(Counter)
for n, e in zip(T['A'], E['A']): V[n][e] += 1
for n in sorted(V): print(n, dict(V[n]))
K = {n: c.most_common(1)[0][0] for n, c in V.items() if c.most_common(1)[0][0] != '*'}
sc = lambda k: sum(k.get(n) == e for n, e in zip(T['B'], E['B']))
print('A consistent: %d of %d letters' % (sum(K.get(n) == e for n, e in zip(T['A'], E['A']) if e != '*'), sum(e != '*' for e in E['A'])))
print('B with key A: %d of %d' % (sc(K), len(T['B'])), ''.join(K.get(n, '.') for n in T['B']))
print('misses:', [(i+1, n, e, K.get(n)) for i, (n, e) in enumerate(zip(T['B'], E['B'])) if K.get(n) != e])
r = random.Random(364); ks = list(K); S = []
for _ in range(200):
    v = list(K.values()); r.shuffle(v); S.append(sc(dict(zip(ks, v))))
print('200 shuffled keys: mean %.2f, best %d of %d' % (sum(S)/200, max(S), len(T['B'])))
print('\n3. Letter of 6/16 January 1672 (inv. 2036, transcription.txt of bruyninx1672)')
J = [435,432,509,437,9,94,88,76,55,56,28,57,58,89,90,52,60,61,78,42,57,89,41,45,80,30,88,34,32,90,88,55,28,79,83,49,52,84,46,34,67,46,37,88,791,1148,725,268]
seen = set(T['A']) | set(T['B'])
print('numbers', len(J), '| values in the page key:', sorted(n for n in set(J) if n in K), '| above 99 shared:', sorted(n for n in set(J) & seen if n > 99))
print('its letters with the page key:', ''.join(K.get(n, '.') for n in J if n < 100))
