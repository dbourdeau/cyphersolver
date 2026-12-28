"""Two counts on f. 73v against 200 shuffled alphabets. Run from this folder: python3 controls.py
nt_counts.tsv holds the letter pairs and triples of Matthew, Luke and Acts in Greek (PerseusDL canonical-greekLit, tlg0031), without accents or spaces."""
import math, pathlib, random
from decode import SIGNS, KEY
H = pathlib.Path(__file__).resolve().parent
N = {k: int(n) for k, n in (l.split('\t') for l in (H/'nt_counts.tsv').read_text(encoding='utf-8').splitlines() if l[0] != '#')}
V = len({ch for k in N for ch in k})
def score(s): return sum(math.log((N.get(s[i:i+3], 0) + .1) / (N.get(s[i:i+2], 0) + .1 * V)) for i in range(len(s) - 2)) / (len(s) - 2)
A, B = SIGNS['73v.A1'] + SIGNS['73v.A2'], SIGNS['73v.B1'] + SIGNS['73v.B2']
TYPES = 'A E3 NU PLUS G SUN L HASH MT S6 X BOX GAM U STAR M'.split()
VALUES = [KEY[t] for t in TYPES]
target = 'αγαπησκαιεχθρασκαιδεσμα'
text = lambda k: [''.join(k[t] for t in g) for g in (A, B)]
total = lambda k: sum(score(x) * len(x) for x in text(k)) / 36
gloss = dict(zip(B[:8], 'εναντιον'))
assert all(gloss[s] == l for s, l in zip(B[:8], 'εναντιον'))      # the gloss never gives one sign two letters
places = [i for i, s in enumerate(A) if s in gloss]
random.seed(1577); best, hits = [], []
for _ in range(200):
    v = VALUES[:]; random.shuffle(v); k = dict(zip(TYPES, v))
    best.append(total(k)); hits.append(sum(k[A[i]] == target[i] for i in places))
print('signs', len(A), '+', len(B), 'kinds', len(set(A + B)), text(KEY))
print('(a) the', len(gloss), 'values of the gloss cover', len(places), 'signs of group A;', sum(gloss[A[i]] == target[i] for i in places), 'agree; best shuffled', max(hits))
print('(b) letter score %.3f; best shuffled %.3f, mean %.3f' % (total(KEY), max(best), sum(best) / 200))
