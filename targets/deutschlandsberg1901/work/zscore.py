"""Permutation control: the letters of the key's 19 signs that occur in the frozen text shuffled among those signs, 2,000 times, scored on
the whole frozen text by the model the search used."""
import sys, os, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import solver, solve
from cipherkit.controls import permutation_z_key
cells = ["BR", "LBR", "LB", "TBR", "TLBR", "TLB", "TR", "TLR", "TL", "VD", "VR", "VL", "VU"]
A = "abcdefghijklmnopqrstuvwxyz"
layout = {c + "." + str(d): A[2 * i + d] for i, c in enumerate(cells) for d in (0, 1)}
lines = solve.load()
words = [[s for s in w if s in layout] for k in lines for w in lines[k]]
used = sorted({s for w in words for s in w})
key = {s: layout[s] for s in used}
score = functools.partial(solver.score, words, "folded")
r = permutation_z_key(score, key, None, n=2000, seed=1)
print(len(used), "signs;", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()})
