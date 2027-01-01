"""Recounts the figures of README.md from pairs.tsv. Exit code 1 if one differs.

    python replay.py

The candidate rule of 新演密 (#5796) and five of the 39 other rules are written here; the other 34, the tables and the
comparison of the copies are not recounted. The shuffles use their own seed, so the best one can differ a little.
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
XINYAN = make(lambda p: 39 - p if p < 40 else p, "1342657980", "2187394560")      # as frozen in #5796
OTHERS = {
    "public code": (lambda n: f"{n:04d}", 5),
    "東密": (make(lambda p: None if p > 78 else DONG[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"), 0),
    "師密": (make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"), 0),
    "戰密": (make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"), 0),
    "希密": (make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"), 0),
}
P = rows(HERE / "pairs.tsv")
for r in P:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P), True)
off = lambda r, f, numbers=None: min((sum(a not in ("?", b) for a, b in zip(r["group"], f(n))) for n in (numbers or r["n"]) if f(n)), default=9)
count = lambda X, f=XINYAN: (sum(r["k"] for r in X if off(r, f) == 0), sum(r["k"] for r in X))
check("column rule_agrees", all((r["rule_agrees"] == "yes") == (off(r, XINYAN) == 0) for r in P if r["part"] != "address"), True)

E = [r for r in P if r["case"] == "1"]
check("one case for each character, three digits or more", len({r["character"] for r in E}) == len(E) and all(r["d"] >= 3 and r["k"] == 1 for r in E), True)
k, n = count(E)
check("新演密, main measure", (k, n), (72, 82))
numbers, best, rnd = [r["n"] for r in E], 0, random.Random(1)
for _ in range(200):
    rnd.shuffle(numbers)
    best = max(best, sum(off(r, XINYAN, m) == 0 for r, m in zip(E, numbers)))
print(f"     best of 200 shuffles {best} of {n}")
passes = lambda k: k / n >= .85 and k / n >= best / n + .30
check("新演密 passes; with one agreement fewer; two; three", [passes(k - i) for i in range(4)], [True, True, True, False])
for name, (f, want) in OTHERS.items():
    check(name, count(E, f), (want, 82))
check("agreements of the public code that 新演密 gives too", sum(off(r, OTHERS["public code"][0]) == 0 == off(r, XINYAN) for r in E), 5)
B = [r for r in P if r["part"] == "body"]
check("every place, three digits or more", count([r for r in B if r["d"] >= 3]), (92, 104))
check("whole groups", count([r for r in B if r["d"] == 4]), (24, 31))
for seen, want in (("no", (54, 62)), ("yes", (18, 20))):
    check(f"cases, character on 00011-002: {seen}", count([r for r in E if r["character_on_00011_002"] == seen]), want)
for page, want in (("half 1", (37, 43)), ("half 2", (23, 25)), ("none", (12, 14))):
    check(f"cases, page supported on 00011-002: {page}", count([r for r in E if r["page_supported_on_00011_002"] == page]), want)
check("cases by number of digits that differ", sorted(Counter(off(r, XINYAN) for r in E).items()), [(0, 72), (1, 8), (2, 2)])
S = [r for r in P if r["part"] == "signature"]
check("signature, public code, two digits or more", count(S, OTHERS["public code"][0]), (6, 9))
sys.exit(bool(failed))
