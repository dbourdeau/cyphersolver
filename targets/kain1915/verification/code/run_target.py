"""Target run of PLAN v2 (once): nulls (20 pair-order shuffles of the parsed Kain pairs) and H1 German; H2 French
only if H1 misses the score rule (reading rules are applied by the reader afterwards).
usage: python3 -E run_target.py <kain.txt> <lang de|fr> <out.json>"""
import sys, json, random, statistics, numpy as np
from multiprocessing import Pool
import polysolve as P, pipeline as PP
RESTARTS, ROUNDS, SEED = 40, 30, 1

def solve_pairs(args):
    pairs, lang = args
    S = P.Solver(np.load(f"../work/lm/lm_{lang}.npy"))
    return S.solve(list(pairs), seed=SEED, restarts=RESTARTS, perturb_rounds=ROUNDS)

if __name__ == "__main__":
    digits = "".join(open(sys.argv[1]).read().split()); lang = sys.argv[2]
    assert len(digits) == 340
    cands = PP.candidate_parses(digits)
    base = cands[0][0]
    rnd = random.Random(99)
    shuffles = []
    for i in range(20):
        p = list(base); rnd.shuffle(p); shuffles.append(p)
    with Pool(12) as pool:
        null = pool.map(solve_pairs, [(p, lang) for p in shuffles])
        real = pool.map(solve_pairs, [(c[0], lang) for c in cands])
    ns = [n[0] for n in null]
    mu, sd, mx = statistics.mean(ns), statistics.stdev(ns), max(ns)
    bi = max(range(len(real)), key=lambda i: real[i][0])
    sc, text, mp = real[bi]
    z = (sc - mx) / sd
    print(f"lang={lang} candidates={len(cands)} parse={cands[bi][1]}")
    print(f"null mean={mu:.1f} sd={sd:.1f} max={mx:.1f}; target best={sc:.1f}; (best-max)/sd={z:.1f} -> score rule {'MET' if z >= 3 else 'MISSED'}")
    print("decrypt:", text)
    print("key:", sorted(mp.items()))
    json.dump(dict(lang=lang, candidates=[c[1] for c in cands], chosen=bi, null_scores=ns, null_mean=mu, null_sd=sd,
                   null_max=mx, score=sc, z_over_max=z, decrypt=text, key=mp,
                   all_candidates=[dict(score=r[0], decrypt=r[1]) for r in real]), open(sys.argv[3], "w"), indent=1)
