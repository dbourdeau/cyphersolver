"""Recounts the figures of README.md from pairs.tsv and key.tsv. Exit code 1 if one differs.

    python replay.py

A case is one character, at its first place in the body with three digits or more settled. It agrees when every settled
digit is the one the rule gives for a public number of that character. Only seven of the frozen rules are written here.
The rules learned by program are not recounted. The shuffles use their own seed: the best one can differ a little.
"""
import csv, random, sys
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
FROZEN = {
    "public code": lambda n: f"{n:04d}",
    "東密": make(lambda p: None if p > 78 else START[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"),
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"),
    "俊密": make(lambda p: (9 - p // 10) * 10 + (p + 1) % 10 if p <= 80 else None, "0864297531", "0246813579"),
    "介密": make(lambda p: 60 - p if p < 10 else p + 51 if p < 49 else p - 39, "3827451069", "8073261495"),
}
candidate = make(lambda p: p + 51 if p < 49 else p - 48 if p < 99 else None, "0864297531", "2418639570")

K = rows(HERE / "key.tsv")
written = {(r["part"], int(r["public"])): r["written"] for r in K}
check("key.tsv is the formula", all(candidate(n) == written["page", (n - 1) // 100] + written["tens", (n - 1) // 10 % 10] + written["units", (n - 1) % 10] for n in range(1, 9900)), True)
check("9899 public numbers give different groups", len({candidate(n) for n in range(1, 9900)}), 9899)

P = rows(HERE / "pairs.tsv")
public = {}
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public.setdefault(r["character"], set()).update(int(x) for x in r["code"].split())
for r in P:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
check("public numbers agree with the public tables", all(public.get(r["character"], set()) <= set(r["n"]) for r in P), True)


def fits(r, f, numbers=None):
    return any(g and all(a in ("?", b) for a, b in zip(r["group"], g)) for g in map(f, numbers or r["n"]))


def test(what, X, f, want, verdict=None):
    hits, numbers, rnd, best = sum(fits(r, f) for r in X), [r["n"] for r in X], random.Random(1), 0
    check(what, (hits, len(X)), want)
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(fits(r, f, n) for r, n in zip(X, numbers)))
    if verdict is not None:
        check(f"  reaches the bar (best shuffle {best / len(X):.3f})", hits / len(X) >= 0.85 and hits / len(X) >= best / len(X) + 0.30, verdict)


pick = lambda item, copy="1": [r for r in P if r["item"] == item and r["copy"] == copy]
N = {"014": 35, "017": 83, "047": 109}
SOME = {("014", "俊密"): 4, ("017", "俊密"): 10, ("017", "介密"): 2, ("047", "俊密"): 5, ("047", "介密"): 1, ("047", "public code"): 1}
print("--- frozen rules")
for item, n in N.items():
    X = [r for r in pick(item) if r["case"] == "1"]
    for name, f in FROZEN.items():
        test(f"{item}, {name}", X, f, (SOME.get((item, name), 0), n), False)
print("--- the candidate rule, written on 047 alone")
for item, copy, new, every, ok_new, ok_all in (("017", "1", (59, 69), (72, 83), True, True), ("017", "2", (60, 71), (75, 86), False, True),
                                               ("014", "1", (20, 25), (28, 35), False, False)):
    X = [r for r in pick(item, copy) if r["case"] == "1"]
    test(f"{item}, copy {copy}, characters absent from 047", [r for r in X if r["new"] == "1"], candidate, new, ok_new)
    test(f"{item}, copy {copy}, all characters", X, candidate, every, ok_all)
print("--- places of the body with three digits or more")
for item, copy, want in (("047", "1", (113, 149)), ("017", "1", (93, 107)), ("017", "2", (101, 114)), ("014", "1", (32, 39))):
    X = [r for r in pick(item, copy) if r["part"] == "body" and r["d"] >= 3]
    check(f"{item}, copy {copy}", (sum(r["k"] for r in X if fits(r, candidate)), sum(r["k"] for r in X)), want)
sys.exit(bool(failed))
