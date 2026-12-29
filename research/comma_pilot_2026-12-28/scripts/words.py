"""Pass 1c: single enciphered words anywhere, vowel ciphers only. A word counts when it is unknown as written, nearly without real
vowels, and becomes a known word when the substitute consonants are turned back into vowels. Three wrong keys serve as control.
usage: python -X utf8 words.py parts.jsonl vocab_dir out.tsv [processes]   (env HIGHDF: manuscripts the plain word must occur in)"""
import sys, os, json, time, collections
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core
from scan import scan
N0, D0, _ = core.systems(); USE = ['vowel+1', 'vowel-1', 'ctl vowel cglqr', 'ctl vowel mszgl', 'ctl vowel rcsgm']
DEC = np.stack([D0[N0.index(u)] for u in USE]); HIGH = int(os.environ.get('HIGHDF', '10')); V = np.zeros(26, bool); V[[core.IX[c] for c in 'aeiou']] = True


def work(a):
    path, vd, lo, hi = a; df = np.load(os.path.join(vd, 'df.npy'), mmap_mode='r'); lp = np.load(os.path.join(vd, 'lp.npy'))
    out = np.zeros((400000, 10), np.int64); R = []
    with open(path, 'rb') as f:
        if lo:
            f.seek(lo - 1); f.readline()
        while f.tell() < hi:
            o = f.tell(); j = json.loads(f.readline())
            for part in ('text', 'margins'):
                t = j.get(part) or ''
                if not t: continue
                x = core.enc(t); nl = np.flatnonzero(x == core.NL); m = min(scan(x, df, lp, DEC, 2, HIGH, out, len(out)), len(out))
                for r in out[:m]:
                    if not r[3]: continue
                    s, e, D = int(r[0]), int(r[1]), DEC[r[2]]; i = s; W = []; wt = 0.
                    while i < e:
                        if x[i] == 0: i += 1; continue
                        k = i
                        while k < e and x[k]: k += 1
                        w = x[i:k]; L = k - i; y = D[w]
                        if 5 <= L <= 24 and (y != w).sum() >= 2 and V[w].sum() <= .2 * L and .25 * L <= V[y].sum() <= .65 * L and len(set(w.tolist())) >= 4 \
                                and np.max(np.bincount(w)) <= .4 * L:
                            f0, f1 = core.wdf(x, i, k, df), core.wdf(y, 0, L, df)
                            if f0 <= 2 and f1 >= HIGH:
                                W.append((t[i:k], ''.join(core.A[c - 1] if 1 <= c <= 23 else '*' for c in y), int(f1))); wt += (L - 3) * np.log10(f1 / (f0 + 1.))
                        i = k
                    if W: R.append((o, part, int(np.searchsorted(nl, s)), USE[r[2]], round(wt, 1), ' '.join('%s=%s(%d)' % w for w in W), t[s:e]))
    return R


if __name__ == '__main__':
    path, vd, of = sys.argv[1:4]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 6; t0 = time.time(); size = os.path.getsize(path); N = n * 6
    cut = [size * i // N for i in range(N + 1)]
    with Pool(n) as p: R = sum(p.map(work, [(path, vd, cut[i], cut[i + 1]) for i in range(N)], chunksize=1), [])
    d = {int(l.split('\t')[0]): l.split('\t') for l in open(os.path.join(vd, 'docs.tsv'), encoding='utf8')}; B = collections.defaultdict(list)
    for r in R: B[r[0], r[3]].append(r)
    # best books first: sum of the weights of the lines
    with open(of, 'w', encoding='utf8') as f:
        for (o, k), q in sorted(B.items(), key=lambda z: -sum(r[4] for r in z[1])):
            for r in sorted(q, key=lambda r: -r[4]): f.write('\t'.join(map(str, (k, round(sum(x[4] for x in q), 1), len(q), d[o][2], d[o][3], r[1], r[2], r[4], r[5], r[6].replace('\t', ' '), o, d[o][9].strip()))) + '\n')
    c = collections.Counter(r[3] for r in R); b = collections.Counter(k for (o, k), q in B.items() if sum(r[4] for r in q) >= 12)
    print('lines', dict(c), '| books with weight 12+', dict(b), round(time.time() - t0), 's')
