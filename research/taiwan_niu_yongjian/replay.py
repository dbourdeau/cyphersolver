"""Recounts the figures of README.md from pairs.tsv. Exit code 1 if one differs.

    python replay.py

A case is one character, at its first place in the body with three digits or more settled, for which the rule gives a
group. It agrees when every settled digit is the one the rule gives for a public number of that character. Ten of the
44 rules are written here; the shuffles use their own seed, so the best one can differ a little.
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


def make(page, tens, units, odd=None, swap=False):
    """n - 1 is split into page (hundreds), tens and units; each part is renumbered."""
    def f(n):
        m = n - 1
        p = page(m // 100) if m >= 0 else None
        if p is None or not 0 <= p <= 99:
            return None
        t, u = tens[m // 10 % 10], (odd if odd and m // 100 % 2 else units)[m % 10]
        return f"{p:02d}" + (u + t if swap else t + u)
    return f


# 會密 as frozen in #5795: public page (two digits), then the page written
HUI = {int(x[:2]): int(x[2:]) for x in """0025 0137 0248 0319 0432 0529 0639 0708 0956 1049 1164 1359 1486 1505 1636 1751 1807 1917 2074 2154 2291 2350
2423 2561 2612 2726 2860 3044 3185 3240 3346 3527 3679 3878 3968 4084 4130 4355 4425 4757 4822 4914 5077 5258
5328 5509 5743 5889 6062 6138 6210 6366 6501 6611 6783 6865 6953 7031 7115 7269 7381 7871""".split()}
DONG = (41, 40, 21, 60, 61, 80, 81, 99)
RULES = {
    "會密": make(HUI.get, "9358614027", "6853914027"),
    "public code": lambda n: f"{n:04d}",
    "東密": make(lambda p: None if p > 78 else DONG[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"),
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"),
    "candidate A": make(lambda p: 0 if p == 0 else (30, 50, 70, 90, 20, 40, 60, 80)[(p - 1) // 10] - (p - 1) % 10 if p <= 80 else None, "1345068792", "1542078936"),
    "candidate B": make(lambda p: p + 51 if p < 49 else p - 48, "0864297531", "2418639570"),
    "candidate C": make(lambda p: 34 + p if p < 15 else (48 - p) % 100, "9358614027", "1357924680", "3519287460"),
    "candidate D": make(lambda p: 96 - p if p < 38 else p - 38 if p < 97 else p, "7684951320", "4867025139", swap=True),
}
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


def test(what, X, f, want, verdict):
    X = [r for r in X if any(f(n) for n in r["n"])]
    hits, numbers, rnd, best = sum(fits(r, f) for r in X), [r["n"] for r in X], random.Random(1), 0
    check(what, (hits, len(X)), want)
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(fits(r, f, n) for r, n in zip(X, numbers)))
    check(f"  reaches the bar (best shuffle {best / len(X):.3f})", hits / len(X) >= 0.85 and hits / len(X) >= best / len(X) + 0.30, verdict)


WANT = {("00003-007", "1"): ((77, 89), True, (104, 121), (37, 44), {"candidate C": 1, "candidate D": 1}),
        ("00003-007", "2"): ((63, 82), False, (91, 116), (27, 29), {"candidate D": 2}),
        ("00003-003", "1"): ((12, 20), False, (13, 21), (5, 9), {})}
for (item, copy), (want, verdict, places, whole, some) in WANT.items():
    X = [r for r in P if (r["item"], r["copy"], r["part"]) == (item, copy, "body")]
    E = [r for r in X if r["case"] == "1"]
    test(f"{item}, copy {copy}, 會密", E, RULES["會密"], want, verdict)
    for d, w in ((3, places), (4, whole)):
        Y = [r for r in X if r["d"] >= d and any(RULES["會密"](n) for n in r["n"])]
        check(f"  places with {d} digits or more", (sum(r["k"] for r in Y if fits(r, RULES["會密"])), sum(r["k"] for r in Y)), w)
    for name, f in RULES.items():
        if name != "會密":
            test(f"{item}, copy {copy}, {name}", E, f, (some.get(name, 0), len([r for r in E if any(f(n) for n in r["n"])])), False)
A, B = ({r["character"]: fits(r, RULES["會密"]) for r in P if (r["item"], r["copy"], r["case"]) == ("00003-007", c, "1") and any(map(RULES["會密"], r["n"]))} for c in "12")
both = A.keys() & B.keys()
check("00003-007, characters that are cases in both copies; agree in both, first only, second only, neither",
      (len(both), sum(A[c] and B[c] for c in both), sum(A[c] and not B[c] for c in both), sum(B[c] and not A[c] for c in both), sum(not A[c] and not B[c] for c in both)), (70, 59, 2, 1, 8))
check("  cases of the first copy only, of the second only", ((sum(A[c] for c in A.keys() - both), len(A.keys() - both)), (sum(B[c] for c in B.keys() - both), len(B.keys() - both))), ((16, 19), (3, 12)))
sys.exit(bool(failed))
