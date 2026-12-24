#!/usr/bin/env python3
"""Homophonic solver v3: order-5 LM, frequency-seeded starts, long anneal.
Control test first (same length, same distinct-symbol count, same
symbol-count profile as the real cipher). Real run only in 'both'/'real'.
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lang import lm
from collections import Counter

M = lm.load('es-modern', order=5, spaces=False)
ALPHA = M.alpha
NL = len(ALPHA)
FREQ_ORDER = 'eaosrnidlctumpbgyvqhfzjxkw'  # Spanish letter frequency order

STREAM = "49576802987862070497651764978795493076497659407659407621870162548754928187675131495754876951N82N387540978828712981764028307516"
PAIRS = [STREAM[i:i+2] for i in range(0, len(STREAM) - 1, 2)]

def anneal(seq, iters=1000000, restarts=4, seed=1, T0=12.0, T1=0.08):
    rng = random.Random(seed)
    sym_ids = sorted(set(seq))
    counts = Counter(seq)
    by_freq = sorted(sym_ids, key=lambda s: -counts[s])
    best_global = None
    for r in range(restarts):
        assign = {}
        if r % 2 == 0:
            # frequency-seeded: most frequent symbols -> most frequent letters,
            # extra symbols for a letter continue down the frequency list with jitter
            li = 0
            for s in by_freq:
                if li < NL and rng.random() < 0.85:
                    assign[s] = ALPHA.index(FREQ_ORDER[li]); li += 1
                else:
                    assign[s] = rng.randrange(NL)
        else:
            assign = {s: rng.randrange(NL) for s in sym_ids}
        cur = M.score_idx([assign[s] for s in seq])
        best = (cur, dict(assign))
        for it in range(iters):
            T = T0 * (T1 / T0) ** (it / iters)
            u = rng.random()
            if u < 0.8:
                s = rng.choice(sym_ids)
                old = assign[s]
                new = rng.randrange(NL)
                if new == old: continue
                assign[s] = new
                sc = M.score_idx([assign[x] for x in seq])
                if sc >= cur or rng.random() < math.exp((sc - cur) / T):
                    cur = sc
                    if sc > best[0]: best = (sc, dict(assign))
                else:
                    assign[s] = old
            else:
                s, s2 = rng.sample(sym_ids, 2)
                assign[s], assign[s2] = assign[s2], assign[s]
                sc = M.score_idx([assign[x] for x in seq])
                if sc >= cur or rng.random() < math.exp((sc - cur) / T):
                    cur = sc
                    if sc > best[0]: best = (sc, dict(assign))
                else:
                    assign[s], assign[s2] = assign[s2], assign[s]
        txt = ''.join(ALPHA[best[1][s]] for s in seq)
        print(f"  restart {r}: {best[0]:.1f}  {txt}", flush=True)
        if best_global is None or best[0] > best_global[0]:
            best_global = (best[0], best[1], txt)
    return best_global

def make_control():
    rng = random.Random(1234)
    raw = open('corpus/g17013.txt', encoding='utf-8', errors='ignore').read()
    norm = lm.norm(raw, 'modern', spaces=False)
    start = norm.find('enunlugardelamancha')
    plain_true = norm[start:start + 63] if start > 0 else norm[1000:1063]
    prof = sorted(Counter(PAIRS).values(), reverse=True)  # 37 values
    letters = sorted(set(plain_true))
    cnt = Counter(plain_true)
    order = sorted(letters, key=lambda L: -cnt[L])
    per = {L: 1 for L in letters}
    extra = len(prof) - len(letters)
    i = 0
    while extra > 0:
        per[order[i % len(order)]] += 1; extra -= 1; i += 1
    pools, nxt = {}, 0
    for L in order:
        pools[L] = list(range(nxt, nxt + per[L])); nxt += per[L]
    seq = [rng.choice(pools[ch]) for ch in plain_true]
    return plain_true, seq

if __name__ == '__main__':
    mode = sys.argv[1]
    iters = int(sys.argv[2]) if len(sys.argv) > 2 else 1000000
    restarts = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    if mode in ('control', 'both'):
        pt, seq = make_control()
        print("CONTROL plaintext:", pt)
        print("CONTROL distinct symbols:", len(set(seq)))
        sc, assign, txt = anneal(seq, iters=iters, restarts=restarts, seed=99)
        acc = sum(1 for a, b in zip(txt, pt) if a == b) / len(pt)
        print(f"CONTROL BEST {sc:.1f}: {txt}")
        print(f"CONTROL accuracy: {acc:.2%}")
    if mode in ('real', 'both'):
        sym_index = {p: i for i, p in enumerate(sorted(set(PAIRS)))}
        seq = [sym_index[p] for p in PAIRS]
        print(f"REAL: {len(seq)} groups, {len(sym_index)} distinct")
        sc, assign, txt = anneal(seq, iters=iters, restarts=restarts, seed=7)
        print(f"REAL BEST {sc:.1f}: {txt}")
        inv = {}
        for p, i in sym_index.items():
            inv.setdefault(ALPHA[assign[i]], []).append(p)
        for L in ALPHA:
            if L in inv: print(f"  {L}: {' '.join(sorted(inv[L]))}")
