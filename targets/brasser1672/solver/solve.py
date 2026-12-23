"""python solve.py <corpus.txt>: solve ../transcription_dewitt.txt from its letters alone, then compare with ../key.tsv.
Simulated annealing over one-to-one letter keys, 4-grams with word gaps. corpus.txt = any plain Dutch text of the time, one word
or more per line; ours was machine-read text of States General registers, without the pages of this report, and is not included."""
import math, random, re, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
import replay
AL = 'abcdefghiklmnopqrstvwxyz'; ID = {c: i for i, c in enumerate(AL)}; SP = 24


def model(path):
    ws = re.findall(r'[a-z]+', Path(path).read_text(encoding='utf-8').lower().replace('j', 'i').replace('u', 'v'))
    s = [SP]
    for w in ws: s += [ID[c] for c in w] + [SP]
    s = np.array(s); C = np.zeros((25,) * 4); np.add.at(C, (s[:-3], s[1:-2], s[2:-1], s[3:]), 1)
    c2 = C.sum(0); p1 = np.bincount(s, minlength=25) / len(s)
    p2 = (c2 + 5 * p1) / (c2.sum(2, keepdims=True) + 5)
    return np.log((C + 3 * p2[None]) / (C.sum(3, keepdims=True) + 3))


def score(L, x): return L[x[:-3], x[1:-2], x[2:-1], x[3:]].sum()


def anneal(a):
    seq, L, seed, iters = a; rng = random.Random(seed); seq = np.array(seq)
    p = list(range(24)); rng.shuffle(p); key = np.array(p + [SP]); cur = score(L, key[seq]); best = (cur, key.copy())
    for it in range(iters):
        t = 20 * (1 - it / iters) ** 2 + .05; i, j = rng.sample(range(24), 2); key[i], key[j] = key[j], key[i]; n = score(L, key[seq])
        if n >= cur or rng.random() < math.exp((n - cur) / t):
            cur = n
            if n > best[0]: best = (n, key.copy())
        else: key[i], key[j] = key[j], key[i]
    return best[0], best[1].tolist()


def seqof(W, ix):
    s = [SP]
    for w in W: s += [ix[c] for c in w] + [SP]
    return s


if __name__ == '__main__':
    L = model(sys.argv[1]); W = [''.join(s for s, _ in w) for w in replay.words()]; K = replay.key(); sy = sorted(set(''.join(W)))
    ix = {c: i for i, c in enumerate(sy)}; n = sum(map(len, W)); pool = Pool(8)
    r = sorted(pool.map(anneal, [(seqof(W, ix), L, k, 15000) for k in range(16)]), key=lambda z: -z[0]); k = r[0][1]
    same = sum(AL[k[ix[c]]] == K[c] for w in W for c in w)
    print(f'{n} letters, {len(sy)} kinds: {same} get the value of key.tsv; {sum(abs(z[0] - r[0][0]) < 1 for z in r)} of 16 starts agree; score per letter {r[0][0] / n:.3f}')
    rnd = random.Random(3); out = []
    for q in range(5):
        fl = list(''.join(W)); rnd.shuffle(fl); i = 0; X = []
        for w in W: X.append(fl[i:i + len(w)]); i += len(w)
        out.append(max(z[0] for z in pool.map(anneal, [(seqof(X, ix), L, k, 15000) for k in range(8)])) / n)
    print('five shuffled texts, best score per letter:', ' '.join(f'{x:.3f}' for x in out))
