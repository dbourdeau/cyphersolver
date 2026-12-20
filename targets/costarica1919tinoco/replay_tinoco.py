"""Replay of the Tinoco 1919 held-out measure (standard library, run: python3 -I replay_tinoco.py).
Applies the frozen table T (table_T.tsv) to the two readings of pages 58-69 and prints coverage
(positions whose vertical pair has a case in T / positions read) and agreement (predicted syllable
equals the syllable written on the sheet / covered positions). Not the 200-witness measure
(measure of 19/12/2026: best witness 0.079); witnesses are not replayed here."""
import hashlib, os, sys, csv
here = os.path.dirname(os.path.abspath(__file__))
def path(n): return os.path.join(here, n)
def rows(n):
    with open(path(n), encoding='utf-8') as f:
        return [l.rstrip('\n').split('\t') for l in f if l.strip() and not l.startswith('#')]
# the frozen table file itself
h = hashlib.sha256(open(path('table_T.json'), 'rb').read()).hexdigest()
FROZEN = 'eceb83c0f8fb25fdaea4c5855fc8f148384a720d4312752b152691afa555be16'
print('table_T.json sha256', 'OK' if h == FROZEN else 'DIFFERENT: ' + h)
T = {r[0]: r[1] for r in rows('table_T.tsv')[1:] if r[1] != '-'}
print('cases in T:', len(T), 'of 100')
def positions(a, b, s):
    s = s.split('-')
    if len(a) != 5 or len(b) != 5 or len(s) != 5: return []
    return [(a[i] + b[i], s[i], i) for i in range(5) if '?' not in (a[i], b[i], s[i]) and len(s[i]) == 2]
def measure(label, pairs):
    cov = [(k, s, pg, i) for k, s, pg, i in pairs if k in T]
    ok = sum(T[k] == s for k, s, _, _ in cov)
    print(f'{label}: positions={len(pairs)} coverage={len(cov)/len(pairs):.3f} ({len(cov)}) agreement={ok/len(cov):.3f} ({ok}/{len(cov)})')
    return [(pg, k, s, T[k]) for k, s, pg, i in cov if T[k] != s]
A = [(k, s, r[0], i) for r in rows('holdout_reading_A.tsv') for k, s, i in positions(r[1], r[2], r[3])]
B = [(k, s, r[0], i) for r in rows('holdout_reading_B.tsv') if len(r) > 5 for k, s, i in positions(r[3], r[4], r[5])]
dA = measure('reading A (pp. 58-69)', A)
dB = measure('reading B (pp. 58-69)', B)
for name, d in (('A', dA), ('B', dB)):
    print(f'disagreements reading {name} (page, pair, written, predicted):', d)
