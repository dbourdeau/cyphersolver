"""Does the heading name the right setting, and is the text better than chance?

For every telegram with a printed heading, each of the 28 settings is scored with Spanish letter groups of four, and the
rank of the setting that the heading gives is noted. The same numbers are then shuffled 200 times, every shuffling with
all 28 settings, and the best score is kept. The letter model is made from the word list lang/lexicons/es.json.gz of this
repository (400,000 words drawn by frequency, seed 1). Needs numpy. About two minutes.

    python targets/filipinas1897/verification/heading_test.py"""
import collections, gzip, importlib.util, json, math, pathlib, random, unicodedata
import numpy as np
H = pathlib.Path(__file__).resolve().parent.parent
ROOT = H.parent.parent
s = importlib.util.spec_from_file_location('decode', H / 'decode.py'); D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
lex = json.load(gzip.open(ROOT / 'lang/lexicons/es.json.gz', 'rt', encoding='utf-8'))
rnd = random.Random(1)
A = 'abcdefghijklmnopqrstuvxyz'; X = {c: i for i, c in enumerate(A)}
def norm(w): return ''.join(c for c in unicodedata.normalize('NFD', w.lower().replace('w', 'u').replace('ç', 'z')) if c in X)
# the word list folds j to i and v to u: fold the decoded letters in the same way
text = ''.join(rnd.choices([norm(w) for w in lex], weights=list(lex.values()), k=400000)).replace('j', 'i').replace('v', 'u')
n = len(A); q = np.full(n ** 4, 0.02)
t = np.array([X[c] for c in text])
np.add.at(q, t[:-3] * n ** 3 + t[1:-2] * n * n + t[2:-1] * n + t[3:], 1)
q = np.log10(q / q.sum())
LET = [[X[{'j': 'i', 'v': 'u', 'ñ': 'n'}.get(c, c)] for c in a] for a in D.AL]
def score(cols, st):
    tot = k = 0
    for r in cols:
        v = [x for c in r if c is not None for x in LET[(c + st) % 28]]
        if len(v) > 3:
            a = np.array(v); z = q[a[:-3] * n ** 3 + a[1:-2] * n * n + a[2:-1] * n + a[3:]]; tot += z.sum(); k += len(z)
    return tot / k if k else -9
T = D.tables(); first = above = 0; rows = []
tel = [x for x in D.telegrams() if not x[1].startswith('none')]
for i, key, tb, st, body in tel:
    cols = [[T[tb].get(int(g.rstrip('?'))) if len(g.rstrip('?')) == 2 else None for g in r] for r in D.runs(body)]
    sc = [score(cols, x) for x in range(28)]; rank = sorted(sc, reverse=True).index(sc[st]) + 1
    flat = [c for r in cols for c in r]; best = -9
    for _ in range(200):
        rnd.shuffle(flat); j = 0; rr = []
        for r in cols: rr.append(flat[j:j + len(r)]); j += len(r)
        best = max(best, max(score(rr, x) for x in range(28)))
    first += rank == 1; above += sc[st] > best
    rows.append(f'{i}\t{key}\t{len(flat)}\t{rank}\t{sc[st]:.3f}\t{best:.3f}')
print('telegram\theading\tnumbers\trank of the heading setting (of 28)\tscore\tbest of 200 shufflings, all settings')
print('\n'.join(rows))
print(f'{len(tel)} telegrams with a printed heading; heading setting first in {first}; above every shuffling in {above}')
