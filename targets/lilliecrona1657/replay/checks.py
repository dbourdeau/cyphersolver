"""(1) His gate B replayed: runs with a gloss (>= 3 groups), decode vs gloss, 1 - Levenshtein/max, mean;
against 200 keys made by shuffling his key's values over the numbers (same letter frequencies of the table).
(2) Language model: sv-modern (norm early) per-char score of the full decode vs 200 shuffled keys; lm.best_language."""
import os, sys, re, random, json, unicodedata
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
from decode import runs, key
from lang import lm
def norm(s):
    s = s.lower().replace('?', '').replace('#', '')
    return re.sub(r'[^a-zåäö]', '', s)
def lev(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]
def num(t):
    d = re.sub(r'[^0-9]', '', t); return str(int(d)) if d else None
blocks = [(r, norm(' '.join(r['gloss']))) for r in runs if len(r['tok']) >= 3 and r['gloss']]
blocks = [(r, g) for r, g in blocks if g]
def dec_with(k, r): return ''.join(k.get(num(t), '') if num(t) else '' for t in r['tok'])
def simB(k):
    v = []
    for r, g in blocks:
        d = dec_with(k, r); m = max(len(d), len(g))
        v.append(1 - lev(d, g) / m if m else 0)
    return sum(v) / len(v)
def shuffled(seed):
    rnd = random.Random(seed); ks = list(key); vals = [key[x] for x in ks]; rnd.shuffle(vals)
    return dict(zip(ks, vals))
real = simB(key)
nullB = [simB(shuffled(s)) for s in range(200)]
print('gate B: %d glossed runs (>=3 groups); mean similarity %.4f; 200 shuffled keys mean %.4f max %.4f' %
      (len(blocks), real, sum(nullB) / len(nullB), max(nullB)))
m = lm.load('sv-modern', spaces=False)
ms = lm.load('sv-modern')
full = ''.join(dec_with(key, r) for r in runs)
def sc(t): return m.per_char(lm.norm(t, 'early'))
realLM = sc(full)
nullLM = [sc(''.join(dec_with(shuffled(s), r) for r in runs)) for s in range(200)]
rnd = random.Random(7); L = list(full); shufText = []
for i in range(50):
    rnd.shuffle(L); shufText.append(sc(''.join(L)))
import statistics as st
print('sv-modern, no-space model, per char: decode %.3f; 200 shuffled keys mean %.3f sd %.3f best %.3f; z %.1f' %
      (realLM, st.mean(nullLM), st.stdev(nullLM), max(nullLM), (realLM - st.mean(nullLM)) / st.stdev(nullLM)))
print('same letters shuffled (50): mean %.3f best %.3f' % (st.mean(shufText), max(shufText)))
res = []
for mid in ['sv-modern', 'da-modern', 'de-modern', 'nl-modern', 'en-modern', 'la', 'pl-modern', 'fr-modern', 'it-modern']:
    try:
        nm = json.load(open(os.path.join(os.path.dirname(lm.__file__), 'models.json')))[mid]['norm']
        res.append((round(lm.load(mid, spaces=False).per_char(lm.norm(full, nm)), 3), mid + '/' + nm))
    except Exception as e:
        res.append((None, mid + ' (not loadable here: %s)' % type(e).__name__))
print('language check (the lm.best_language set needs archive.org, refused here; Gutenberg models, no spaces):',
      sorted([x for x in res if x[0] is not None], reverse=True), [x[1] for x in res if x[0] is None])
rd = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'reading.txt'), encoding='utf-8').read()
words = [w for l in rd.splitlines() if l and not l.startswith('#') for w in l.split('|')[2].split()]
readtxt = ' '.join(w for w in words if not w.startswith(('*', '=')))
print('sv-modern (spaces) per char, the read words: %.3f' % ms.per_char(lm.norm(readtxt, 'early')))
