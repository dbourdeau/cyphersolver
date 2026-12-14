"""Simulated annealing for the Macinghi runs (cat. 2374 + MAP V 513): simple substitution (one sign = one letter,
optionally homophones), score = char 4-gram with spaces + LAMBDA * word log-frequency (quattrocento Tuscan corpus;
unknown words get OOV). Prints the best keys of several restarts.

usage: python anneal2.py WORDFILE [--sure] [--homo] [--restarts N] [--shuffle] [--fix 3=a,...] [--iters N]
"""
import math, random, sys, os, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from lang import lm
import solve_words as sw
from anneal import DOUBT

LETTERS = 'abcdefghilmnopqrstuvz'
LAMBDA = 1.0
OOV = -16.0


def main():
    a = sys.argv[1:]
    words = [w.strip().replace('G', 'g') for w in open(a[0]) if w.strip()]
    if '--sure' in a:
        words = [w for w in words if w not in DOUBT]
    if '--shuffle' in a:
        flat = list(''.join(words)); random.shuffle(flat)
        out, i = [], 0
        for w in words:
            out.append(''.join(flat[i:i + len(w)])); i += len(w)
        words = out
    homo = '--homo' in a
    restarts = int(a[a.index('--restarts') + 1]) if '--restarts' in a else 20
    iters = int(a[a.index('--iters') + 1]) if '--iters' in a else 20000
    fix = dict(kv.split('=') for kv in a[a.index('--fix') + 1].split(',')) if '--fix' in a else {}
    m = lm.load('it-cinquecento', order=4, spaces=True)
    freq = sw.load_freq()
    tot = sum(freq.values())
    wlp = {w: math.log(n / tot) for w, n in freq.items() if n >= 2}
    signs = sorted(set(''.join(words)))
    n = sum(len(w) for w in words)

    def score(key):
        dec = [''.join(key[c] for c in w) for w in words]
        s = m.score(lm.norm(' ' + ' '.join(dec) + ' ', 'modern'))
        s += LAMBDA * sum(wlp.get(d, OOV) for d in dec)
        return s, dec

    results = []
    for r in range(restarts):
        if homo:
            key = {s: fix.get(s, random.choice(LETTERS)) for s in signs}
        else:
            pool = random.sample(LETTERS, len(signs))
            key = {s: fix.get(s, pool[i]) for i, s in enumerate(signs)}
        cur, dec = score(key)
        best = (cur, dict(key), dec)
        T0 = 8.0
        for it in range(iters):
            T = T0 * (1 - it / iters) + 0.05
            s = random.choice([x for x in signs if x not in fix])
            L = random.choice(LETTERS)
            if L == key[s]:
                continue
            old = key[s]
            other = None
            if not homo:
                other = next((t for t in signs if key[t] == L), None)
                if other in fix:
                    continue
            key[s] = L
            if other:
                key[other] = old
            sc, d = score(key)
            if sc >= cur or random.random() < math.exp((sc - cur) / T):
                cur, dec = sc, d
                if cur > best[0]:
                    best = (cur, dict(key), d)
            else:
                key[s] = old
                if other:
                    key[other] = L
        results.append(best)
        print(f'{best[0] / n:7.3f}  ' + ' '.join(best[2]), flush=True)
    results.sort(key=lambda t: -t[0])
    b = results[0]
    print('BEST', f'{b[0] / n:.3f}', ' '.join(f'{k}={v}' for k, v in sorted(b[1].items())))


if __name__ == '__main__':
    main()
