"""Qualification: 12 plants (6 telegram texts + 6 held-out Hedin passages), seed 2026, settings of PLAN v2.
usage: python3 -E run_plants.py <path to pg53662.txt> <out.json>"""
import sys, json, random, numpy as np
from multiprocessing import Pool
import polysolve as P, plants as PL, pipeline as PP
RESTARTS, ROUNDS, SEED = 40, 30, 1

def one(job):
    k, txt, digits, sf, ins = job
    S = P.Solver(np.load("../work/lm/lm_de.npy"))
    (sc, text, mp, info, pairs), nc = PP.run(digits, S, seed=SEED, restarts=RESTARTS, rounds=ROUNDS)
    tp = S.score_idx(np.array([ord(c) - 65 for c in txt]))
    return dict(plant=k, small_first=sf, inserted_at=ins, candidates=nc, parse=info, score=sc, true_score=tp,
                right=PL.letters_right(txt, text), truth=txt, decrypt=text)

if __name__ == "__main__":
    rnd = random.Random(2026)
    texts = [t[:167] for t in PL.TELEGRAMS] + PL.held_out_passages(sys.argv[1], 6, 167, rnd)
    jobs = []
    for k, txt in enumerate(texts):
        assert len(txt) == 167, (k, len(txt))
        sf = (k % 2 == 0)
        digits, g, ins = PL.encipher(txt, rnd, small_first=sf)
        jobs.append((k, txt, digits, sf, ins))
    with Pool(12) as pool:
        res = pool.map(one, jobs)
    for r in res:
        print(r["plant"], r["small_first"], r["candidates"], r["parse"], f"right={r['right']:.3f} score={r['score']:.1f} true={r['true_score']:.1f}")
    ok = sum(r["right"] >= 0.90 for r in res)
    print("plants with >=90% right:", ok, "of", len(res), "->", "QUALIFIES" if ok >= 10 else "FAILS")
    json.dump(dict(results=res, qualifies=ok >= 10), open(sys.argv[2], "w"), indent=1)
