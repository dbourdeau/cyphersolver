#!/usr/bin/env python3
"""Check the table on the 1921 worksheet, decode the cable with LUCIR, print it."""
import math, pathlib, random
D = pathlib.Path(__file__).resolve().parent
S = "fabuliveroscdghjkmnpqtwxyz"
Y = {c: i for i, c in enumerate(S)}
enc = lambda p, k: "".join(S[(Y[a] + Y[b]) % 26] for a, b in zip(p, k))
dec = lambda c, k: "".join(S[(Y[x] - Y[k[i % len(k)]]) % 26] for i, x in enumerate(c))
rows = [l.rstrip("\n").split("\t") for l in open(D / "worksheet.tsv")][1:]
print("worksheet:", sum(a == b for k, p, c in rows for a, b in zip(enc(p, k), c)), "of", sum(len(r[2]) for r in rows), "letters agree")
c = "".join(x for l in open(D / "transcription.txt") if l[0] != "#" for x in l.split()).lower()
print(len(c), "letters:", dec(c, "lucir"))
F = dict(zip("eaosrnidlctumpbgvyqhfzjxkw", [13.7,12.5,8.7,8,6.9,6.7,6.2,5.9,5,4.7,4.6,3.9,3.1,2.5,1.4,1,.9,.9,.9,.7,.7,.5,.4,.2,.02,.02]))
def best(t, n):
    s, k = 0, ""
    for j in range(n):
        b = max((sum(math.log(F[dec(x, q)]) for x in t[j::n]), q) for q in S); s += b[0]; k += b[1]
    return s / len(t), k
for n in range(1, 13): print("period", n, "%.3f %s" % best(c, n))
random.seed(1); w = []
for _ in range(2000):
    x = list(c); random.shuffle(x); w.append(best("".join(x), 5)[0])
print("period 5, best of 2000 shuffled texts: %.3f" % max(w))
