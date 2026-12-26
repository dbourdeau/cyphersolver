"""Splits ciphertext.txt and clear_normalised.txt into the inputs of align.c.
Usage: prepare.py CIPHERTEXT CLEAR OUTDIR"""
import sys, os
c, t, o = sys.argv[1:4]
rows = []
for l in open(c, encoding="utf-8"):
    if l.startswith("#") or ".cw" in l: continue
    k, v = l.split(":", 1); rows += [(k, x.rstrip("?"), x.endswith("?")) for x in v.split()]
seq = [r for r in rows if r[0] < "31"]
dup = "936 930 219 375 512 1221 1560 155 463 2441 2613 675".split()
g = [r[1] for r in seq]
i = next(i for i in range(len(g)) if g[i:i+12] == dup)      # first copy of the passage written twice
del seq[i:i+12]
M = " ".join(l[2:].strip() for l in open(t, encoding="utf-8") if l.startswith("M:"))
P = " ".join(l[2:].strip() for l in open(t, encoding="utf-8") if l.startswith("P:"))
def w(n, s):
    with open(os.path.join(o, n), "w", encoding="utf-8") as f: f.write(s + "\n")
w("train_groups.txt", " ".join(r[1] for r in seq)); w("train_refs.txt", "\n".join(f"{r[0]} {r[1]} {int(r[2])}" for r in seq))
w("v31_groups.txt", " ".join(r[1] for r in rows if r[0][:2] == "31")); w("v32_groups.txt", " ".join(r[1] for r in rows if r[0][:2] == "32"))
w("main_text.txt", M); w("ps_text.txt", P)
print(len(seq), "training groups;", sum(r[0][:2] == "31" for r in rows), "+", sum(r[0][:2] == "32" for r in rows), "held out;", len(M.replace(" ", "")), "+", len(P.replace(" ", "")), "letters")
