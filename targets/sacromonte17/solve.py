"""Homophonic simulated-annealing solve of the Book XVII shape transcription into undotted Arabic (rasm, 15 classes).
Each sign type maps to one rasm class; score = 5-gram log-probability of the decoded text (lines joined, no spaces).
Control: the same solve on the signs shuffled within the text. argv: restarts (default 6), 'rev' to reverse direction."""
import sys, math, random, collections, glob
sys.path.insert(0, 'targets/sacromonte17')
import stats
N = 5
CL = 'BJDRSCTEFAKLMHW'
import numpy as np
P15 = 15 ** np.arange(N - 1, -1, -1)
def model():
    txt = ''.join(open(f, encoding='utf-8').read() for f in ['lang/corpora/ar-safadi-kashf.txt', 'lang/corpora/ar-umari-tarif.txt', 'lang/corpora/ar-safi-hilli-diwan.txt'])
    s = np.array([CL.index(stats.RASM[c]) for c in txt if c in stats.RASM])
    codes = sum(s[j:len(s) - N + 1 + j] * P15[j] for j in range(N))
    cnt = np.bincount(codes, minlength=15 ** N).astype(float)
    c4 = cnt.reshape(-1, 15).sum(1)
    return (np.log(cnt.reshape(-1, 15) + 0.1) - np.log(c4[:, None] + 1.5)).ravel()   # log P(last | previous 4)
LP = model()
_s = [CL.index(stats.RASM[c]) for c in open('lang/corpora/ar-umari-tarif.txt', encoding='utf-8').read() if c in stats.RASM]
PU = np.bincount(_s, minlength=15) / len(_s)
W_KL = 1.0
def klpen(counts):
    q = counts / counts.sum(); m = q > 0
    return -W_KL * counts.sum() * (q[m] * np.log(q[m] / PU[m])).sum()
def wscore(dec, starts):
    return LP[sum(dec[starts + j] * P15[j] for j in range(N))].sum()
def score(dec):
    return wscore(np.asarray(dec), np.arange(len(dec) - N + 1))
def anneal(seq, types, iters=200000, T0=6.0):
    seq = np.asarray([types.index(t) for t in seq]); n = len(seq)
    key = np.random.randint(0, 15, len(types)); dec = key[seq]
    aff = [np.unique(np.clip((np.where(seq == t)[0][:, None] - np.arange(N)).ravel(), 0, n - N)) for t in range(len(types))]
    cnt = np.bincount(dec, minlength=15).astype(float); nt = np.bincount(seq, minlength=len(types))
    cur = score(dec) + klpen(cnt); best = (cur, key.copy())
    for it in range(iters):
        T = T0 * (1 - it / iters) + 0.05
        t = random.randrange(len(types)); old = key[t]; new = random.randrange(15)
        if new == old: continue
        st_ = aff[t]; before = wscore(dec, st_)
        c2 = cnt.copy(); c2[old] -= nt[t]; c2[new] += nt[t]
        dec[seq == t] = new; d = wscore(dec, st_) - before + klpen(c2) - klpen(cnt)
        if d >= 0 or random.random() < math.exp(d / T):
            cur += d; key[t] = new; cnt = c2
            if cur > best[0]: best = (cur, key.copy())
        else:
            dec[seq == t] = old
    return best[0], {types[i]: int(best[1][i]) for i in range(len(types))}
if __name__ == '__main__':
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    lines = stats.load()
    if 'rev' in sys.argv: lines = [l[::-1] for l in lines]
    seq = [t for l in lines for t in l if t != '#']
    types = sorted(set(seq)); n = len(seq)
    res = []
    for label, s in [('cipher', seq)] + [('shuffle%d' % i, random.sample(seq, n)) for i in range(3)]:
        b = max((anneal(s, types) for _ in range(R)), key=lambda x: x[0])
        res.append((label, b[0] / n, b[1]))
        print(label, 'per-sign %.3f' % (b[0] / n), flush=True)
    ar = [CL.index(stats.RASM[c]) for c in open('lang/corpora/ar-ibn-nubata-diwan.txt', encoding='utf-8').read() if c in stats.RASM]
    o = random.randrange(len(ar) - n); h = np.array(ar[o:o + n]); print('real Arabic (held-out) per-sign %.3f' % ((score(h) + klpen(np.bincount(h, minlength=15).astype(float))) / n))
    key = res[0][2]
    print('key', {t: CL[v] for t, v in sorted(key.items(), key=lambda x: -seq.count(x[0]))})
    print('decode 3b.02:', ''.join(CL[key[t]] for t in lines[1]))
