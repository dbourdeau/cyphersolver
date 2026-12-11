"""Count common English words (4+ letters) in the residue against shuffled residue of the same letters."""
import random, re
exec(open('targets/utah1858/analyse.py', encoding='utf-8').read().split("from lang import lm")[0])
W = set('dear come down meet soon shine father mother thomas john salt lake utah went dead will with that have this from your well home love write when they them some time city know here there what were been make good long send army camp'.split())
def hits(t): return sorted(w for w in W if w in t)
real = hits(res); print('residue words:', real, len(real))
c = []
for _ in range(2000):
    l = list(res); random.shuffle(l); c.append(len(hits(''.join(l))))
print('shuffled mean', sum(c)/len(c), 'p(>=)', sum(x >= len(real) for x in c)/len(c))
