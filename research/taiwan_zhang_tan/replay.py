"""Recounts the figures of README.md from pairs.tsv and key.tsv. Exit code 1 if one differs.

    python replay.py

The order of the groups on the forms is not published, so the comparison of the two copies of 008 is not recounted.
The shuffles use their own seed: the best one can differ a little from the figure of the measure.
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


DONG_START = (41, 40, 21, 60, 61, 80, 81, 99)
RULES = {
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"),
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),
    "東密": make(lambda p: None if p > 79 else DONG_START[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"),
    "public code": lambda n: f"{n:04d}",
}
fits = lambda group, value: value is not None and all(a in ("?", b) for a, b in zip(group, value))
agrees = lambda r, rule, numbers=None: any(fits(r["group"], rule(n)) for n in (numbers or r["n"]))
P = rows(HERE / "pairs.tsv")
for r in P:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P), True)

WANT = {  # distinct characters, each at its first place with three digits or more
    "008-1": {"希密": (23, 30), "戰密": (0, 30), "師密": (0, 30), "東密": (0, 30), "public code": (0, 30)},
    "008-2": {"希密": (34, 41), "戰密": (0, 41), "師密": (0, 41), "東密": (0, 41), "public code": (0, 41)},
    "010": {"希密": (0, 69), "戰密": (58, 69), "師密": (0, 69), "東密": (0, 69), "public code": (0, 69)},
    "053": {"希密": (0, 88), "戰密": (0, 88), "師密": (83, 88), "東密": (0, 88), "public code": (0, 88)},
}
rnd = random.Random(1)
for item, want in WANT.items():
    X = [r for r in P if r["item"] == item and r["counted"] == "1"]
    for code, w in want.items():
        check(f"{item}, {code}", (sum(agrees(r, RULES[code]) for r in X), len(X)), w)
    own, numbers, best = RULES[X[0]["code"]], [r["n"] for r in X], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r, own, n) for r, n in zip(X, numbers)))
    print(f"     {item}, {X[0]['code']}: best of 200 shuffles {best} of {len(X)}")
for item, want in (("008-1", (26, 34)), ("008-2", (38, 45)), ("010", (74, 88)), ("053", (96, 103))):
    X = [r for r in P if r["item"] == item and r["part"] == "body" and r["d"] >= 3]
    check(f"{item}, all places of the body", (sum(r["k"] for r in X if r["rule_agrees"] == "yes"), sum(r["k"] for r in X)), want)
check("rule_agrees", all((r["rule_agrees"] == "yes") == agrees(r, RULES[r["code"]]) for r in P if r["part"] == "body"), True)
for code in ("希密", "戰密", "師密"):
    codes = [RULES[code](n) for n in range(1, 7901)]
    check(f"{code}: different groups for the 7900 public numbers", len(set(codes)), 7900)
K = rows(HERE / "key.tsv")
check("key.tsv: rows by code, rule and status", dict(Counter((r["code"], r["rule_agrees"], r["status"]) for r in K)), {("希密", "no", "exploratory"): 9, ("希密", "yes", "exploratory"): 37, ("師密", "no", "exploratory"): 7, ("師密", "yes", "measured"): 81, ("戰密", "no", "exploratory"): 11, ("戰密", "yes", "exploratory"): 37})
sys.exit(bool(failed))
