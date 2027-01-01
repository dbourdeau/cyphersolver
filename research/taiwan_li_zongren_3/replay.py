"""Recounts the figures of README.md from pairs.tsv and key.tsv. Exit code 1 if one differs.

    python replay.py

The candidate rule and six of the 40 frozen entries are written below. The other 34, and the tables learned by program,
are not recounted. The shuffles use their own seed, so the best one can differ a little from the figure of the measure.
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
    "俊密": make(lambda p: None if p > 79 else (9 - p // 10) * 10 + (p + 1) % 10, "0864297531", "0246813579"),
}
RULE = make(lambda p: None if p > 98 else p + 51 if p < 49 else p - 48, "0864297531", "2418639570")

K = defaultdict(dict)
for r in rows(HERE / "key.tsv"):
    K[r["part"]][int(r["public"])] = r
check("key.tsv: the rule of this file", all(RULE(100 * p + 1)[:2] == r["written"] for p, r in K["page"].items())
      and all(RULE(10 * i + 1)[2] == K["tens"][i]["written"] and RULE(i + 1)[3] == K["units"][i]["written"] for i in range(10)), True)
check("key.tsv: 99 pages, no written page twice", (len(K["page"]), len({r["written"] for r in K["page"].values()})), (99, 99))
print("     pages by status", dict(Counter(r["status"] for r in K["page"].values())))

P = rows(HERE / "pairs.tsv")
for r in P:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P), True)
fits = lambda g, w: w is not None and all(a in ("?", b) for a, b in zip(g, w))
agrees = lambda r, f, numbers=None: any(fits(r["group"], f(n)) for n in (numbers or r["n"]))
rnd = random.Random(1)


def test(what, X, f, want):
    check(what, (sum(agrees(r, f) for r in X), len(X)), want)
    numbers, best = [r["n"] for r in X], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r, f, n) for r, n in zip(X, numbers)))
    print(f"     best of 200 shuffles {best} of {len(X)}")


A, B = "00003-013", "00002-011"
sheet = lambda item, copy: [r for r in P if r["item"] == item and r["copy"] == copy]
cases = lambda item, copy: [r for r in sheet(item, copy) if r["case"] == "1"]
for name, f in RULES.items():
    test(f"{A}, frozen rule, {name}", cases(A, "1"), f, (7 if name == "俊密" else 0, 84))
test(f"{A}, candidate, new characters of the second half", [r for r in P if r["new_in_half_2"] == "1"], RULE, (31, 39))
for copy, want in (("1", (23, 26)), ("2", (26, 29))):
    test(f"{B}, candidate unchanged, copy {copy}", cases(B, copy), RULE, want)
    for name, f in RULES.items():
        got = sum(agrees(r, f) for r in cases(B, copy))
        check(f"{B}, copy {copy}, {name}, at most 1", got if got > 1 else "yes", "yes")

body = [r for r in sheet(A, "1") if r["part"][:4] == "body" and r["d"] >= 3]
for part, want in (("body-1", (46, 58)), ("body-2", (52, 64)), ("body", (98, 122))):
    X = [r for r in body if r["part"].startswith(part)]
    check(f"{A}, candidate, all places of {part}", (sum(r["k"] for r in X if agrees(r, RULE)), sum(r["k"] for r in X)), want)
known = {r["character"] for r in body}
pages = {(n - 1) // 100 for r in sheet(A, "1") if r["part"] == "body-1" and r["d"] >= 3 and agrees(r, RULE) for n in r["n"] if fits(r["group"], RULE(n))}
for copy, c_want, p_want in (("1", (21, 23), (14, 16)), ("2", (22, 24), (17, 19))):
    X = [r for r in cases(B, copy) if r["character"] not in known]
    Y = [r for r in cases(B, copy) if all((n - 1) // 100 not in pages for n in r["n"])]
    for what, Z, want in (("characters absent from 00003-013", X, c_want), ("pages without support in its first half", Y, p_want)):
        got = (sum(agrees(r, RULE) for r in Z), len(Z))
        check(f"{B}, copy {copy}, {what}", got, want)
for item, copy in ((A, "1"), (B, "2")):
    for part in ("address", "signature"):
        X = [r for r in sheet(item, copy) if r["part"] == part and r["d"] >= 3]
        print("     public code,", item, part, (sum(r["k"] for r in X if agrees(r, RULES["public code"])), sum(r["k"] for r in X)))
sys.exit(bool(failed))
