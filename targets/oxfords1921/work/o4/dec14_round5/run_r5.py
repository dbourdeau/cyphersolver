"""Frozen round-5 Brig. Tipp test. Usage: python3 run_r5.py plants | target | controls SEED..."""
import sys, random, pf, fam
def o4():
    s = [l.split('\t')[1].strip() for l in open('transcription.txt') if l.startswith('O4\t')][0]
    return ''.join(c for c in s if c.isupper())
SQ = None
def test(ct, top=5):
    best = []
    for sq, w in SQ.items():
        s = pf.multi_score(sq, [ct])[0]
        if len(best) < top or s > best[-1][0]:
            best.append((s, w, sq)); best.sort(reverse=True); best = best[:top]
    return best
if __name__ == '__main__':
    SQ = fam.squares(); w = sys.argv[1]
    if w == 'target':
        c = o4()
        for s, wd, sq in test(c, 10): print('%.3f %s %s' % (s, wd, pf.decrypt(sq, c)), flush=True)
    elif w == 'plants':
        pts = [l.strip() for l in open('../nenagh1921/plants.txt') if l.strip()]; rng = random.Random(1219); keys = list(SQ.items())
        for i in range(4):
            sq, wd = rng.choice(keys); p = pf.prep(pts[i])[:54]; c = pf.encrypt(sq, p)
            r = test(c, 1); print('plant', i, wd, pf.decrypt(r[0][2], c) == p, '%.3f' % r[0][0], flush=True)
    elif w == 'controls':
        c = o4()
        for seed in sys.argv[2:]:
            l = list(c); random.Random(int(seed)).shuffle(l); r = test(''.join(l), 1); print('null', seed, '%.3f %s' % (r[0][0], r[0][1]), flush=True)
