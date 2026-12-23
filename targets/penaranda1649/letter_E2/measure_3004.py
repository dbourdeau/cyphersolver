#!/usr/bin/env python3
"""Single measure of PREREG-VALIDATION-3004.md (letter of 30 April 1650). Standard library: python3 -I -B measure_3004.py.
Written and hashed before images 24-29 were opened. Points the protocol leaves open, fixed here:
- key: K2c_penaranda1649_FROZEN + K2d_FROZEN + K2d_addendum (pa = ya). REGLE-E3 attested no value on 16 April: nothing added.
- tokens read by load() of replay_letter_E2.py, unchanged; 'pa' followed by Y4 or &a is the K2c paragraph sign, not pa = ya.
- the whole decipherment as transcribed is the reference: no trimming, no correction. '#' lines are left out.
- values are compared after the folding of tools/k2c.py (ho and o are then one value); masked = the sign decodes to nothing.
- a sign whose value is 'nothing' cannot beat its own mask, so it cannot be VALIDATED.
- controls: the header of K2d_FROZEN.tsv says kind L is permuted and kind C kept, the protocol says 'the signs of K2d present'.
  Both are run (L only; all signs) and K2d as a whole passes only if it passes in both, for the three seeds. Strict '>'."""
import collections, importlib.util, os, random
H = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('r', os.path.join(H, 'replay_letter_E2.py')); R = importlib.util.module_from_spec(s); s.loader.exec_module(R); k = R.k
kd, dk = k.load_key(os.path.join(H, 'K2d_FROZEN.tsv')); a, ak = k.load_key(os.path.join(H, 'K2d_addendum.tsv')); kd.update(a); dk.update(ak)
kc = dict(R.kc); full = dict(kc); full.update(kd); full['(('] = kc['(('] = '|'
def prf(q, L, P):
    _, x, y = k.score(q, L, P); n = R.lcs(x, y); p, r = n / max(1, len(x)), n / len(y); return p, r, 2 * n / (len(x) + len(y)), len(x), len(y)
def main():
    L = R.load('L2-A30-25-29.txt'); P = k.read_plain(os.path.join(H, 'CLAIR-A30-27-28.txt'))
    for _, t in L:
        for i, x in enumerate(t):
            if x == 'pa' and i + 1 < len(t) and t[i + 1] in ('Y4', '&a'): t[i] = '(('
    C = collections.Counter(x for _, t in L for x in t); unk = {x: n for x, n in C.items() if x not in full}
    print('lines %d, tokens %d, tokens outside the key %d (%d forms)' % (len(L), sum(C.values()), sum(unk.values()), len(unk)))
    for n, q in (('K2c alone', kc), ('K2c + K2d', full)): print('%s: P %.4f R %.4f F %.4f (decoded %d, plain %d letters)' % ((n,) + prf(q, L, P)))
    f0, f1 = prf(kc, L, P)[2], prf(full, L, P)[2]
    print('per sign: sign value n F F(masked) rank'); vals = sorted(set(full.values())); tot = collections.Counter()
    for g in kd:
        n = C[g]
        if n < 2: v = 'NOT TESTED'; print('%-4s %-8s n=%d %s' % (g, kd[g], n, v)); tot[v] += 1; continue
        F = {}
        for v in vals: q = dict(full); q[g] = v; F.setdefault('' if v == '|' else k.norm(v), prf(q, L, P)[2])
        q = dict(full); q[g] = '|'; m = prf(q, L, P)[2]; t = F['' if kd[g] == '|' else k.norm(kd[g])]
        rk = 1 + sum(x > t for x in F.values()); al = sum(x == t for x in F.values()) == 1
        v = 'VALIDATED' if rk == 1 and al and t > m else 'NOT VALIDATED'; tot[v] += 1
        print('%-4s %-8s n=%d F %.5f masked %.5f rank %d%s %s' % (g, kd[g], n, t, m, rk, ' alone' if al else ' tied', v))
    print(dict(tot)); ok = f1 > f0
    for name, sg in (('L only', [g for g in kd if C[g] and dk[g] == 'L']), ('all present', [g for g in kd if C[g]])):
        for seed in (20261224, 1, 2):
            rnd = random.Random(seed); c = []
            for _ in range(200):
                v = [kd[g] for g in sg]; rnd.shuffle(v); q = dict(full); q.update(zip(sg, v)); c.append(prf(q, L, P)[2])
            c.sort(); good = f1 > c[-1]; ok &= good
            print('controls %s (%d signs), seed %d: median %.4f best %.4f -> %s' % (name, len(sg), seed, c[100], c[-1], 'above' if good else 'NOT above'))
    print('F(K2c + K2d) > F(K2c):', f1 > f0); print('K2d as a whole:', 'PASS' if ok else 'FAIL')
if __name__ == '__main__': main()
