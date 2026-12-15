"""Frozen tests for S1 and M1 (14 Dec 2026). Usage: python3 run_s.py plants|target|controls ID TEST"""
import sys, random, wsolve
KNOWN = ['PORTSAID', 'PERSIANGULF', 'CUMBERLAND', 'SICAMORE', 'PASTURE', 'INTERVAL']
WORDS = [w.strip() for w in open('/usr/share/dict/words') if w.strip().isalpha()]
def body(mid):
    s = [l.split('\t')[1].strip() for l in open('transcription.txt') if l.startswith(mid + '\t')][0]
    return ''.join(c for c in s if c.isupper())[3:-3]
def per(s, t): return s / max(1, wsolve.nscored(t))
def tests(ct, seed=1, anneal=True, verbose=True):
    out = {}
    k1 = sorted(((per(wsolve.score(wsolve.apply(b(w), ct)), ct), w, b.__name__, b(w)) for w in KNOWN for b in (wsolve.layout, wsolve.firstway)), reverse=True)
    out['T1'] = k1[0]
    out['T2'] = max(((per(r[0], ct), r[1], b.__name__, r[2]) for b in (wsolve.layout, wsolve.firstway) for r in [wsolve.dict_search(ct, WORDS, b)[0]]))
    if anneal:
        r3 = wsolve.anneal(ct, 'inv', 40, seed); out['T3'] = (per(r3[0][0], ct), sum(k == r3[0][1] for s, k in r3), 'inv', r3[0][1])
    if verbose:
        for t, v in out.items(): print(t, '%.3f' % v[0], v[1], v[2], wsolve.apply(v[3], ct))
    return out
if __name__ == '__main__':
    w = sys.argv[1]
    if w == 'target':
        for mid in ('S1', 'M1'):
            print('==', mid, len(body(mid))); tests(body(mid), anneal=(mid == 'S1'))
    elif w == 'plants':
        pts = [l.strip() for l in open('../nenagh1921/plants.txt') if l.strip()]
        rng = random.Random(1028)
        for L in (57, 28):
            ok = 0
            for i in range(5):
                pt = pts[(i*3) % 10][:L]; wd = rng.choice([x for x in WORDS if 6 <= len(x) <= 11]); b = rng.choice([wsolve.layout, wsolve.firstway])
                k = b(wd); ct = wsolve.apply(k, pt); r = tests(ct, seed=30 + i, anneal=False, verbose=False)
                hit = wsolve.apply(r['T2'][3], ct) == pt; ok += hit; print(L, i, wd, b.__name__, 'T2 top', r['T2'][1], hit)
            print('RECALL L=%d T2 %d/5' % (L, ok))
    elif w == 'controls':
        mid, test = sys.argv[2], sys.argv[3]; b = body(mid); best = -99
        for seed in range(5000, 5020):
            l = list(b); random.Random(seed).shuffle(l); sh = ''.join(l)
            r = tests(sh, seed=seed, anneal=(test == 'T3'), verbose=False); best = max(best, r[test][0]); print('null', seed, '%.3f' % r[test][0])
        print('BEST NULL %.3f' % best)
