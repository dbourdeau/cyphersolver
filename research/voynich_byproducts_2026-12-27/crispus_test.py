"""Donaueschingen 77, p. 247: does a reading by letter shape find a word by accident?
Each red sign is given every Latin capital it could be (mirrored or upside down). Count the words that fit, then do the same
for made-up signs with the same number of choices per place."""
import sys, os, json, gzip, random, collections, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, ROOT)
from lang import lm
sys.stdout.reconfigure(encoding='utf-8')
words = collections.Counter()
for l in ('la', 'de'):
    for w, c in json.load(gzip.open(os.path.join(ROOT, 'lang', 'lexicons', l + '.json.gz'), 'rt', encoding='utf-8')).items():
        x = lm.norm(w, 'early').strip()
        if ' ' not in x: words[x] += c
seven = {w for w in words if len(w) == 7}
strict = ['c', 'rzs', 'i', 's', 'p', 'au', 's']                       # as the shapes suggest
wide = ['cod', 'rzsn', 'i', 'sz', 'pq', 'aum', 'sz']                 # every value a doubter might allow
def fits(t): return sorted((w for w in seven if all(c in s for c, s in zip(w, t))), key=lambda w: -words[w])
print('seven-letter words:', len(seven)); print('strict:', fits(strict)); print('wide:', fits(wide))
print('read right to left, wide:', fits(wide[::-1]))
freq = collections.Counter()
for w in seven: freq.update(w)
al, wt = zip(*freq.items()); rnd = random.Random(1); n = 20000
idx = collections.defaultdict(set)
for w in seven: idx[w[0]].add(w)
def fit_any(t): return any(all(c in s for c, s in zip(w, t)) for a in t[0] for w in idx[a])
hits = {}
for name, t in (('strict', strict), ('wide', wide)):
    k = 0
    for _ in range(n if name == 'strict' else 5000):
        r = []
        for s in t:
            q = set()
            while len(q) < len(s): q.add(rnd.choices(al, wt)[0])
            r.append(''.join(q))
        k += fit_any(r)
    m = n if name == 'strict' else 5000; hits[name] = (k, m); print('made-up signs,', name, ':', k, 'of', m, 'hit a word')
json.dump({'strict': fits(strict), 'wide': fits(wide), 'reverse_wide': fits(wide[::-1]), 'chance': hits}, open(os.path.join(HERE, 'crispus_test.json'), 'w'), indent=1)
