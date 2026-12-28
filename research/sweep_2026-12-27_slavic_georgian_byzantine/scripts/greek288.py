"""Munich, Cod. graec. 288 (transcription of the bodleian_munich_greek sweep) through the tolerant solver, with a Greek model.

Usage: python scripts/greek288.py CORP_NPY TRANSCRIPTION.tsv      CORP_NPY: letter codes 0-23 made by that sweep's c288_build_model.py
"""
import sys

import numpy as np

import tolerant as T

sys.stdout.reconfigure(encoding="utf8")
A = "αβγδεζηθικλμνξοπρστυφχψω"
x = "".join(A[i] for i in np.load(sys.argv[1]))
T.corpus = lambda d: (x[: -60000], x[-60000:])
sv = T.Solver("")
S, cur = [], None
for l in open(sys.argv[2], encoding="utf8"):
    if l[0] == "#":
        continue
    s = l.rstrip("\n").split("\t")[2]
    if s not in ("+", "|", "mark", "[blot]"):
        S.append(s.rstrip("~"))
rng = np.random.default_rng(4)
for name, q in (("as transcribed", S), ("S and A as one sign", ["S" if a == "A" else a for a in S]), ("S and A left out", [a for a in S if a not in "SA"])):
    r = sv.run(q, 96)
    print(f"\n{name}: {len(q)} signs, {len(set(q))} kinds; best {r[0][0]:.3f} {r[1][0]:.3f}; shuffled", ["%.3f" % v for v in T.shuffled(sv, q, 5, rest=96)])
    print("  ", r[0][1], "\n  ", r[1][1])
n = len(S)
for z in range(6):
    i = rng.integers(len(sv.held) - n)
    p = sv.held[i:i + n]
    r = sv.run(T.slip(list(p), 0.10, rng), 96)[0]
    print("control, real Greek with 10%% slips: %.3f, right %.2f" % (r[0], T.acc(r[1], p)))
