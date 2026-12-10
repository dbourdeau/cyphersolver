"""Language control for calib.py: Spanish and Latin texts disguised as 33 sign types, solved with the Arabic rasm model.
If they score as well as disguised Arabic, the Arabic score of the Book XVII text discriminates nothing."""
import sys, random, re, collections, numpy as np
sys.argv = sys.argv[:1]; sys.path.insert(0, 'targets/sacromonte17')
import solve
n = 3600; ty = ['s%d' % i for i in range(33)]
best = lambda s: max((solve.anneal(s, ty) for _ in range(4)), key=lambda x: x[0])
for f in ('es-quijote', 'la-latlib-letters'):
    t = re.sub('[^a-z]', '', open(f'lang/corpora/{f}.txt', encoding='utf-8').read().lower()
               .translate(str.maketrans('áéíóúñüç', 'aeiounuc')))
    o = random.randrange(len(t) - n); pt = t[o:o + n]
    freq = [c for c, _ in collections.Counter(pt).most_common()]
    homs = {c: [] for c in freq}
    for i, s in enumerate(ty): homs[freq[i % len(freq)]].append(s)   # frequent letters get the spare types
    for p in (0.0, 0.15):
        ct = [random.choice(homs[c]) if random.random() > p else random.choice(ty) for c in pt]
        print(f, '%2d%% err per-sign %.3f' % (p * 100, best(ct)[0] / n), flush=True)
