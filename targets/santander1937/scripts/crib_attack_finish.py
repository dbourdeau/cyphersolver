#!/usr/bin/env python3
"""Finish the 4559 crib attack from AERODROMO onward.
Same screening budget as crib_attack.py (250k iters, 2 restarts, T 12->0.08,
same move mix); scoring is incremental but arithmetically identical to
M.score_idx (verified: same seed/placement gives same score and text).
Seeds are deterministic here (crc32) instead of hash() so the run is
reproducible. Existing log covered PARTICIPO..SANTANDER fully and
AERODROMO @0 only; this reruns AERODROMO in full plus the remaining cribs.
"""
import sys, os, math, random, json, zlib
from multiprocessing import Pool
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '.')
from lang import lm
M = lm.load('es-modern', order=5, spaces=False)
ALPHA = M.alpha; A = len(ALPHA); LP = M.lp.tolist()
S = "49576802987862070497651764978795493076497659407659407621870162548754928187675131495754876951N82N387540978828712981764028307516"
PAIRS = [S[i:i+2] for i in range(0, len(S)-1, 2)]
SI = {p: i for i, p in enumerate(sorted(set(PAIRS)))}
SEQ = [SI[p] for p in PAIRS]
POS = {}
for i, s in enumerate(SEQ): POS.setdefault(s, []).append(i)
POW = [A**4, A**3, A**2, A, 1]
SYMWIN = {}
for s, ps in POS.items():
    d = {}
    for p in ps:
        for st in range(max(0, p-4), min(len(SEQ)-4, p+1)):
            d[st] = d.get(st, 0) + POW[p-st]
    SYMWIN[s] = list(d.items())
CRIBS = ['AERODROMO','MANANA','ATAQUE','FUERZAS','AEREAS','SINNOVEDAD','REGRESARON',
'LLEGARON','SALIERON','OBSERVO','INFORMO','TELEGRAFIO','CAMPODE','ESCUADRILLA',
'RECONOCIMIENTO','ARTILLERIA']

def placements(crib):
    out = []
    for pos in range(len(SEQ) - len(crib) + 1):
        f = {}; ok = True
        for k, ch in enumerate(crib):
            s = SEQ[pos+k]; li = ALPHA.index(ch.lower())
            if s in f and f[s] != li: ok = False; break
            f[s] = li
        if ok: out.append((pos, f))
    return out

def anneal(frozen, iters=250000, restarts=2, seed=3):
    rng = random.Random(seed)
    free = [s for s in sorted(set(SEQ)) if s not in frozen]
    best_global = None
    for r in range(restarts):
        assign = dict(frozen)
        for s in free: assign[s] = rng.randrange(A)
        x = [assign[s] for s in SEQ]; ctx = []
        for st in range(len(x)-4):
            v = 0
            for j in range(5): v = v*A + x[st+j]
            ctx.append(v)
        win = [LP[c] for c in ctx]; cur = sum(win); best = (cur, dict(assign))
        for it in range(iters):
            T = 12.0 * (0.08/12.0) ** (it/iters)
            if rng.random() < 0.8:
                s = rng.choice(free); d = rng.randrange(A) - assign[s]
                if d == 0: continue
                changes = ((s, d),)
            else:
                s, s2 = rng.sample(free, 2); d = assign[s2] - assign[s]
                if d == 0: continue
                changes = ((s, d), (s2, -d))
            wd = {}
            for s, d in changes:
                for st, coeff in SYMWIN[s]: wd[st] = wd.get(st, 0) + d*coeff
            delta = 0.0
            for st, di in wd.items(): delta += LP[ctx[st]+di] - win[st]
            if delta >= 0 or rng.random() < math.exp(delta/T):
                cur += delta
                for st, di in wd.items(): ctx[st] += di; win[st] = LP[ctx[st]]
                for s, d in changes: assign[s] += d
                if cur > best[0]: best = (cur, dict(assign))
        if best_global is None or best[0] > best_global[0]: best_global = best
    return best_global[0], ''.join(ALPHA[best_global[1][s]] for s in SEQ)

def job(arg):
    crib, pos, frozen = arg
    seed = zlib.crc32(f"{crib}@{pos}".encode()) % 10000
    sc, txt = anneal(frozen, seed=seed)
    return (sc, crib, pos, txt)

if __name__ == '__main__':
    jobs = []
    for crib in CRIBS:
        pl = placements(crib)
        print(f"{crib}: {len(pl)} consistent placements", flush=True)
        jobs += [(crib, pos, f) for pos, f in pl]
    print("placements to anneal:", len(jobs), flush=True)
    with Pool(3) as pool:
        results = pool.map(job, jobs)
    for sc, crib, pos, txt in results:
        print(f"  {crib} @{pos:2d} {sc:7.1f}  {txt}", flush=True)
    results.sort(reverse=True)
    print("\n==== TOP 15 (this continuation) ====")
    for sc, crib, pos, txt in results[:15]:
        print(f"{sc:7.1f}  {crib}@{pos}  {txt}")
    json.dump(results, open('crib_results_finish.json', 'w'))
    print("total placements annealed:", len(results))
