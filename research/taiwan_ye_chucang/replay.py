"""Recounts the figures of README.md from pairs.tsv and pairs_second_copy.tsv. Exit code 1 if one differs.

    python replay.py

A group agrees when every settled digit is the one the rule gives for a public number of its character.
Only the public code and four of the 25 private rules are written here. The order of the groups is not published, so the
additive key and the split into halves are not recounted. The shuffles use their own seed: the best one can differ a little.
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


START = (41, 40, 21, 60, 61, 80, 81, 99)
RULES = {
    "public code": lambda n: f"{n:04d}",
    "東密": make(lambda p: None if p > 79 else START[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"),
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"),
}
fits = lambda g, w: w is not None and all(a in ("?", b) for a, b in zip(g, w))
agrees = lambda g, numbers, f: any(fits(g, f(n)) for n in numbers)

public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
plain = RULES["public code"]


def count(P, part, test):
    X = [r for r in P if r["part"] == part and test(r["d"])]
    return sum(r["k"] for r in X if agrees(r["group"], r["n"], plain)), sum(r["k"] for r in X)


def recount(copy, name, main, passes, places, whole, two, signature):
    P = rows(HERE / name)
    for r in P:
        r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
    check(f"{copy}: public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P), True)
    check(f"{copy}: public_code_agrees", all((r["public_code_agrees"] == "yes") == agrees(r["group"], r["n"], plain) for r in P), True)
    E = [r for r in P if r["case"] == "1"]
    for rule, f in RULES.items():
        check(f"{copy}: main measure, {rule}", (sum(agrees(r["group"], r["n"], f) for r in E), len(E)), main if rule == "public code" else (0, main[1]))
    numbers, best, rnd = [r["n"] for r in E], 0, random.Random(1)
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r["group"], n, plain) for r, n in zip(E, numbers)))
    print(f"     {copy}: public code, best of 200 shuffles {best} of {len(E)}")
    rate = sum(agrees(r["group"], r["n"], plain) for r in E) / len(E)
    check(f"{copy}: the public code passes the bar", rate >= .85 and rate >= best / len(E) + .30, passes)
    check(f"{copy}: public code, every place, three digits or more", count(P, "body", lambda d: d >= 3), places)
    check(f"{copy}: public code, whole groups", count(P, "body", lambda d: d == 4), whole)
    if two:
        check(f"{copy}: public code, two digits only", count(P, "body", lambda d: d == 2), two)
    check(f"{copy}: public code, signature, three digits", count(P, "signature", lambda d: d >= 3), signature)


recount("first copy", "pairs.tsv", (31, 37), False, (38, 44), (9, 12), (10, 12), (3, 3))
recount("second copy", "pairs_second_copy.tsv", (36, 42), True, (46, 52), (25, 28), None, (3, 3))
sys.exit(bool(failed))
