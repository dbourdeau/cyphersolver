"""Plant control in parallel: 32 independent annealing restarts (seeds 1-32), best score kept. usage: python3 -I kain_plant_par.py corpora_dir W ITERS"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kain_solve as K
from multiprocessing import Pool
def main():
    cdir, W, IT = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
    K.ITERS = IT
    q, fl, _ = K.model([f"{cdir}/pg22367.txt", f"{cdir}/pg2229.txt", f"{cdir}/pg6498.txt"], "de")
    pt = "DIEENGLAENDERSINDINSEISTANEINGETROFFENWIRERWARTENWEITEREBEFEHLEAUSTEHERANDIEKARAWANEISTSICHERNACHBIRDSCHANDGEKOMMENUNDDERAMIRWARTETAUFNACHRICHTVONUNSERERGESANDTSCHAFTINKABUL"[:170]
    rnd = random.Random(7)
    cells = [f"{r}{c}" for r in "1234" for c in "12345678"]; rnd.shuffle(cells)
    freq = sorted(set(pt), key=lambda L: -pt.count(L)); homs = {L: [cells.pop()] for L in freq}
    for L in freq[:len(cells)]: homs[L].append(cells.pop())
    ct = [rnd.choice(homs[L]) for L in pt]
    with Pool(16, initializer=K.init, initargs=(q, fl, K.G["uni_last"], W)) as p:
        r = p.starmap(run, [(ct, s, IT) for s in range(1, 33)])
    r.sort(key=lambda x: -x[0])
    for sc, dec, key in r[:3]:
        print(round(sc, 1), sum(a == b for a, b in zip(dec, pt)), dec[:90])

def run(ct, seed, it):
    K.ITERS = it
    return K.solve((ct, seed, 1))

if __name__ == "__main__":
    main()
