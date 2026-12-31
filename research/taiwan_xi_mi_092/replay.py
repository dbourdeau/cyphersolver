"""Recounts the figures of README.md from pairs.tsv, pairs_second_copy.tsv and key.tsv. Exit code 1 if one differs.

    python replay.py

The order of the groups on the forms is not published. The shuffles use their own seed: the best one can differ a
little from the figure of the measure. The other 21 rules of the measure are not recounted here.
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
# 希密 is copied unchanged from research/taiwan_zhang_tan/replay.py (#5761)
RULES = {
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"),
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),
    "東密": make(lambda p: None if p > 79 else DONG[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"),
    "public code": lambda n: f"{n:04d}",
}
XI = RULES["希密"]
fits = lambda group, value: value is not None and all(a in ("?", b) for a, b in zip(group, value))
agrees = lambda r, rule=XI, numbers=None: any(fits(r["group"], rule(n)) for n in (numbers or r["n"]))
clash = lambda r, n: sum(a not in ("?", b) for a, b in zip(r["group"], XI(n)))
P = rows(HERE / "pairs.tsv")
for r in P:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P), True)

WANT = {"short": (54, 70, "failed"), "092": (54, 60, "passed"), "087": (156, 187, "failed"), "019": (68, 76, "passed"), "020": (27, 32, "failed")}
rnd = random.Random(1)
for test, (k, n, verdict) in WANT.items():
    X = [r for r in P if r["test"] == test and r["counted"] == "1"]
    got = sum(map(agrees, X)), len(X)
    numbers, best = [r["n"] for r in X], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r, XI, q) for r, q in zip(X, numbers)))
    share = got[0] / got[1]
    check(f"{test}, 希密", (*got, "passed" if share >= 0.85 and share >= best / got[1] + 0.30 else "failed"), (k, n, verdict))
    print(f"     share {share:.3f}, best of 200 shuffles {best} of {n}")
    check(f"{test}: 戰密, 師密, 東密, public code", [sum(agrees(r, RULES[c]) for r in X) for c in ("戰密", "師密", "東密", "public code")],
          [0, 0, 0, 1 if test == "092" else 0])

B = [r for r in P if r["part"] == "body" and r["d"] >= 3]
total = lambda rs: sum(r["k"] for r in rs)
check("rule_agrees", all((r["rule_agrees"] == "yes") == agrees(r) for r in P if r["part"] == "body"), True)
check("all body places with three digits or more", (total(filter(agrees, B)), total(B)), (483, 566))
miss = [(min(clash(r, n) for n in r["n"]), r["k"]) for r in B if not agrees(r)]
check("misses by digits in conflict", [sum(k for c, k in miss if c == j) for j in (1, 2, 3, 4)], [59, 14, 4, 6])
seen = sum(r["d"] * r["k"] for r in B)
check("digits as the rule gives them", (seen - sum(c * k for c, k in miss), seen), (2041, 2164))
yes, no = {r["character"] for r in B if agrees(r)}, {r["character"] for r in B if not agrees(r)}
check("characters that agree at one place and miss at another", len(yes & no), 32)

pages = defaultdict(lambda: [set(), set()])
for r in B:
    hit = [n for n in r["n"] if fits(r["group"], XI(n))]
    n = hit[0] if hit else min(r["n"], key=lambda n: clash(r, n))
    pages[(n - 1) // 100][not hit].add(r["character"])
for good, bad in pages.values():
    bad -= good
confirmed = sorted(p for p, (good, bad) in pages.items() if len(good) >= 2 and len(good) > len(bad))
OLD = "00 01 03 05 06 14 15 16 17 22 23 26 30 31 33 36 37 39 45 51 53 61 65 68 71 72 73".split()  # 00010-008, pages with a pair that fits
check("pages confirmed (two characters or more, and a majority)", len(confirmed), 50)
check("of these, pages with no fitting pair on 00010-008", len([p for p in confirmed if f"{p:02d}" not in OLD]), 27)
print("     confirmed:", " ".join(f"{p:02d}" for p in confirmed))
check("page with two fitting and two not", [p for p, (g, b) in pages.items() if len(g) == len(b) == 2], [29])
check("pages with one fitting character only", sorted(p for p, (g, b) in pages.items() if len(g) == 1), [12, 32, 33, 35, 37, 38, 40, 46, 49, 50, 54, 55, 57, 68, 76])
check("pages seen, no fitting character", sorted(p for p, (g, b) in pages.items() if not g), [10, 44])
check("pages 00 to 78 not seen", sorted(set(range(79)) - set(pages)), [8, 27, 34, 47, 56, 62, 64, 69, 72, 75, 77])

K = rows(HERE / "key.tsv")
check("key.tsv: rule_agrees", all((r["rule_agrees"] == "yes") == any(XI(int(n)) == r["group"] for n in r["public_numbers"].split()) for r in K), True)
print("     key.tsv:", len(K), "rows", dict(Counter((r["rule_agrees"], r["status"]) for r in K)))
check("key.tsv: measured rows agree with the rule", all(r["rule_agrees"] == "yes" for r in K if r["status"] == "measured"), True)

# the second copy of 087 and 020, made after the failures of the first: beside it, not in its place
S = rows(HERE / "pairs_second_copy.tsv")
for r in S:
    r["n"] = [int(x) for x in r["public_numbers"].split()]
for test, want, shared, only1, only2 in (("020", (26, 32), 5, "", "茲"), ("087", (157, 188), 28, "事先法", "政索鬥")):
    X = [r for r in S if r["test"] == test and r["counted"] == "1"]
    check(f"second copy, {test}, 希密", (sum(map(agrees, X)), len(X)), want)
    check(f"second copy, {test}: below the bar", sum(map(agrees, X)) / len(X) < 0.85, True)
    m1 = {r["character"] for r in P if r["test"] == test and r["counted"] == "1" and not agrees(r)}
    m2 = {r["character"] for r in X if not agrees(r)}
    check(f"{test}: characters that miss in both copies, in the first only, in the second only",
          (len(m1 & m2), "".join(sorted(m1 - m2)), "".join(sorted(m2 - m1))), (shared, "".join(sorted(only1)), "".join(sorted(only2))))
sys.exit(bool(failed))
