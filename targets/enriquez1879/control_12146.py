"""Shuffled-key control for the eleven telegrams of exp. XI/481.4/12146: the letters of key.tsv are dealt again at random among its numbers, 10,000 times,
and the words of three letters or more that come out as the clear copies have them are counted."""
import random
import decode_12146 as D
key = D.KEY['']
W = [(r['cipher'].split(), D.fold(r['word'])) for r in D.rows('words_12146.tsv') if r['status'] != 'mark' and len(r['word']) > 2]
def hits(k): return sum(D.fold(''.join(k.get(u, '?') for u in c)) == w for c, w in W)
rng = random.Random(12146); signs = list(key); vals = list(key.values()); best = 0; total = 0
for _ in range(10000):
    rng.shuffle(vals); h = hits(dict(zip(signs, vals))); best = max(best, h); total += h
print(f"{len(W)} words of three letters or more; key.tsv gives {hits(key)}; 10000 shuffled keys: mean {total / 10000:.3f}, best {best}")
