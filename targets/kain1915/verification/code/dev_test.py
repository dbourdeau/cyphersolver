"""Development check of settings on two dev plants (not the qualification set, not the target)."""
import sys, time, random, numpy as np
import polysolve as P, plants as PL, pipeline as PP
lm = np.load("../work/lm/lm_de.npy"); S = P.Solver(lm)
rnd = random.Random(12345)
dev = ["WIRHABENDIEGRENZEBEIGHORIANUEBERSCHRITTENDERFUERSTVONHERATEMPFINGUNSFREUNDLICHMORGENGEHENBOTENNACHKABULABDIEENGLAENDERHABENKEINENWIDERSTANDGELEISTETBITTEUMGELDANWEISUNGDURCHDIEBANK",
       PL.held_out_passages(sys.argv[1], 1, 167, rnd)[0]]
for k, txt in enumerate(dev):
    txt = txt[:167]
    digits, g, ins = PL.encipher(txt, rnd, small_first=(k == 0))
    for restarts, rounds in ((int(sys.argv[2]), int(sys.argv[3])),):
        t = time.time()
        (sc, text, mp, info, pairs), nc = PP.run(digits, S, seed=1, restarts=restarts, rounds=rounds)
        tp = S.score_idx(np.array([ord(c) - 65 for c in txt]))
        print(k, restarts, rounds, f"{time.time()-t:.1f}s cands={nc}", info, f"right={PL.letters_right(txt, text):.3f} score={sc:.1f} true={tp:.1f}")
        print("  ", text[:90])
