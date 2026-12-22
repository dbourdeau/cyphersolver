"""Test the stroke-and-circle line of Augsburg UB Cod. III.1.4o 1, f. 1*r as a Josephus (Christians and Jews) row.

Run: python josephus_check.py   (under a second to a few seconds; no input files)
"""
import random
LINE = "II O III OOOOO II OO IIII O I OOO I OO II O".replace(" ", "")   # read from the scan, 22 Dec 2026
VERSE = "rex paphi cum gente bona dat signa serena"

def josephus(n, k, out):
    ring, pos, dead = list(range(n)), 0, set()
    for _ in range(out):
        pos = (pos + k - 1) % len(ring); dead.add(ring.pop(pos))
    return "".join("O" if i in dead else "I" for i in range(n))

runs, prev = [], ""
for c in LINE:
    if c == prev: runs[-1] += 1
    else: runs.append(1); prev = c
vow = ["aeiou".index(c) + 1 for c in VERSE if c in "aeiou"]
print("signs", len(LINE), "strokes", LINE.count("I"), "circles", LINE.count("O"))
print("run lengths  ", runs); print("verse vowels ", vow, "equal:", runs == vow)
hits = [(k, name) for k in range(2, 101) for name, s in
        (("as written", LINE), ("circles survive", LINE.translate(str.maketrans("IO", "OI"))),
         ("read backwards", LINE[::-1])) if josephus(30, k, 15) == s]
print("steps 2-100 that give the line exactly:", hits)
# matched control: random orders of 15 strokes and 15 circles, same 99 steps and 3 ways of reading
table = {josephus(30, k, 15) for k in range(2, 101)}
random.seed(1); n = 200000; ok = 0
for _ in range(n):
    s = "".join(random.sample("I" * 15 + "O" * 15, 30))
    ok += any(x in table for x in (s, s.translate(str.maketrans("IO", "OI")), s[::-1]))
rows = {y for x in table for y in (x, x.translate(str.maketrans("IO", "OI")), x[::-1])}
from math import comb
print("exact control:", len(rows), "different rows out of", comb(30, 15), "= 1 in", round(comb(30, 15) / len(rows)))
print("random rows (seed 1) matching any step:", ok, "of", n)
