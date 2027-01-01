"""Recounts the figures of README.md from pairs.tsv. Exit code 1 if one differs.

    python replay.py

Items 022 and 032 are counted twice: as first copied (copy 1), then with the last row of page 4, which was hidden in the
first images and copied later (copy 1b). Five of the 33 frozen rules are written below. The other 28, the number-to-character tables and the split of item 022
into halves are not recounted. The shuffles use their own seed, so the best one can differ a little from the figure of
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
def after(item):
    """Copy 1 with the added row. The row stands before page 5, so its case replaces the later case of the same character."""
    extra = [r for r in P if (r["item"], r["copy"]) == (item, "1b")]
    moved = {r["character"] for r in extra if r["case"] == "1"}
    old = [dict(r, case="0") if r["character"] in moved else r for r in P if (r["item"], r["copy"]) == (item, "1")]
    return old + extra


WANT = {  # cases: public code, 東密, 師密, 戰密, 希密; then all places and whole groups under 戰密; misses by digits in conflict
    ("032", "1"): (123, (0, 0, 0, 110, 0), (201, 224), (186, 207), {1: 18, 2: 2, 3: 2, 4: 1}),
    ("023", "1"): (42, (0, 0, 1, 36, 0), (51, 60), (25, 30), {1: 5, 2: 2, 3: 2}),
    ("023", "2"): (49, (0, 0, 0, 40, 0), (59, 70), (32, 40), {1: 8, 3: 2, 4: 1}),
    ("022", "1"): (136, (1, 0, 0, 103, 0), (162, 209), (72, 98), {1: 26, 2: 7, 3: 7, 4: 7}),
    ("032", "1 with 1b"): (124, (0, 0, 0, 111, 0), (208, 232), (193, 215), {1: 19, 2: 2, 3: 2, 4: 1}),
    ("022", "1 with 1b"): (139, (1, 0, 0, 105, 0), (164, 213), (74, 102), {1: 28, 2: 7, 3: 7, 4: 7}),
    ("037", "1"): (36, (0, 0, 0, 34, 0), (52, 56), (19, 20), {1: 3, 2: 1}),
}
for (item, copy), (size, counts, every, whole, off) in WANT.items():
    name = f"{item}, copy {copy}"
    X = after(item) if copy == "1 with 1b" else [r for r in P if (r["item"], r["copy"]) == (item, copy)]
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

one, two = ({r["character"]: r for r in P if (r["item"], r["copy"], r["case"]) == ("023", c, "1")} for c in "12")
both = one.keys() & two.keys()
check("023, characters counted in both copies: copy 1, copy 2, number", (sum(agrees(one[c], ZHAN) for c in both), sum(agrees(two[c], ZHAN) for c in both), len(both)), (35, 35, 41))
check("023, counted only in copy 1, only in copy 2", tuple((sum(agrees(a[c], ZHAN) for c in a.keys() - both), len(a.keys() - both)) for a in (one, two)), ((1, 1), (5, 8)))
for item, want in (("032", (7, 8)), ("022", (2, 4))):
    check(f"{item}, added row alone, places", places([r for r in P if (r["item"], r["copy"]) == (item, "1b")]), want)
first = [r for r in P if r["copy"] == "1"]
for part, want in (("address", (23, 24)), ("signature", (5, 6))):
    check(f"public code, {part}, first copies, three digits or more", places([r for r in first if r["part"] == part and r["d"] >= 3], RULES["public code"]), want)
sys.exit(bool(failed))
