"""One run: frozen key on the May 1540 passage (frozen/PREREG-mai.md)."""
import random, math, os, re
from collections import Counter
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frozen") + "/"
key = {}
for l in open(W + 'key.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if p[0] == 'plain' or p[1] == '-': continue
    key[p[1]] = p[0]
runs = []
for l in open(W + 'transcription-mai.tsv', encoding='utf-8'):
    if l.startswith('#') or l.startswith('passage\t'): continue
    p = l.rstrip('\n').split('\t'); runs.append((p[0], p[4].split()))
def dec(signs, k): return ''.join(' ' if s == '/' else k.get(s, '?') for s in signs)
def norm(t):
    t = t.lower().replace('j', 'i').replace('v', 'u')
    return re.sub('[^a-z]', '', t)
train = '#' + '#'.join(norm(w) for w in open(W + 'lecture-f3-complete.txt', encoding='utf-8').read().split()) + '#'
big = Counter(zip(train, train[1:])); uni = Counter(train[:-1]); V = len(set(train)) + 1
def lp(a, b): return math.log((big[(a, b)] + 1) / (uni[a] + V))
def score(k):
    tot = n = 0
    for _, s in runs:
        t = '#' + '#'.join(norm(w) for w in dec(s, k).split()) + '#'
        for a, b in zip(t, t[1:]): tot += lp(a, b); n += 1
    return tot / n
def shuffled(k, rng):
    s = list(k); v = [k[x] for x in s]; rng.shuffle(v); return dict(zip(s, v))
real = score(key)
rng = random.Random(1840)
ws = [score(shuffled(key, rng)) for _ in range(2000)]
mu = sum(ws) / len(ws); sd = (sum((x - mu) ** 2 for x in ws) / len(ws)) ** .5
print('May score frozen key = %.4f ; max of 2000 controls = %.4f ; mean = %.4f ; z = %.1f' % (real, max(ws), mu, (real - mu) / sd))
print('May criterion (score > max of 2000):', real > max(ws))
for r, s in runs: print('  %s: %s' % (r, dec(s, key)))
alt = [x for x in runs[1][1]]; i = alt.index('Hz'); alt[i:i + 1] = ['2', 'Cb']
print('  M2 alternative (2 Cb for Hz): %s' % dec(alt, key))
