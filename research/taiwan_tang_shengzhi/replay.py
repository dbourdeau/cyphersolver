"""Recounts the figures of README.md from pairs.tsv, pairs_second_copy.tsv and second_copy_differences.tsv. Exit code 1 if one differs.

    python replay.py

A group agrees when every settled digit is the one the rule gives for a public number of its character.
Only the public code and four of the 28 private rules are written here. The order of the groups is not published, so the
additive key and the split into halves are not recounted. The shuffles use their own seed: the best one can differ a little.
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


START = (41, 40, 21, 60, 61, 80, 81, 99)
RULES = {
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),
    "public code": lambda n: f"{n:04d}",
    "東密": make(lambda p: None if p > 79 else START[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"),
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"),
}
SHI, PLAIN = RULES["師密"], RULES["public code"]


def distance(g, numbers, f):
    """Fewest settled digits that differ, over the public numbers of the character."""
    return min((sum(a not in ("?", b) for a, b in zip(g, f(n))) for n in numbers if f(n)), default=9)


P = rows(HERE / "pairs.tsv")
for r in P:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P), True)
check("shi_mi_agrees", all((r["shi_mi_agrees"] == "yes") == (distance(r["group"], r["n"], SHI) == 0) for r in P), True)

E = [r for r in P if r["case"] == "1"]
check("one case for each character", len({r["character"] for r in E}), len(E))
for name, f in RULES.items():
    check(f"main measure, {name}", (sum(distance(r["group"], r["n"], f) == 0 for r in E), len(E)), (72 if name == "師密" else 0, 99))
numbers, best, rnd = [r["n"] for r in E], 0, random.Random(1)
for _ in range(200):
    rnd.shuffle(numbers)
    best = max(best, sum(distance(r["group"], n, SHI) == 0 for r, n in zip(E, numbers)))
print(f"     師密: best of 200 shuffles {best} of {len(E)}")
check("師密 reaches the bar of 0.85", 72 / 99 >= .85, False)
check("師密, digits that differ, cases", sorted(Counter(distance(r["group"], r["n"], SHI) for r in E).items()), [(0, 72), (1, 19), (2, 2), (3, 4), (4, 2)])


def count(part, f, test):
    X = [r for r in P if r["part"] == part and test(r["d"])]
    return sum(r["k"] for r in X if distance(r["group"], r["n"], f) == 0), sum(r["k"] for r in X)


check("師密, every place, three digits or more", count("body", SHI, lambda d: d >= 3), (88, 118))
check("師密, whole groups", count("body", SHI, lambda d: d == 4), (65, 85))
check("public code, address, three digits or more", count("address", PLAIN, lambda d: d >= 3), (15, 17))
T = [r for r in P if r["part"] == "body" and r["d"] == 4 and r["table_5761"]]
check("table of 師密 made from item 00010-053", (sum(r["k"] for r in T if r["character"] in r["table_5761"]), sum(r["k"] for r in T)), (15, 17))

print("second copy")
Q = rows(HERE / "pairs_second_copy.tsv")
for r in Q:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
F = [r for r in Q if r["case"] == "1"]
for name, f in RULES.items():
    check(f"second copy, {name}", (sum(distance(r["group"], r["n"], f) == 0 for r in F), len(F)), (71 if name == "師密" else 0, 95))
numbers, best = [r["n"] for r in F], 0
for _ in range(200):
    rnd.shuffle(numbers)
    best = max(best, sum(distance(r["group"], n, SHI) == 0 for r, n in zip(F, numbers)))
print(f"     師密: best of 200 shuffles {best} of {len(F)}")
three = [r for r in Q if r["part"] == "body" and r["d"] >= 3]
for what, X, want in (("every place, three digits or more", three, (87, 113)), ("whole groups", [r for r in three if r["d"] == 4], (61, 77))):
    check(f"second copy, 師密, {what}", (sum(r["k"] for r in X if distance(r["group"], r["n"], SHI) == 0), sum(r["k"] for r in X)), want)
check("second copy, digits that differ, cases", sorted(Counter(distance(r["group"], r["n"], SHI) for r in F).items()), [(0, 71), (1, 18), (2, 2), (3, 3), (4, 1)])
T = [r for r in Q if r["part"] == "body" and r["d"] == 4 and r["table_5761"]]
check("second copy, table of 師密 made from item 00010-053", (sum(r["k"] for r in T if r["character"] in r["table_5761"]), sum(r["k"] for r in T)), (14, 15))
no_signature = [r for r in E if (r["group"], r["character"]) not in (("088?", "唐"), ("4932", "生"))]
check("first copy without the two groups of the signature", (sum(distance(r["group"], r["n"], SHI) == 0 for r in no_signature), len(no_signature)), (72, 97))
V = rows(HERE / "second_copy_differences.tsv")
check("places that differ between the copies", len(V), 19)
move = [sum(r[f"agrees_{c}"] in v for r in V) for c in (1, 2) for v in (("yes",), ("yes", "no"))]
check("they account for the change of the count (88 of 116 to 87 of 113, every place, signature left out)", (88 - move[0] + move[2], 116 - move[1] + move[3]), (87, 113))
sys.exit(bool(failed))
