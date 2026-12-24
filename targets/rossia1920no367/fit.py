#!/usr/bin/env python3
"""Reading aid for rossia1920no367, made AFTER the measure (24 Dec 2026). Not part of the test.

The frozen cleaning (verification/PROTOCOLE.md) drops the 6th letter of each 6-letter group and leaves the
joker of each 4-letter group at its end. The letter that is really extra, or really missing, can sit anywhere
in the group. For the 14 groups concerned, this program tries every position (6 for a 6-letter group, 5 for a
4-letter one) with the frozen column order, by coordinate ascent on the mean 4-gram log-probability of the
decryption, and writes fit_choice.json and fitted_decryption.txt. Nothing else moves.

    python fit.py <rulat.bin>

rulat.bin is the frozen language model of the test (SHA-256 f6ec0c31..., verification/rulat.info); it is
built from local corpora by verification/src/build_lm.py and is not in the repository.
"""
import collections, json, math, os, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from check import groups, dec, rows

def model(path):
    b = open(path, 'rb').read(); c4 = collections.Counter(); c3 = collections.Counter()
    for i in range(len(b) - 3):
        w = b[i:i + 4]
        if 255 in w: continue
        c4[w] += 1; c3[w[:3]] += 1
    cache = {}
    def score(t):
        tot = n = 0
        for i in range(len(t) - 3):
            q = t[i:i + 4]
            if not q.isalpha(): continue
            if q not in cache:
                k = bytes(ord(x) - 97 for x in q)
                cache[q] = math.log((c4[k] + 0.1) / (c3[k[:3]] + 2.6))
            tot += cache[q]; n += 1
        return tot / n
    return score

def main():
    score = model(sys.argv[1]); key = json.load(open(os.path.join(H, 'key.json')))
    G = groups(); opts = {}
    for i, g in enumerate(G):
        if len(g) == 6: opts[i] = [g[:j] + g[j + 1:] for j in range(6)]
        elif '.' in g: h = g.replace('.', ''); opts[i] = [h[:j] + '?' + h[j:] for j in range(5)]
    cur = {i: (5 if len(G[i]) == 6 else 4) for i in opts}          # = the frozen cleaning
    build = lambda c: ''.join(opts[i][c[i]] if i in opts else g for i, g in enumerate(G)).replace('.', '?')
    print('frozen cleaning', round(score(dec(build(cur), key)), 4))
    for _ in range(3):
        for i in opts:
            cur[i] = max(range(len(opts[i])), key=lambda j: score(dec(build({**cur, i: j}), key)))
    f = dec(build(cur), key)
    print('fitted', round(score(f), 4))
    json.dump({str(i): opts[i][cur[i]] for i in opts}, open(os.path.join(H, 'fit_choice.json'), 'w'), indent=1)
    open(os.path.join(H, 'fitted_decryption.txt'), 'w').write(rows(f) + '\n')

if __name__ == '__main__':
    main()
