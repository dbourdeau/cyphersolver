"""Recounts the figures of README.md from pairs.tsv. Exit code 1 if one differs.

    python replay.py

Six of the 40 entries are written below; the other 34 are not recounted.
The shuffles use their own seed, so the best one can differ a little from the figure of the measure.
"""
import csv, random, sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUN = HERE.parents[1] / "targets" / "sunyatsen"
failed = 0


def rows(path, sep="\t"):
    with open(path, encoding="utf-8") as h:
        return list(csv.DictReader(h, delimiter=sep))


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def make(page, tens, units):
    """n - 1 is split into page (hundreds), tens and units; each part is renumbered."""
    def f(n):
        m = n - 1
        a = page(m // 100) if m >= 0 else None
        return None if a is None or not 0 <= a <= 99 else f"{a:02d}{tens[m // 10 % 10]}{units[m % 10]}"
    return f


def page_xinhe(p):
    if p <= 16 and p % 2 == 0:
        return 90 - 5 * p
    for first, last, start, step in ((1, 17, 81, 2), (18, 34, 71, 2), (19, 35, 91, 2), (36, 52, 11, 2), (37, 53, 31, 2),
                                     (54, 70, 21, 2), (55, 71, 41, 2), (72, 80, 51, 1)):
        if first <= p <= last and (p - first) % step == 0:
            return start + (p - first) // step


DONG = (41, 40, 21, 60, 61, 80, 81, 99)
RULES = {
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),
    "東密": make(lambda p: None if p > 78 else DONG[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"),
    "public code": lambda n: f"{n:04d}",
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"),
    "新和密": make(page_xinhe, "6473829150", "0519283746"),
}
SHI = RULES["師密"]
fits = lambda g, w: w is not None and all(a in ("?", b) for a, b in zip(g, w))
agrees = lambda r, f, numbers=None: any(fits(r["group"], f(n)) for n in (numbers or r["n"]))
total = lambda X: sum(r["k"] for r in X)

P = rows(HERE / "pairs.tsv")
for r in P:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P), True)

E = [r for r in P if r["case"] == "1"]
check("cases, one per character", (total(E), len({r["character"] for r in E})), (32, 32))
rnd = random.Random(1)
for name, f in RULES.items():
    check(f"frozen rule, {name}", sum(agrees(r, f) for r in E), 30 if name == "師密" else 0)
    numbers, best = [r["n"] for r in E], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r, f, n) for r, n in zip(E, numbers)))
    print(f"     best of 200 shuffles {best} of {len(E)}")
body = [r for r in P if r["part"] == "body"]
for digits, want in ((3, (37, 40)), (4, (23, 24))):
    X = [r for r in body if r["d"] >= digits]
    check(f"師密, all places, {digits} digits or more", (total([r for r in X if agrees(r, SHI)]), total(X)), want)
X = [r for r in E if r["not_in_00002_003"] == "1"]
check("師密, characters absent from 00002-003", (sum(agrees(r, SHI) for r in X), len(X)), (25, 27))
check("columns rule_shi_mi and rule_agrees", all(
    r["rule_shi_mi"].split() == [SHI(n) for n in r["n"]] and (r["rule_agrees"] == "yes") == agrees(r, SHI) for r in body), True)
pages = {(n - 1) // 100 for r in body if r["d"] >= 3 for n in r["n"] if fits(r["group"], SHI(n))}
check("public pages with a pair that agrees", len(pages), 23)
sys.exit(bool(failed))
