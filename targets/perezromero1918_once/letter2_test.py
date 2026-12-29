"""Test of the key on text it was not taken from (write-up of 28 Dec 2026; not frozen or published beforehand).
Five alphabets are solved from letter 1 alone (hill climbing with restarts, Spanish 4-gram model es-modern),
without key.tsv. They are then applied unchanged to letter 2. The output is compared with that of key.tsv.
usage: python targets/perezromero1918_once/letter2_test.py"""
import sys, pathlib, random
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from lang import lm

model = lm.load('es-modern', order=4, spaces=False)
A = 'abcdefghijklmnopqrstuvwxyz'
segs = []
for l in open(HERE / 'ciphertext.txt', encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    i, ph, ct = l.rstrip('\n').split('\t')
    segs.append((i, int(ph), np.array([A.index(c) for c in ct.strip()])))
enc = np.array([int(model.encode(c)[0]) for c in A])   # letter -> model index


def cells(part):
    """per segment: cipher cell numbers (phase*26 + letter)"""
    return [((np.arange(len(c)) + ph) % 5) * 26 + c for i, ph, c in segs if i.startswith(part)]


def score(key, part):
    return sum(float(model.score_idx(enc[key[x]])) for x in part) / sum(len(x) for x in part)


L1, L2 = cells('L1'), cells('L2')
freq = [A.index(c) for c in 'eaosrnidlctumpbgvyqhfzjxkw']
rng = random.Random(1918)
best = None
for restart in range(int(sys.argv[1]) if len(sys.argv) > 1 else 4):
    key = np.zeros(130, int)
    cnt = np.bincount(np.concatenate(L1), minlength=130)
    for p in range(5):
        for r, c in enumerate(sorted(range(26), key=lambda c: -cnt[p * 26 + c])):
            key[p * 26 + c] = freq[r]
        for _ in range(3 * restart):
            a, b = rng.sample(range(26), 2)
            key[[p * 26 + a, p * 26 + b]] = key[[p * 26 + b, p * 26 + a]]
    s = score(key, L1)
    moved = True
    while moved:
        moved = False
        order = [(p, a, b) for p in range(5) for a in range(26) for b in range(a)]
        rng.shuffle(order)
        for p, a, b in order:
            i, j = p * 26 + a, p * 26 + b
            if cnt[i] + cnt[j] == 0:
                continue
            key[i], key[j] = key[j], key[i]
            t = score(key, L1)
            if t > s + 1e-12:
                s, moved = t, True
            else:
                key[i], key[j] = key[j], key[i]
    print(f'restart {restart}: letter 1 {s:.4f}')
    if best is None or s > best[0]:
        best = (s, key.copy())
s, key = best
true = {}
for l in open(HERE / 'key.tsv', encoding='utf-8').read().splitlines()[1:]:
    c, p = l.split('\t')[:2]
    true[(int(c[1]) - 1) * 26 + A.index(c[3])] = p
ok = lambda x: A[key[x]] in true[x].split('/')
n = sum(len(x) for x in L2)
hit = sum(ok(c) for x in L2 for c in x)
ctl = []
for _ in range(1000):
    k = key.copy()
    for p in range(5):
        q = list(range(p * 26, p * 26 + 26)); r = q[:]; rng.shuffle(r); k[q] = key[r]
    ctl.append(score(k, L2))
print(f'letters: letter 1 {sum(len(x) for x in L1)}, letter 2 {n}')
print(f'letter 2 with the key of letter 1: {score(key, L2):.4f}; best of 1000 shuffled keys {max(ctl):.4f}')
print(f'same letter as key.tsv: {hit} of {n} letters of letter 2 ({hit / n:.1%}); {sum(ok(c) for c in range(130) if cnt[c])} of {sum(cnt > 0)} values')
print(''.join(A[key[c]] for x in L2[:3] for c in x)[:300])
