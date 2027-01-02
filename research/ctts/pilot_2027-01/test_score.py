"""Known errors planted in a made-up cipher must come back out of score.py.  python test_score.py"""
import random
import score

R = random.Random(7)
types = [f'r{i}' for i in range(40)]; w = [1 / (i + 2) for i in range(40)]
ref = [R.choices(types, w, k=26) for _ in range(12)]
ren = {t: 'h' + t[1:] for t in types}


def damage(p, merge=(), split=()):
    hyp, n = [], 0
    for l in ref:
        o = []
        for t in l:
            u = R.random(); s = ren[t]
            if t in merge: s = 'hm'
            if t in split and R.random() < .5: s += 'b'
            if u < p / 3: n += 1; continue
            if u < 2 * p / 3: n += 1; s = ren[R.choice([x for x in types if x != t])]
            elif u < p: n += 1; o.append(ren[R.choice(types)])
            o.append(s)
        hyp.append(o)
    return hyp, n / sum(map(len, ref))


def got(h):
    return score.rate(score.errors(ref, h, score.learn(ref, h)))


h, _ = damage(0); assert got(h) == 0, got(h)
for p in (.05, .1, .2):
    h, true = damage(p); g = got(h); print(f'planted {true:.3f} measured {g:.3f}'); assert abs(g - true) < .035
h, _ = damage(0, split=('r0', 'r3')); assert got(h) < .01, got(h)
h, _ = damage(0, merge=('r1', 'r2')); g = got(h); k = min(sum(l.count(t) for l in ref) for t in ('r1', 'r2')) / 312
print(f'merged pair: expected {k:.3f} measured {g:.3f}'); assert abs(g - k) < .02
print('ok')
