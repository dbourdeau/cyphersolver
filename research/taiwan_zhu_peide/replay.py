"""Recounts the figures of README.md from pairs.tsv, pairs_second_copy.tsv, pairs_bas.tsv,
pairs_bas_second_copy.tsv and key.tsv. Exit code 1 if one differs.

    python replay.py

Six of the 33 frozen rules and the two candidates are written below. The other 27, the rules counted apart, and the
choice of one form among 18 are not recounted. The shuffles use their own seed: the best one can differ a little. For the tables
filled by program they keep the tables, where the measure learned them again, so that figure is higher here.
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


DONG, YI = (41, 40, 21, 60, 61, 80, 81, 99), (30, 50, 70, 90, 20, 40, 60, 80)
RULES = {
    "public code": lambda n: f"{n:04d}",
    "東密": make(lambda p: None if p > 78 else DONG[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"),
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"),
    "俊密": make(lambda p: (9 - p // 10) * 10 + (p + 1) % 10 if p < 80 else None, "0864297531", "0246813579"),
}
A, B = "00008-008", "00008-011"
OWN = {
    A: make(lambda p: 0 if p == 0 else YI[(p - 1) // 10] - (p - 1) % 10 if p <= 80 else None, "1345068792", "1542078936"),
    B: make(lambda p: p + 51 if p <= 48 else p - 48, "0864297531", "2418639570"),
}
for r in rows(HERE / "key.tsv"):
    d, f = int(r["public"]), OWN[r["item"]]
    got = {"page": f(d * 100 + 1)[:2], "tens": f(d * 10 + 1)[2], "units": f(d + 1)[3]}[r["part"]]
    if got != r["written"]:
        check("key.tsv " + r["item"] + " " + r["part"] + " " + r["public"], got, r["written"])

P, P2, LOW = rows(HERE / "pairs.tsv"), rows(HERE / "pairs_second_copy.tsv"), rows(HERE / "pairs_bas.tsv")
LOW2 = rows(HERE / "pairs_bas_second_copy.tsv")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
for r in P + P2 + LOW + LOW2:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
check("public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P + P2 + LOW + LOW2), True)
fits = lambda g, w: w is not None and all(a in ("?", b) for a, b in zip(g, w))
agrees = lambda r, f, numbers=None: any(fits(r["group"], f(n)) for n in (numbers or r["n"]))
covered = lambda X, f: [r for r in X if any(f(n) for n in r["n"])]
rnd = random.Random(1)


def test(what, X, f, want):
    X = covered(X, f)
    k, n = sum(agrees(r, f) for r in X), len(X)
    check(what, (k, n), want)
    numbers, best = [r["n"] for r in X], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r, f, q) for r, q in zip(X, numbers)))
    print(f"     {k / n:.3f}, best of 200 shuffles {best / n:.3f}, {'reaches' if k / n >= 0.85 and k / n >= best / n + 0.30 else 'below'} the bar")


def learn(X):
    """Page, tens and units tables of n - 1, by majority (the smaller value on a tie)."""
    v = defaultdict(Counter)
    for r in X:
        g = r["group"]
        for n in r["n"]:
            m = n - 1
            for key, z in ((("p", m // 100), g[:2]), (("t", m // 10 % 10), g[2]), (("u", m % 10), g[3])):
                if "?" not in z:
                    v[key][z] += r["k"]
    t = {k: min(c, key=lambda z: (-c[z], z)) for k, c in v.items()}

    def f(n):
        m = n - 1
        k = ("p", m // 100), ("t", m // 10 % 10), ("u", m % 10)
        return "".join(t[x] for x in k) if m >= 0 and all(x in t for x in k) else None
    return f


def places(X, f):
    X = covered(X, f)
    return sum(r["k"] for r in X if agrees(r, f)), sum(r["k"] for r in X)


FROZEN = {A: {}, B: {"public code": (1, 104), "東密": (0, 103), "俊密": (6, 103)}}
FORMULA = {A: ((57, 65), (55, 65)), B: ((32, 36), (30, 37))}
LEARNED = {A: ((52, 59), (50, 59)), B: ((15, 20), (14, 21))}
EVERY = {A: ((119, 132), (119, 132), (117, 132)), B: ((79, 90), (57, 63), (63, 73))}
for item, n in ((A, 170), (B, 104)):
    X = [r for r in P if r["item"] == item]
    case = [r for r in X if r["case"] == "1"]
    check(f"{item}, one case per character", (len(case), len({r["character"] for r in case})), (n, n))
    for name, f in RULES.items():
        test(f"{item}, frozen rule, {name}", case, f, FROZEN[item].get(name, (0, n)))
    other = OWN[B if item == A else A]
    test(f"{item}, candidate of the other sheet", case, other, (0, 170 if item == A else 103))
    half = [[r for r in Y if r["item"] == item and r["part"] == p and r["d"] >= 3] for Y, p in ((P, "body-1"), (P, "body-2"), (P2, "body-2"))]
    program = learn(half[0])
    for i, copy in ((0, "first copy"), (1, "second copy")):
        new = [r for r in half[i + 1] if r["new_in_half_2"] == "1"]
        test(f"{item}, candidate, new characters of half 2, {copy}", new, OWN[item], FORMULA[item][i])
        test(f"{item}, tables by program, new characters of half 2, {copy}", new, program, LEARNED[item][i])
    for name, Y, want in zip(("half 1", "half 2, first copy", "half 2, second copy"), half, EVERY[item]):
        check(f"{item}, candidate, every place, {name}", places(Y, OWN[item]), want)
    for part, want in (("address", {A: (7, 8), B: (12, 12)}), ("signature", {A: (4, 4), B: (2, 2)})):
        check(f"{item}, public code, {part}", places([r for r in X if r["part"] == part and r["d"] >= 3], RULES["public code"]), want[item])

# the bottoms of pages 4 and 5, copied later: alone, then with the second half
for item, alone, every, totals in ((A, (9, 12), (15, 18), ((63, 74), (61, 74))), (B, (12, 13), (20, 22), ((41, 46), (38, 46)))):
    X = [r for r in LOW if r["item"] == item and r["part"] == "body-added"]
    new = [r for r in X if r["new_character"] == "1"]
    test(f"{item}, candidate, added places alone, new characters", new, OWN[item], alone)
    check(f"{item}, candidate, added places, every place", places([r for r in X if r["d"] >= 3], OWN[item]), every)
    for Y, copy, want in ((P, "first copy", totals[0]), (P2, "second copy", totals[1])):
        half = [r for r in Y if r["item"] == item and r["new_in_half_2"] == "1"]
        seen = {r["character"] for r in covered(half, OWN[item])}
        test(f"{item}, candidate, half 2 ({copy}) and added places", half + [r for r in new if r["character"] not in seen], OWN[item], want)

# the second blind copy of the added places of 00008-011, alone
test(f"{B}, candidate, added places alone, new characters, second copy", [r for r in LOW2 if r["new_character"] == "1"], OWN[B], (14, 15))
check(f"{B}, candidate, added places, every place, second copy", places([r for r in LOW2 if r["d"] >= 3], OWN[B]), (22, 24))
sys.exit(bool(failed))
