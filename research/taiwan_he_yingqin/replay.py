"""Recounts the figures of README.md from pairs.tsv, pairs2.tsv, second_copies.tsv and key.tsv. Exit code 1 if one differs.

    python replay.py

Only the three rules that fit are written here. The other 19 rules, and the split of -036 into halves, are not recounted.
The shuffles use their own seed, so the best one can differ a little from the figure of the measure.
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


def rule(page, tens, units, last):
    """Public number n: n - 1 is split into page, tens and units; each part goes through its own table."""
    def f(n):
        p, t, u = (n - 1) // 100, (n - 1) // 10 % 10, (n - 1) % 10
        return None if n < 1 or p > last else page(p) + tens[t] + units[u]
    return f


def page_dong(p):
    start = (41, 40, 21, 60, 61, 80, 81, 99)[p // 10]     # up, down, up, down ... by tens of pages
    return f"{start + p % 10 if p // 10 % 2 == 0 else start - p % 10:02d}"


RULES = {
    "東密": rule(page_dong, "0975324681", "6853914027", 78),
    "戰密": rule(lambda p: f"{p // 9}{p % 9 + 1}" if p >= 9 else f"0{9 - p}", "0759368142", "0975324681", 89),
    "師密": rule(lambda p: f"{99 - p if p < 20 else p - 19:02d}", "0759368142", "1357924680", 98),
}
CODE = {"004": "戰密", "027": "東密", "036": "東密", "037": "東密", "047": "師密", "050": "東密"}
fits = lambda g, w: w is not None and all(a in ("?", b) for a, b in zip(g, w))
agrees = lambda g, numbers, f: any(fits(g, f(n)) for n in numbers)

P, P2 = rows(HERE / "pairs.tsv"), rows(HERE / "pairs2.tsv")
for r in P + P2:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P + P2), True)

WANT = {"004": {"東密": 0, "戰密": 90, "師密": 0}, "027": {"東密": 130, "戰密": 0, "師密": 0},
        "036": {"東密": 46, "戰密": 0, "師密": 0}, "037": {"東密": 16, "戰密": 0, "師密": 0},
        "047": {"東密": 0, "戰密": 0, "師密": 57}, "050": {"東密": 116, "戰密": 0, "師密": 0}}
CASES = {"004": 97, "027": 149, "036": 65, "037": 17, "047": 66, "050": 124}
PLACES = {"004": (149, 165), "027": (234, 263), "036": (59, 81), "037": (21, 22), "047": (114, 127), "050": (214, 226)}
WHOLE = {"004": (39, 44), "027": (206, 233), "036": (30, 41), "037": (3, 3), "047": (92, 103), "050": (180, 190)}
for item, code in CODE.items():
    E = [r for r in P if r["item"] == item and r["case"] == "1"]
    check(f"{item}, characters (one case each)", (len(E), len({r["character"] for r in E})), (CASES[item],) * 2)
    for name, f in RULES.items():
        check(f"{item}, rule of {name}", sum(agrees(r["group"], r["n"], f) for r in E), WANT[item][name])
    f, numbers, best, rnd = RULES[code], [r["n"] for r in E], 0, random.Random(1)
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r["group"], n, f) for r, n in zip(E, numbers)))
    print(f"     best of 200 shuffles {best} of {len(E)}")
    for digits, want in ((3, PLACES), (4, WHOLE)):
        X = [r for r in P if r["item"] == item and r["part"] == "body" and r["d"] >= digits]
        check(f"{item}, all places, {digits} digits or more, {code}",
              (sum(r["k"] for r in X if agrees(r["group"], r["n"], f)), sum(r["k"] for r in X)), want[item])

body4 = lambda items: [r for r in P if r["item"] in items and r["part"] == "body" and r["d"] == 4]
votes = defaultdict(Counter)
for r in body4(("004", "027", "050")):
    votes[r["group"]][r["character"]] += r["k"]
table = {g: min(v, key=lambda c: (-v[c], c)) for g, v in votes.items()}
for items, want in ((("036", "037", "047"), (18, 19)), (("036",), (15, 16)), (("037",), (3, 3)), (("047",), (0, 0))):
    X = [r for r in body4(items) if r["group"] in table]
    check(f"same number, same character, {' '.join(items)}",
          (sum(r["k"] for r in X if table[r["group"]] == r["character"]), sum(r["k"] for r in X)), want)
plain = lambda n: f"{n:04d}"
for part, want in (("address", (28, 34)), ("signature", (15, 17))):
    X = [r for r in P if r["part"] == part and r["d"] >= 3]
    check(f"public code without key, {part}", (sum(r["k"] for r in X if agrees(r["group"], r["n"], plain)), sum(r["k"] for r in X)), want)

# second copies and the eight later telegrams: rule, agree, cases, then all places with three digits or more, and whole groups
MORE = {"036 copy 2": ("東密", 49, 63, (58, 77), (28, 40)), "047 copy 2": ("師密", 56, 66, (113, 128), (87, 98)),
        "081": ("師密", 84, 108, (138, 171), (74, 91)), "082": ("東密", 0, 136, (0, 195), (0, 93)),
        "087": ("東密", 0, 105, (0, 187), (0, 160)), "088": ("師密", 122, 156, (229, 269), (156, 180)),
        "00002-042": ("戰密", 20, 28, (23, 33), (2, 5)), "00002-045": ("戰密", 1, 2, (1, 2), (0, 0)),
        "00002-047": ("戰密", 28, 38, (29, 40), (2, 4)), "00002-051": ("戰密", 32, 33, (34, 35), (19, 20)),
        "00002-042 copy 2": ("戰密", 23, 34, (26, 39), (8, 12)), "00002-045 copy 2": ("戰密", 4, 6, (4, 6), (0, 0)),
        "00002-047 copy 2": ("戰密", 33, 43, (36, 47), (6, 8))}
for item, (code, hits, cases, three, four) in MORE.items():
    E = [r for r in P2 if r["item"] == item and r["case"] == "1"]
    f, numbers, best, rnd = RULES[code], [r["n"] for r in E], 0, random.Random(1)
    check(f"{item}, {code}", (sum(agrees(r["group"], r["n"], f) for r in E), len(E)), (hits, cases))
    check(f"{item}, the two other rules", max(sum(agrees(r["group"], r["n"], RULES[c]) for r in E) for c in RULES if c != code) <= 1, True)
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r["group"], n, f) for r, n in zip(E, numbers)))
    print(f"     best of 200 shuffles {best} of {len(E)}")
    for digits, want in ((3, three), (4, four)):
        X = [r for r in P2 if r["item"] == item and r["part"] == "body" and r["d"] >= digits]
        check(f"{item}, all places, {digits} digits or more, {code}",
              (sum(r["k"] for r in X if agrees(r["group"], r["n"], f)), sum(r["k"] for r in X)), want)
votes = defaultdict(Counter)
for r in body4(("047",)):
    votes[r["group"]][r["character"]] += r["k"]
table = {g: min(v, key=lambda c: (-v[c], c)) for g, v in votes.items()}
for item, want in (("081", (14, 15)), ("088", (33, 34))):
    X = [r for r in P2 if r["item"] == item and r["part"] == "body" and r["d"] == 4 and r["group"] in table]
    check(f"same number, same character, 047 to {item}",
          (sum(r["k"] for r in X if table[r["group"]] == r["character"]), sum(r["k"] for r in X)), want)
check("second_copies.tsv: places that differ", Counter(r["item"] for r in rows(HERE / "second_copies.tsv")), {"036": 38, "047": 15, "00002-042": 41, "00002-045": 61, "00002-047": 27})

K = rows(HERE / "key.tsv")
check("key.tsv: rows by code and status", dict(Counter((r["code"], r["status"]) for r in K)),
      {("東密", "measured"): 180, ("東密", "exploratory"): 56, ("戰密", "measured"): 44, ("戰密", "exploratory"): 24,
       ("師密", "exploratory"): 205})
check("key.tsv: rule_agrees", all((r["rule_agrees"] == "yes") == agrees(r["group"], [int(n) for n in r["public_numbers"].split()],
      RULES[r["code"]]) for r in K), True)
sys.exit(bool(failed))
