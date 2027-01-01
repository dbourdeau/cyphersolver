"""Recounts the figures of README.md from pairs.tsv. Exit code 1 if one differs.

    python replay.py

Five of the 42 frozen entries are written below. The other 37, the number-to-character tables, the agreement of the
readers and the split of item 014 into halves are not recounted. The shuffles use their own seed, so the best one can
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
    "戰密": make(lambda p: None if p > 89 else p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"),
}
ZHAN = RULES["戰密"]
fits = lambda g, w: w is not None and all(a in ("?", b) for a, b in zip(g, w))
agrees = lambda r, f, numbers=None: any(fits(r["group"], f(n)) for n in (numbers or r["n"]))
covered = lambda X, f: [r for r in X if any(f(n) for n in r["n"])]
P = rows(HERE / "pairs.tsv")
for r in P:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P), True)

places = lambda X, f=ZHAN: (sum(r["k"] for r in X if agrees(r, f)), sum(r["k"] for r in X))
wrong = lambda r: min(sum(a not in ("?", b) for a, b in zip(r["group"], ZHAN(n))) for n in r["n"] if ZHAN(n))
rnd, CASES = random.Random(1), {}


def shuffles(sheets):
    """Best of 200 shuffles; the characters are shuffled within each sheet."""
    best = 0
    for _ in range(200):
        s = 0
        for X in sheets:
            numbers = [r["n"] for r in X]
            rnd.shuffle(numbers)
            s += sum(agrees(r, ZHAN, n) for r, n in zip(X, numbers))
        best = max(best, s)
    return best


WANT = {  # agreements per rule; cases of 戰密; all places; whole groups; misses by digits in conflict; digits; address; signature
    "015": ((1, 0, 0, 182, 0), 209, (301, 345), (282, 322), {1: 23, 2: 10, 3: 3, 4: 8}, (1273, 1357), (8, 9), (5, 5)),
    "014": ((0, 0, 2, 79, 0), 96, (94, 115), (59, 66), {1: 10, 2: 4, 3: 6, 4: 1}, (371, 411), (4, 5), (3, 4)),
}
for item, (counts, size, every, whole, off, digits, address, signature) in WANT.items():
    X = [r for r in P if r["item"] == item]
    body = covered([r for r in X if r["part"] == "body" and r["d"] >= 3], ZHAN)
    cases = [r for r in X if r["case"] == "1"]
    check(f"{item}, one case for each character", len(cases), len({r["character"] for r in cases}))
    check(f"{item}, " + ", ".join(RULES), tuple(sum(agrees(r, f) for r in cases) for f in RULES.values()), counts)
    CASES[item] = covered(cases, ZHAN)
    check(f"{item}, cases of 戰密", len(CASES[item]), size)
    k, best = counts[3], shuffles([CASES[item]])
    print(f"     戰密 {k / size:.3f}, best of 200 shuffles {best / size:.3f},", "passed" if k / size >= .85 and k / size >= best / size + .30 else "failed", f"({k - .85 * size:+.2f} cases from the bar)")
    check(f"{item}, 戰密, all places", places(body), every)
    check(f"{item}, 戰密, whole groups", places([r for r in body if r["d"] == 4]), whole)
    miss = Counter()
    for r in body:
        if not agrees(r, ZHAN):
            miss[wrong(r)] += r["k"]
    check(f"{item}, misses by digits in conflict", dict(sorted(miss.items())), off)
    n = sum(r["k"] * r["d"] for r in body)
    check(f"{item}, digit by digit", (n - sum(r["k"] * wrong(r) for r in body), n), digits)
    for part, want in (("address", address), ("signature", signature)):
        check(f"{item}, public code, {part}, three digits or more", places([r for r in X if r["part"] == part and r["d"] >= 3], RULES["public code"]), want)

A, B = CASES["015"], CASES["014"]
k, n = sum(agrees(r, ZHAN) for r in A + B), len(A) + len(B)
check("both sheets together", (k, n), (261, 305))
print(f"     {k / n:.3f}, best of 200 shuffles {shuffles([A, B]) / n:.3f}")
new = [r for r in B if r["character"] not in {a["character"] for a in A}]
check("014, characters not among the cases of 015", (sum(agrees(r, ZHAN) for r in new), len(new)), (40, 52))
slid = [r["character"] for r in B if r["group"][3] == "?" and not agrees(r, ZHAN) and any(ZHAN(m) and ZHAN(m)[1:] == r["group"][:3] for m in r["n"])]
check("014, cases whose three digits are the last three of the rule", sorted(slid), sorted("各其將"))
sys.exit(bool(failed))
