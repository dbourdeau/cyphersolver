"""Recounts the figures of README.md from pairs.tsv, pairs_second_copy.tsv and key.tsv. Exit code 1 if one differs.

    python replay.py

Five of the 30 frozen rules and the candidate are written below. The other 25, and the rule learned by program, are
not recounted. The shuffles use their own seed, so the best one can differ a little from the figure of the measure.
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
    """n - 1 is split into page (hundreds), tens and units; each part is renumbered. tens, units: even page, odd page."""
    def f(n):
        m = n - 1
        a = page(m // 100) if m >= 0 else None
        if a is None or not 0 <= a <= 99:
            return None
        odd = m // 100 % 2
        return f"{a:02d}{tens[odd][m // 10 % 10]}{units[odd][m % 10]}"
    return f


DONG = (41, 40, 21, 60, 61, 80, 81, 99)
page_xue = lambda p: 58 - p if p < 50 else p + 10 if p < 90 else None
TENS, UNITS = ("8120756349", "0948761523"), ("8536421790", "2143578906")
RULES = {
    "public code": lambda n: f"{n:04d}",
    "東密": make(lambda p: None if p > 78 else DONG[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), ["0975324681"] * 2, ["6853914027"] * 2),
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, ["0759368142"] * 2, ["1357924680"] * 2),
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, ["0759368142"] * 2, ["0975324681"] * 2),
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, ["5687901324"] * 2, ["1234567890"] * 2),
}
FULL = make(page_xue, TENS, UNITS)
LATE = {(0, 0), (0, 2), (0, 7), (1, 4), (1, 5), (1, 6)}      # (odd page, units digit) left open when the rule was frozen
FROZEN = lambda n: None if ((n - 1) // 100 % 2, (n - 1) % 10) in LATE else FULL(n)

fits = lambda g, w: w is not None and all(a in ("?", b) for a, b in zip(g, w))
agrees = lambda r, f, numbers=None: any(fits(r["group"], f(n)) for n in (numbers or r["n"]))
P, P2 = rows(HERE / "pairs.tsv"), rows(HERE / "pairs_second_copy.tsv")
for r in P + P2:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P + P2), True)

rnd = random.Random(1)


def test(what, X, f, want):
    check(what, (sum(agrees(r, f) for r in X), len(X)), want)
    numbers, best = [r["n"] for r in X], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r, f, n) for r, n in zip(X, numbers)))
    print(f"     best of 200 shuffles {best} of {len(X)}")


places = lambda X, f: (sum(r["k"] for r in X if agrees(r, f)), sum(r["k"] for r in X))
A = [r for r in P if r["case"] == "1"]
for name, f in RULES.items():
    test(f"frozen rule, {name}", A, f, (0, 106))
test("candidate, new characters of the second half", [r for r in P if r["new_in_half_2"] == "1"], FROZEN, (34, 39))
body = [r for r in P if r["part"].startswith("body") and r["d"] >= 3]
half = lambda k: [r for r in body if r["part"] == f"body-{k}"]
for k, want in ((1, (48, 56)), (2, (47, 55))):
    check(f"candidate as frozen, all places of half {k}", places([r for r in half(k) if any(FROZEN(n) for n in r["n"])], FROZEN), want)
for k, want in ((1, (50, 61)), (2, (58, 68))):
    check(f"candidate with its last units digits, half {k}", places(half(k), FULL), want)
check("the same, whole groups", places([r for r in body if r["d"] == 4], FULL), (74, 90))
clash = Counter()
for r in body:
    if not agrees(r, FULL):
        clash[min(sum(a not in ("?", b) for a, b in zip(r["group"], FULL(n))) for n in r["n"])] += r["k"]
check("misses by digits in conflict", sorted(clash.items()), [(1, 14), (2, 2), (3, 1), (4, 4)])
for part, want in (("address", (16, 21)), ("signature", (5, 6))):
    check(f"public code, {part}, two digits or more", places([r for r in P if r["part"] == part], RULES["public code"]), want)

# the second copy of the second half
learned = {r["character"] for r in half(1)}
new = lambda X: [r for r in X if r["new_in_half_2"] == "1"]
check("no case of either copy is a character of the first half", learned & {r["character"] for r in new(P) + new(P2)}, set())
check("same characters counted in both copies", {r["character"] for r in new(P)} == {r["character"] for r in new(P2)}, True)
test("second copy: candidate, new characters of the second half", new(P2), FROZEN, (36, 39))
check("second copy: candidate as frozen, all places", places([r for r in P2 if any(FROZEN(n) for n in r["n"])], FROZEN), (49, 55))
check("second copy: with its last units digits, all places", places(P2, FULL), (60, 68))
tally = lambda X: Counter({(r["group"], r["character"]): sum(q["k"] for q in X if (q["group"], q["character"]) == (r["group"], r["character"])) for r in X})
check("places that differ between the copies", sum((tally(half(2)) - tally(P2)).values()), 5)

K = rows(HERE / "key.tsv")
table = {(r["part"], int(r["public"])): r["written"] for r in K}
want = {("page", p): f"{page_xue(p):02d}" for p in range(90)}
for odd, word in enumerate(("even", "odd")):
    for d in range(10):
        want[f"tens, {word} page", d], want[f"units, {word} page", d] = TENS[odd][d], UNITS[odd][d]
check("key.tsv gives the candidate rule", table == want, True)
check("no group twice", len({FULL(n) for n in range(1, 9001)}), 9000)
pages = Counter(r["status"] for r in K if r["part"] == "page")
check("pages: seen in half 1, first seen in half 2, extrapolated",
      tuple(pages[s] for s in ("frozen, seen in half 1", "frozen, first seen in half 2", "extrapolated")), (35, 14, 41))
sys.exit(bool(failed))
