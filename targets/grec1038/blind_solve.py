"""Blind test of the key: recover sign values from cipher.txt alone, never reading key.tsv until the final comparison.
Simulated annealing over sign -> sound (22 sounds, el-phonetic order-4 model, group points ignored). 23 signs share 22 sounds,
so one sound may be used twice. The control runs the same solver on the same signs in shuffled order.
  python blind_solve.py            8 real runs + 8 shuffled controls, in parallel; writes blind_solve.json"""
import sys, re, json, random, math, pathlib, collections
from concurrent.futures import ProcessPoolExecutor
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[1]))
from lang import lm
import numpy as np

def segments():
    segs = [[]]
    for l in (H/'cipher.txt').read_text(encoding='utf8').splitlines():
        if not l or l[0] == '#': continue
        ref, *gs = l.split()
        if ref in ('A05', 'B11', 'C22', 'C23', 'C24'): segs.append([])
        for part in re.findall(r'\{.*?\}|\S', ' '.join(gs)):
            if part[0] in '{?': segs.append([])
            else: segs[-1].append(part)
    return [s for s in segs if s]

def run(job):
    seed, shuffle = job; rng = random.Random(seed); m = lm.load('el-phonetic', order=4, spaces=False)
    segs = segments(); flat = [c for s in segs for c in s]; types = sorted(set(flat)); ix = {t: i for i, t in enumerate(types)}
    if shuffle: rng.shuffle(flat)
    it = iter(flat); arr = [np.array([ix[next(it)] for _ in s]) for s in segs]; arr = [a for a in arr if len(a) >= 4]
    n = sum(len(a) - 3 for a in arr); L = len(lm.GR_LETTERS)
    sc = lambda k: sum(m.score_idx(k[a]) for a in arr) / n
    key = list(range(L)) + [rng.randrange(L)]; rng.shuffle(key); key = np.array(key[:len(types)])
    cur = best = sc(key); bk = key.copy(); N = 45000
    for i in range(N):
        T = 0.05 * (1 - i / N) + 1e-4; k = key.copy(); a, b = rng.sample(range(len(types)), 2)
        k[a], k[b] = k[b], k[a]
        if rng.random() < .1:                                    # move the duplicated sound to another value
            c = collections.Counter(k.tolist()); d = [i for i, v in enumerate(k) if c[v] > 1]
            if d: k[rng.choice(d)] = rng.randrange(L)
            if len(set(k.tolist())) < len(types) - 1: continue
        s = sc(k)
        if s >= cur or rng.random() < math.exp((s - cur) / T): key, cur = k, s
        if cur > best: best, bk = cur, key.copy()
    return dict(seed=seed, shuffled=shuffle, score=round(float(best), 3), key={t: lm.GR_LETTERS[bk[ix[t]]] for t in types})

if __name__ == '__main__':
    jobs = [(s, sh) for sh in (False, True) for s in range(1, 9)]
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(run, jobs))
    K = {l.split('\t')[0]: l.split('\t')[1] for l in (H/'key.tsv').read_text(encoding='utf8').splitlines() if l and l[0] != '#'}
    K = {a: lm.norm(b, 'greek', spaces=False) for a, b in K.items()}
    cnt = collections.Counter(c for s in segments() for c in s); tot = sum(cnt.values())
    for r in R:
        ok = [t for t in r['key'] if r['key'][t] == K[t]]
        r['signs_as_key'] = len(ok); r['tokens_as_key'] = round(sum(cnt[t] for t in ok) / tot, 3)
        r['differs'] = {t: [r['key'][t], K[t], cnt[t]] for t in r['key'] if r['key'][t] != K[t]}
        print(r['seed'], 'shuffled' if r['shuffled'] else 'real    ', r['score'], r['signs_as_key'], '/', len(K), r['tokens_as_key'], r['differs'] if r['tokens_as_key'] > .5 else '')
    (H/'blind_solve.json').write_text(json.dumps(dict(tokens=tot, types=len(cnt), runs=R), ensure_ascii=False, indent=1), encoding='utf8')
