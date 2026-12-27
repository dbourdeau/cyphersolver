"""One measurement: passages 3-4 in the blind reading, true rule against 200 shuffled alphabets and the 23 other settings.
Score: mean log-probability of letter bigrams; counts in bigrams_nl.tsv (OCR of Wagenaar, Vaderlandsche historie, 1756 ed.; page 333 left out)."""
import math, pathlib, random
from decode import A, letter
H = pathlib.Path(__file__).parent
C = {a + b: 1 for a in A for b in A}
for l in (H / 'bigrams_nl.tsv').read_text().splitlines():
    p, n = l.split('\t'); C[p] += int(n)
S = {a: sum(C[a + b] for b in A) for a in A}
P = [[int(x) for x in l.split()] for l in (H / 'blind_p3_p4.txt').read_text().splitlines() if l and l[0] != '#']
def score(alpha=A, shift=0):
    v = []
    for k, *ns in P:
        t = [letter((k - 1 + shift) % 24 + 1, n, alpha) for n in ns]
        v += [math.log(C[a + b] / S[a]) for a, b in zip(t, t[1:])]
    return sum(v) / len(v)
true = score(); rnd = random.Random(1668); ctl = []
for _ in range(200):
    a = list(A); rnd.shuffle(a); ctl.append(score(''.join(a)))
sh = [score(shift=s) for s in range(1, 24)]
print('letters', sum(len(p) - 1 for p in P))
print('true rule %.3f' % true)
print('200 shuffled alphabets: best %.3f, mean %.3f, at or above the true rule: %d' % (max(ctl), sum(ctl) / 200, sum(c >= true for c in ctl)))
print('23 other settings: best %.3f, at or above the true rule: %d' % (max(sh), sum(c >= true for c in sh)))
