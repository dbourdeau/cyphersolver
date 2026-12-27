#!/usr/bin/env python3
"""The leave-out measure again, without the eight codes of open.tsv: those were decided on all three letters, the one left out included. Needs numpy."""
import re
from multiprocessing import Pool
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inv250 as I
M, S = I.M, I.S
if __name__ == "__main__":
    N = I.letters(); old = {**S.training(), **S.held()}; frozen = M.tab(I.W + "merged_key.tsv"); U = M.read(I.W + "union.tsv")
    op = {c for c, r in U.items() if r[2] == "open"}; T0 = {c: (S.norm(r[1]), r[2]) for c, r in U.items() if c not in op}
    J = [({e: x for e, x in {**old, **N}.items() if e != d}, T0) for d in N]; A = {}; B = {}
    with Pool(8) as p:
        for d, (X, _) in zip(N, p.map(M.ext, J, chunksize=1)):
            t = M.only({c: x for c, x in X.items() if c not in op and re.match(r"\d+[\"°+-]?$", c)})
            A.update(M.stats({d: N[d]}, frozen)); B.update(M.stats({d: N[d]}, t))
            print("left out", d); M.added(p, {d: N[d]}, t, M.new(t, frozen))
    M.show("frozen table", A); M.show("with the other new letters", B)
