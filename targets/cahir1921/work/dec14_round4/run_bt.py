"""Frozen Brig. Tipp test (round 4). Usage: python3 run_bt.py plants | target | controls"""
import sys, random, pf, cands
C = cands.candidates()
SQ = {}
for w in C: SQ.setdefault(pf.square(w), w)
def o4():
    s = [l.split('\t')[1].strip() for l in open('transcription.txt') if l.startswith('O4\t')][0]
    return ''.join(c for c in s if c.isupper())
def test(ct):
    r = sorted(((pf.multi_score(sq, [ct])[0], w, sq) for sq, w in SQ.items()), reverse=True)
    return r
if __name__ == '__main__':
    w = sys.argv[1]
    if w == 'target':
        c = o4(); r = test(c)
        for s, wd, sq in r[:8]: print('%.3f %s %s' % (s, wd, pf.decrypt(sq, c)))
        print('HALCYON %.3f' % pf.multi_score(pf.square('HALCYON'), [c])[0])
    elif w == 'plants':
        pts = [l.strip() for l in open('../nenagh1921/plants.txt') if l.strip()]; rng = random.Random(1216); hits = 0
        keys = list(SQ.items())
        for i in range(8):
            sq, wd = rng.choice(keys); p = pf.prep(pts[i])[:54]; c = pf.encrypt(sq, p)
            r = test(c); ok = pf.decrypt(r[0][2], c) == p; hits += ok; print(i, wd, ok, '%.3f' % r[0][0])
        print('RECALL', hits, '/ 8')
    elif w == 'controls':
        c = o4(); best = -99
        for seed in range(9100, 9120):
            l = list(c); random.Random(seed).shuffle(l); s = test(''.join(l))[0][0]; best = max(best, s); print('null', seed, '%.3f' % s, flush=True)
        print('BEST NULL %.3f' % best)
