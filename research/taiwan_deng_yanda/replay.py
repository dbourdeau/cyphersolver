"""Recounts the figures of README.md from pairs.tsv and key.tsv. Exit code 1 if one differs.

    python replay.py

Six of the 36 frozen rules and the two candidates are written below. The other 30, and the rules learned by program,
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


def page_xinhe(p):
    if p <= 16 and p % 2 == 0:
        return 90 - 5 * p
    for first, last, start, step in ((1, 17, 81, 2), (18, 34, 71, 2), (19, 35, 91, 2), (36, 52, 11, 2), (37, 53, 31, 2),
                                     (54, 70, 21, 2), (55, 71, 41, 2), (72, 80, 51, 1)):
        if first <= p <= last and (p - first) % step == 0:
            return start + (p - first) // step


DONG = (41, 40, 21, 60, 61, 80, 81, 99)
RULES = {
    "public code": lambda n: f"{n:04d}",
    "東密": make(lambda p: None if p > 78 else DONG[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"),
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"),
    "新和密": make(page_xinhe, "6473829150", "0519283746"),
}
A, B = "00011-002", "00011-003"
K = defaultdict(dict)
for r in rows(HERE / "key.tsv"):
    K[r["item"], r["part"]][int(r["public"])] = r["written"]
line = lambda item, part: "".join(K[item, part][i] for i in range(10))
OWN = {i: make({p: int(w) for p, w in K[i, "page"].items()}.get, line(i, "tens"), line(i, "units")) for i in (A, B)}
check("key.tsv, 00011-002, pages by formula", K[A, "page"] == {p: f"{39 - p if p < 40 else p:02d}" for p in range(100)}, True)
for i in (A, B):
    check(f"key.tsv, {i}, no written page twice", len(set(K[i, "page"].values())), len(K[i, "page"]))
check("key.tsv, digit tables", [line(i, t) for i in (A, B) for t in ("tens", "units")], ["1342657980", "2187394560", "0864297531", "9812763450"])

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
off = lambda r, f: min(sum(a not in ("?", b) for a, b in zip(r["group"], f(n))) for n in r["n"] if f(n))
covered = lambda X, f: [r for r in X if any(f(n) for n in r["n"])]
total = lambda X: sum(r["k"] for r in X)
rnd = random.Random(1)


def test(what, X, f, want):
    X = covered(X, f)
    check(what, (sum(agrees(r, f) for r in X), len(X)), want)
    numbers, best = [r["n"] for r in X], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r, f, n) for r, n in zip(X, numbers)))
    print(f"     best of 200 shuffles {best} of {len(X)}")


for item, cases, new, places, halves, spread in (
        (A, 109, (35, 46), (122, 158), ((62, 78), (60, 80)), {0: 122, 1: 21, 2: 5, 3: 4, 4: 6}),
        (B, 69, (19, 35), (56, 77), ((35, 38), (21, 39)), {0: 56, 1: 16, 2: 3, 3: 2})):
    X = [r for r in P if r["item"] == item and r["case"] == "1"]
    check(f"{item}, one case per character", len({r["character"] for r in X}) == len(X) == total(X), True)
    for name, f in RULES.items():
        test(f"{item}, frozen rule, {name}", X, f, (int(item == B and name == "public code"), cases))
    N, f = [r for r in P if r["item"] == item and r["new_in_half_2"] == "1"], OWN[item]
    test(f"{item}, own rule, new characters of the second half", N, f, new)
    body = covered([r for r in P if r["item"] == item and r["part"][:4] == "body" and r["d"] >= 3], f)
    check(f"{item}, own rule, every place", (total([r for r in body if agrees(r, f)]), total(body)), places)
    for part, want in zip(("body-1", "body-2"), halves):
        H = [r for r in body if r["part"] == part]
        check(f"{item}, own rule, {part}", (total([r for r in H if agrees(r, f)]), total(H)), want)
    c = Counter()
    for r in body:
        c[off(r, f)] += r["k"]
    check(f"{item}, places by number of digits that differ", dict(sorted(c.items())), spread)
    other = covered(body, OWN[B if item == A else A])
    check(f"{item}, rule of the other item", total([r for r in other if agrees(r, OWN[B if item == A else A])]), 0)
for item, part, want in ((A, "address", (10, 13)), (B, "address", (9, 10)), (B, "signature", (5, 5))):
    X = [r for r in P if r["item"] == item and r["part"] == part and r["d"] >= 3]
    check(f"{item}, public code, {part}, three digits or more", (total([r for r in X if agrees(r, RULES["public code"])]), total(X)), want)

# after the measure: on 00011-003 page 34 stands at 26, not 27, on its three places
Q = {p: int(w) for p, w in K[B, "page"].items() if p != 33} | {34: 26, 35: 27, 36: 28, 37: 29}
g = make(Q.get, line(B, "tens"), line(B, "units"))
X = covered([r for r in P if r["item"] == B and r["part"][:4] == "body" and r["d"] >= 3], g)
check("00011-003, pages 34 to 37 moved after the measure (not a test)", (total([r for r in X if agrees(r, g)]), total(X)), (58, 76))
sys.exit(bool(failed))
