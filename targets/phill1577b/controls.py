"""All 120 ways of giving the five vowel values to the five vowel signs, by letter score. Run from this folder: python3 controls.py
nt_counts.tsv holds the letter pairs and triples of Matthew, Luke and Acts in Greek (PerseusDL canonical-greekLit, tlg0031), respelled by sound
(ου = U; ει, οι, η, υ = ι; αι = ε; ω = ο), without accents or spaces."""
import itertools, math, pathlib
from decode import SIGNS, KEY, VOWELS
H = pathlib.Path(__file__).resolve().parent
N = {k: int(n) for k, n in (l.split('\t') for l in (H/'nt_counts.tsv').read_text(encoding='utf-8').splitlines() if l[0] != '#')}
V = len({ch for k in N for ch in k})
def score(s): return sum(math.log((N.get(s[i:i+3], 0) + .1) / (N.get(s[i:i+2], 0) + .1 * V)) for i in range(len(s) - 2)) / (len(s) - 2)
T = list(SIGNS.values()); n = sum(map(len, T)); TRUE = ('α', 'ι', 'ο', 'U', 'ε')
res = []
for p in itertools.permutations(TRUE):
    k = {**KEY, **dict(zip(VOWELS, p))}
    res.append((sum(score(''.join(k.get(t, t) for t in g)) * len(g) for g in T) / n, p))
res.sort(reverse=True)
print(n, 'signs;', len(res), 'orders of the values of', ' '.join(VOWELS), '(U = ου)')
for s, p in res[:5]: print('%.3f' % s, ' '.join(p))
print('place of the order used:', [p for _, p in res].index(TRUE) + 1)
