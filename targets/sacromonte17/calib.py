"""Compare the solve score of the Book XVII transcription with shuffles of it and with Arabic rasm disguised by a
random 33-type homophonic key at 0/15/30% sign-error rates (the expected score if the text were Arabic)."""
import sys, random, numpy as np
sys.argv = sys.argv[:1]; sys.path.insert(0, 'targets/sacromonte17')
import solve, stats
R = 4
lines = stats.load(); seq = [t for l in lines for t in l if t != '#']; n = len(seq); types = sorted(set(seq))
best = lambda s, ty: max((solve.anneal(s, ty) for _ in range(R)), key=lambda x: x[0])
for d, ls in (('forward', lines), ('reversed', [l[::-1] for l in lines])):
    s = [t for l in ls for t in l if t != '#']
    sc, key = best(s, types); print(d, 'per-sign %.3f' % (sc / n), flush=True)
    if d == 'forward': KEY = key
for i in range(3): print('shuffle', i, 'per-sign %.3f' % (best(random.sample(seq, n), types)[0] / n), flush=True)
ar = [stats.RASM[c] for c in open('lang/corpora/ar-ibn-nubata-diwan.txt', encoding='utf-8').read() if c in stats.RASM]
ty = ['s%d' % i for i in range(len(types))]; CL = solve.CL; homs = {c: [] for c in CL}
for i, t in enumerate(ty): homs[CL[i % 15]].append(t)
for p in (0.0, 0.15, 0.3):
    o = random.randrange(len(ar) - n); pt = ar[o:o + n]
    ct = [random.choice(homs[c]) if random.random() > p else random.choice(ty) for c in pt]
    sc, key = best(ct, ty)
    print('Arabic %2d%% err per-sign %.3f letters right %.2f' % (p * 100, sc / n, np.mean([CL[key[c]] == x for c, x in zip(ct, pt)])), flush=True)
print('key', {t: CL[v] for t, v in KEY.items()})
print('decode 3b.02-04:', ' | '.join(''.join(CL[KEY[t]] for t in l if t != '#') for l in lines[1:4]))
