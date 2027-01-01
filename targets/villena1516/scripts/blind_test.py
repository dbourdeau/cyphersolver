"""blind_test.py : counts of the blind test (blind_test.tsv).

At 474 places of the letter one cover was hidden. Two language models (lm_service_small.py, lm_service_large.py) ranked 16,664 words of the time in the gap,
in modern spelling, from the text before and after it. They were not told the cover, the order of the list or the value of the key.

place        page.line                       group      3+ places / two places / one place: sure values; doubtful, open: as in the reading of that hour
allowed      initials of the plain word that the order of the list allows for this cover (h dropped, b = v = u, i = j = y are also tried)
key          value of the key in modern spelling (empty for an open cover)        p_key   weight that the models give to it, all its forms together
best         best word of all               p_best      its weight        best_initials   initials under which it can stand in the list
class_best   best word with an allowed initial          p_class   its weight among them
best_is_key, class_is_key   1 when that word is a form of the word in the key"""
import csv, math, os, random, sys
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
D = list(csv.DictReader((l for l in open(os.path.join(HERE, 'blind_test.tsv'), encoding='utf-8') if not l.startswith('#')), delimiter='\t'))

def interval(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); e = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)); return f'[{(c - e) / d:.2f}-{(c + e) / d:.2f}]'
def fits(x, allowed=None): return bool(set(x['best_initials']) & set(x['allowed'] if allowed is None else allowed))

rng = random.Random(5); rules = [x['allowed'] for x in D]; print(len(D), 'places')
for g in ('3+ places', 'two places', 'one place', 'doubtful', 'open'):
    X = [x for x in D if x['group'] == g]; n = len(X); k = sum(x['best_is_key'] == '1' for x in X); c = sum(x['class_is_key'] == '1' for x in X); f = sum(map(fits, X))
    ch = sum(fits(x, rng.choice(rules)) for x in X for _ in range(200)) / 200
    print(f'{g:10s} {n:3d} places: best word = key {k} ({k / n:.2f} {interval(k, n)}); best word fits the order {f} ({f / n:.2f}; with the orders dealt out at random {ch / n:.2f}); best allowed word = key {c} ({c / n:.2f})')
C = [x for x in D if x['group'] == '3+ places']
for t, F, ok in (('best word fits the order', fits, 'best_is_key'), ('best allowed word with p of .95 or more', lambda x: float(x['p_class'] or 0) >= .95, 'class_is_key')):
    X = [x for x in C if F(x)]; k = sum(x[ok] == '1' for x in X); print(f'values with 3+ places, {t}: right {k} of {len(X)} ({k / len(X):.2f} {interval(k, len(X))})')
