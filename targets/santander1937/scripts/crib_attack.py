#!/usr/bin/env python3
"""Crib attack on 4559: for each candidate Spanish crib word and each
position, keep placements that are symbol-consistent (same symbol ->
same letter within the crib, no symbol forced to two letters), freeze
those assignments, and anneal the rest (screening budget). A candidate
counts only if the full output reads as coherent Spanish."""
import sys, os, math, random, json
sys.path.insert(0,'.')
from lang import lm
M = lm.load('es-modern', order=5, spaces=False)
ALPHA = M.alpha; NL = len(ALPHA)

S = "49576802987862070497651764978795493076497659407659407621870162548754928187675131495754876951É82É387540978828712981764028307516"
PAIRS = [S[i:i+2] for i in range(0, len(S)-1, 2)]
SI = {p:i for i,p in enumerate(sorted(set(PAIRS)))}
SEQ = [SI[p] for p in PAIRS]

CRIBS = ['PARTICIPO','COMUNICO','APARATOS','AVIONES','BOMBARDEO','ENEMIGOS',
'ALBACETE','ALBERICIA','VALENCIA','SANTANDER','AERODROMO','MANANA','ATAQUE',
'FUERZAS','AEREAS','SINNOVEDAD','REGRESARON','LLEGARON','SALIERON','OBSERVO',
'INFORMO','TELEGRAFIO','CAMPODE','ESCUADRILLA','RECONOCIMIENTO','ARTILLERIA']

def placements(crib):
    out = []
    L = len(crib)
    for pos in range(0, len(SEQ) - L + 1):
        f = {}
        ok = True
        for k, ch in enumerate(crib):
            s = SEQ[pos + k]
            li = ALPHA.index(ch.lower())
            if s in f and f[s] != li: ok = False; break
            f[s] = li
        if ok: out.append((pos, f))
    return out

def anneal_frozen(seq, frozen, iters=250000, restarts=2, seed=3, T0=12.0, T1=0.08):
    rng = random.Random(seed)
    sym_ids = sorted(set(seq))
    free = [s for s in sym_ids if s not in frozen]
    best_global = None
    for r in range(restarts):
        assign = dict(frozen)
        for s in free: assign[s] = rng.randrange(NL)
        cur = M.score_idx([assign[s] for s in seq])
        best = (cur, dict(assign))
        for it in range(iters):
            T = T0 * (T1 / T0) ** (it / iters)
            if rng.random() < 0.8:
                s = rng.choice(free); old = assign[s]
                new = rng.randrange(NL)
                if new == old: continue
                assign[s] = new
                sc = M.score_idx([assign[x] for x in seq])
                if sc >= cur or rng.random() < math.exp((sc - cur) / T):
                    cur = sc
                    if sc > best[0]: best = (sc, dict(assign))
                else: assign[s] = old
            else:
                s, s2 = rng.sample(free, 2)
                assign[s], assign[s2] = assign[s2], assign[s]
                sc = M.score_idx([assign[x] for x in seq])
                if sc >= cur or rng.random() < math.exp((sc - cur) / T):
                    cur = sc
                    if sc > best[0]: best = (sc, dict(assign))
                else: assign[s], assign[s2] = assign[s2], assign[s]
        if best_global is None or best[0] > best_global[0]: best_global = best
    txt = ''.join(ALPHA[best_global[1][s]] for s in seq)
    return best_global[0], txt

results = []
total = 0
for crib in CRIBS:
    pl = placements(crib)
    print(f"{crib}: {len(pl)} consistent placements", flush=True)
    for pos, f in pl:
        total += 1
        sc, txt = anneal_frozen(SEQ, f, seed=hash((crib, pos)) % 10000)
        results.append((sc, crib, pos, txt))
        print(f"  @{pos:2d} {sc:7.1f}  {txt}", flush=True)
results.sort(reverse=True)
print("\n==== TOP 15 ====")
for sc, crib, pos, txt in results[:15]:
    print(f"{sc:7.1f}  {crib}@{pos}  {txt}")
json.dump([(sc, c, p, t) for sc, c, p, t in results], open('crib_results.json', 'w'))
print("total placements annealed:", total)
