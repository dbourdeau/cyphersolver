"""Does the heading name the right setting, and is the text better than chance?

For every telegram on the disk, each of the 38 settings of the disk is scored with Spanish letter groups of four, and the
rank of the setting that the heading gives is noted. The same numbers are then shuffled 100 times, every shuffling with
all 38 settings, and the best score is kept. The letter model is made from the word list lang/lexicons/es.json.gz of this
repository (400,000 words drawn by frequency, seed 1). Needs numpy. A few minutes.

    python targets/filipinas1897civil/verification/heading_test.py"""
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
T = D.telegrams(); first = above = n_ = 0; rows = []
LET = {k: [X[{'j': 'i', 'v': 'u', 'ñ': 'n'}.get(c, c)] for c in v] for k, v in D.STEP.items()}
def score(pos, st):
    """mean of the letter groups; a number that gets no letter costs as much as a group never seen"""
    tot = k = 0
    for r in pos:
        v = [x for p in r for x in LET.get((p - st) % 38, [-1])]
        for j in range(len(v) - 3):
            z = v[j:j + 4]; k += 1
            tot += q[((z[0] * n + z[1]) * n + z[2]) * n + z[3]] if min(z) >= 0 else q.min()
    return tot / k if k else -9
for i, key, tb, *rest in T:
    if tb != 'disk': continue
    body = rest[-1]; st = D.start(key)
    pos = [[D.POS[int(g.rstrip('?'))] for g in r if int(g.rstrip('?')) in D.POS] for r in D.runs(body)]
    sc = [score(pos, x) for x in range(38)]; rank = sorted(sc, reverse=True).index(sc[st]) + 1
    flat = [c for r in pos for c in r]; best = -9
    for _ in range(100):
        rnd.shuffle(flat); j = 0; rr = []
        for r in pos: rr.append(flat[j:j + len(r)]); j += len(r)
        best = max(best, max(score(rr, x) for x in range(38)))
    first += rank == 1; above += sc[st] > best; n_ += 1
    rows.append(f'{i}\t{key}\t{len(flat)}\t{rank}\t{sc[st]:.3f}\t{best:.3f}')
print('telegram\theading\tnumbers\trank of the heading setting (of 38)\tscore\tbest of 100 shufflings, all settings')
print('\n'.join(rows))
print(f'{n_} telegrams on the disk; the setting used is first in {first}; above every shuffling in {above}')
