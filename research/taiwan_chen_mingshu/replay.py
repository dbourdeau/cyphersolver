"""Recounts the figures of README.md from pairs.tsv. Exit code 1 if one differs.

    python replay.py

Five of the frozen rules are written below. The others, the number-to-character tables, the split into halves and the
comparison of the two copies place by place are not recounted. The shuffles use their own seed, so the best one can
differ a little from the figure of the measure.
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
SHI = RULES["師密"]
fits = lambda g, w: w is not None and all(a in ("?", b) for a, b in zip(g, w))
agrees = lambda r, f, numbers=None: any(fits(r["group"], f(n)) for n in (numbers or r["n"]))
places = lambda X, f=SHI: (sum(r["k"] for r in X if agrees(r, f)), sum(r["k"] for r in X))
P = rows(HERE / "pairs.tsv")
for r in P:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P), True)

WANT = {  # cases; agreements of the five rules; all places, whole groups; misses by digits in conflict; address, signature
    "1": (173, (0, 0, 122, 1, 0), (184, 258), (65, 95), {1: 50, 2: 9, 3: 13, 4: 2}, (4, 6), (2, 3)),
    "2": (169, (0, 0, 125, 1, 0), (187, 247), (59, 78), {1: 37, 2: 14, 3: 7, 4: 2}, (3, 5), (2, 2)),
}
for copy, (size, counts, every, whole, off, address, signature) in WANT.items():
    X = [r for r in P if r["copy"] == copy]
    body = [r for r in X if r["part"] == "body" and r["d"] >= 3]
    cases = [r for r in X if r["case"] == "1"]
    check(f"copy {copy}, characters, one case each", (len(cases), len({r["character"] for r in cases})), (size, size))
    check(f"copy {copy}, " + ", ".join(RULES), tuple(sum(agrees(r, f) for r in cases) for f in RULES.values()), counts)
    rnd, numbers, best = random.Random(1), [r["n"] for r in cases], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r, SHI, n) for r, n in zip(cases, numbers)))
    print(f"     師密 {counts[2] / size:.3f}, best of 200 shuffles {best / size:.3f}")
    check(f"copy {copy}, 師密, all places", places(body), every)
    check(f"copy {copy}, 師密, whole groups", places([r for r in body if r["d"] == 4]), whole)
    miss = Counter()
    for r in body:
        if not agrees(r, SHI):
            miss[min(sum(a not in ("?", b) for a, b in zip(r["group"], SHI(n))) for n in r["n"])] += r["k"]
    check(f"copy {copy}, misses by digits in conflict", dict(sorted(miss.items())), off)
    for part, want in (("address", address), ("signature", signature)):
        check(f"copy {copy}, public code, {part}", places([r for r in X if r["part"] == part and r["d"] >= 3], RULES["public code"]), want)
sys.exit(bool(failed))
