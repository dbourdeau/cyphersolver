"""*301 and final-vowel checks on data/corpus.json (1 Jan 2027). Run from targets/lineara with PYTHONUTF8=1."""
import json, random, re
from collections import Counter
c = json.load(open('data/corpus.json', encoding='utf8'))
W = [(r['name'], w) for r in c for w in r['transliteratedWords'] if '-' in w and re.fullmatch(r'[A-Z0-9*₂₃\-]+', w)]
S = {tuple(w.split('-')) for _, w in W}
print('*301-WA in', len({n for n, w in W if '*301-WA' in w}), 'records:', sorted({(n, w) for n, w in W if '*301-WA' in w}))
sw = [w for w in S if '*301' in w and tuple('NA' if x == '*301' else x for x in w) in S]
print('*301/NA swap pairs:', sw, '; in words of 3+ signs:', [w for w in sw if len(w) > 2])
v = lambda s: s[-1] if re.fullmatch(r'[DJKMNPQRSTWZ]?[AEIOU]', s) else None
T = [w for w in sorted(S) if len(w) >= 3]
for name, q in (('final', Counter(v(w[-1]) for w in T if v(w[-1]))), ('non-final', Counter(v(x) for w in T for x in w[:-1] if v(x)))):
    print(name, sum(q.values()), {k: round(100 * n / sum(q.values()), 1) for k, n in sorted(q.items())})
P = [(v(w[-2]), v(w[-1])) for w in T if v(w[-1]) and v(w[-2])]
real, b, null = sum(x == y for x, y in P), [y for _, y in P], []
random.seed(1)
for _ in range(5000):
    random.shuffle(b); null.append(sum(x == y for (x, _), y in zip(P, b)))
print('final vowel repeats the one before:', real, 'of', len(P), 'chance', round(sum(null) / 5000, 1))
