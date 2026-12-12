"""Positive control: plant a 170-letter German text under a random 2-digit homophonic key (32 symbols), solve with kain_solve.solve.
usage: python3 -I kain_plant.py corpora_dir"""
import sys, random, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kain_solve as K
cdir = sys.argv[1]
q, fl, _ = K.model([f"{cdir}/pg22367.txt", f"{cdir}/pg2229.txt", f"{cdir}/pg6498.txt"], "de")
W = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
K.init(q, fl, K.G["uni_last"], W)
pt = "DIEENGLAENDERSINDINSEISTANEINGETROFFENWIRERWARTENWEITEREBEFEHLEAUSTEHERANDIEKARAWANEISTSICHERNACHBIRDSCHANDGEKOMMENUNDDERAMIRWARTETAUFNACHRICHTVONUNSERERGESANDTSCHAFTINKABUL"[:170]
rnd = random.Random(7)
cells = [f"{r}{c}" for r in "1234" for c in "12345678"]; rnd.shuffle(cells)
freq = sorted(set(pt), key=lambda L: -pt.count(L))
homs = {L: [cells.pop()] for L in freq}
for L in freq[:len(cells)]: homs[L].append(cells.pop())
ct = [rnd.choice(homs[L]) for L in pt]
sc, dec, key = K.solve((ct, 3, int(sys.argv[3]) if len(sys.argv) > 3 else 10))
ok = sum(a == b for a, b in zip(dec, pt)); print("plant letters right", ok, "of", len(pt)); print(dec)
