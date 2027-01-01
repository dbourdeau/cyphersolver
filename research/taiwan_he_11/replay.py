"""Recounts the figures of README.md from pairs.tsv. Exit code 1 if one differs.

    python replay.py

Five of the 42 frozen entries are written below. The other 37, the number-to-character tables, the splits into halves
and the comparison with 00009-032 are not recounted. The shuffles use their own seed, so the best one can differ a little from the figure of
the measure.
"""
import csv, random, sys
from collections import Counter, defaultdict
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


DONG = (41, 40, 21, 60, 61, 80, 81, 99)
RULES = {
    "public code": lambda n: f"{n:04d}",
    "東密": make(lambda p: None if p > 78 else DONG[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"),
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"),
}
ZHAN = RULES["戰密"]
fits = lambda g, w: w is not None and all(a in ("?", b) for a, b in zip(g, w))
agrees = lambda r, f, numbers=None: any(fits(r["group"], f(n)) for n in (numbers or r["n"]))
P = rows(HERE / "pairs.tsv")
for r in P:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P), True)

places = lambda X, f=ZHAN: (sum(r["k"] for r in X if agrees(r, f)), sum(r["k"] for r in X))
WANT = {  # cases: public code, 東密, 師密, 戰密, 希密; then all places and whole groups under 戰密; misses by digits in conflict
    ("006", "1"): (91, (0, 0, 0, 79, 0), (151, 175), (117, 137), {1: 16, 2: 2, 3: 3, 4: 3}),
    ("006", "2"): (92, (0, 0, 0, 80, 0), (152, 175), (122, 137), {1: 15, 2: 1, 3: 4, 4: 3}),
    ("007", "1"): (118, (0, 0, 4, 88, 0), (146, 189), (98, 130), {1: 28, 2: 9, 3: 3, 4: 3}),
    ("009", "1"): (58, (0, 0, 0, 39, 0), (47, 67), (26, 40), {1: 16, 2: 3, 3: 1}),
}
for (item, copy), (size, counts, every, whole, off) in WANT.items():
    name = f"{item}, copy {copy}"
    X = [r for r in P if (r["item"], r["copy"]) == (item, copy)]
    body = [r for r in X if r["part"] == "body" and r["d"] >= 3]
    cases = [r for r in X if r["case"] == "1"]
    check(f"{name}, characters, one case each", (len(cases), len({r["character"] for r in cases})), (size, size))
    check(f"{name}, " + ", ".join(RULES), tuple(sum(agrees(r, f) for r in cases) for f in RULES.values()), counts)
    rnd, numbers, best = random.Random(1), [r["n"] for r in cases], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r, ZHAN, n) for r, n in zip(cases, numbers)))
    print(f"     戰密 {counts[3] / size:.3f}, best of 200 shuffles {best / size:.3f}")
    check(f"{name}, 戰密, all places", places(body), every)
    check(f"{name}, 戰密, whole groups", places([r for r in body if r["d"] == 4]), whole)
    miss = Counter()
    for r in body:
        if not agrees(r, ZHAN):
            miss[min(sum(a not in ("?", b) for a, b in zip(r["group"], ZHAN(n))) for n in r["n"] if ZHAN(n))] += r["k"]
    check(f"{name}, misses by digits in conflict", dict(sorted(miss.items())), off)

one, two = ({r["character"]: r for r in P if (r["item"], r["copy"], r["case"]) == ("006", c, "1")} for c in "12")
both = one.keys() & two.keys()
check("006, characters counted in both copies: copy 1, copy 2, number", (sum(agrees(one[c], ZHAN) for c in both), sum(agrees(two[c], ZHAN) for c in both), len(both)), (78, 79, 90))
sys.exit(bool(failed))
