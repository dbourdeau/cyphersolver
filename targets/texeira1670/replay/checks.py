"""Language-model check of the Texeira decode: sv-modern (no spaces, norm modern) per char on the keyed chains (the
chains his solver used: no unsure digit, no dots) against 200 keys made by shuffling his 25 values over the 25 pairs,
and against the same letters shuffled. The solver fitted the key to a Swedish model, so this shows distance from
chance, not an independent proof; the word count is the test."""
import os, sys, json, random, statistics as st
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', '..'))
from lang import lm
from decode import rows, key
chains = [r[2] for r in rows if r[2].isdigit() and len(r[2]) % 2 == 0]
def dec(k): return ''.join(k[c[i:i+2]] for c in chains for i in range(0, len(c), 2) if c[i:i+2] in k)
m = lm.load('sv-modern', spaces=False)
sc = lambda t: m.per_char(lm.norm(t, 'modern'))
real = sc(dec(key))
ks = list(key); nulls = []
for s in range(200):
    v = [key[x] for x in ks]; random.Random(s).shuffle(v); nulls.append(sc(dec(dict(zip(ks, v)))))
L = list(dec(key)); sh = []
for s in range(50):
    random.Random(100 + s).shuffle(L); sh.append(sc(''.join(L)))
print('%d keyed chains, %d letters' % (len(chains), len(dec(key))))
print('sv-modern per char: decode %.3f; 200 shuffled keys mean %.3f sd %.3f best %.3f (z %.1f); shuffled letters mean %.3f best %.3f'
      % (real, st.mean(nulls), st.stdev(nulls), max(nulls), (real - st.mean(nulls)) / st.stdev(nulls), st.mean(sh), max(sh)))
res = []
for mid in ['sv-modern', 'da-modern', 'de-modern', 'nl-modern', 'en-modern', 'fr-modern', 'it-modern', 'pl-modern']:
    res.append((round(lm.load(mid, spaces=False).per_char(lm.norm(dec(key), 'modern')), 3), mid))
print('same a-z alphabet, Gutenberg models (lm.best_language needs archive.org, refused here):', sorted(res, reverse=True))
