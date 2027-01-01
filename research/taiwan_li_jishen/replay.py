"""Recounts the figures of README.md from the pairs and the keys. Exit code 1 if one differs.

    python replay.py

Five of the 24 frozen rules and the candidate are written below. The other 19, and the rules learned by program, are not recounted.
The shuffles use their own seed, so the best one can differ a little from the figure of the measure.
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


K = rows(HERE / "key.tsv")
PAGE = {int(r["public"]): int(r["written"]) for r in K if r["part"] == "page"}
DIGIT = "".join(r["written"] for r in sorted((r for r in K if r["part"] != "page"), key=lambda r: int(r["public"])))
DONG = (41, 40, 21, 60, 61, 80, 81, 99)
RULES = {
    "public code": lambda n: f"{n:04d}",
    "東密": make(lambda p: None if p > 78 else DONG[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"),
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"),
    "candidate for 勝密": make(PAGE.get, DIGIT, DIGIT),
}
fits = lambda g, w: w is not None and all(a in ("?", b) for a, b in zip(g, w))
agrees = lambda r, f, numbers=None: any(fits(r["group"], f(n)) for n in (numbers or r["n"]))

P = rows(HERE / "pairs.tsv")
for r in P:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P), True)

RULE = RULES["candidate for 勝密"]
rnd = random.Random(1)


def test(what, X, f, want):
    check(what, (sum(agrees(r, f) for r in X), len(X)), want)
    numbers, best = [r["n"] for r in X], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r, f, n) for r, n in zip(X, numbers)))
    print(f"     best of 200 shuffles {best} of {len(X)}")


A = [r for r in P if r["case"] == "1"]
for name in ("public code", "東密", "師密", "戰密", "希密"):
    test(f"frozen rule, {name}", A, RULES[name], (0, 46))
B = [r for r in P if r["new_in_half_2"] == "1"]
test("candidate, new characters of the second half", B, RULE, (14, 19))
test("the same without the four seen before", [r for r in B if r["seen_before_rule"] == "0"], RULE, (11, 16))
for parts, digits, want in ((("body-1",), 3, (27, 30)), (("body-2",), 3, (18, 23)), (("body-1", "body-2"), 3, (45, 53)),
                            (("body-1",), 2, (50, 55)), (("body-2",), 2, (49, 56)), (("body-1", "body-2"), 4, (9, 9))):
    X = [r for r in P if r["part"] in parts and r["d"] >= digits and any(RULE(n) for n in r["n"])]
    check(f"candidate, all places of {' and '.join(parts)}, {digits} digits or more",
          (sum(r["k"] for r in X if agrees(r, RULE)), sum(r["k"] for r in X)), want)
for part, want in (("address", (6, 7)), ("signature", (3, 3))):
    X = [r for r in P if r["part"] == part]
    check(f"public code, {part}, two digits or more", (sum(r["k"] for r in X if agrees(r, RULES["public code"])), sum(r["k"] for r in X)), want)
pages = [r for r in K if r["part"] == "page"]
check("key.tsv: pages, seen, seen in the second half only",
      (len(pages), sum(r["status"] != "extrapolated" for r in pages), sum(r["places_half_1"] == "0" and r["places_half_2"] not in ("0", "") for r in pages)), (79, 36, 11))
check("key.tsv: no written page twice, no digit twice", (len(set(PAGE.values())), len(set(DIGIT))), (79, 10))

# the seven other sheets, the rule unchanged
T = rows(HERE / "pairs_tests.tsv")
for r in T:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
check("public numbers of the other sheets", all(public[r["character"]] <= set(r["n"]) for r in T), True)
SEEN = {int(r["public"]) for r in pages if r["status"] != "extrapolated"}
for item, want, new, cases in (("00002-038", (28, 38), (9, 14), 38), ("00005-019", (75, 82), (28, 29), 83), ("00002-053", (72, 95), (22, 33), 95),
                               ("00002-024", (77, 84), (29, 29), 85), ("00002-029", (65, 73), (18, 20), 73), ("00005-004", (13, 19), (2, 5), 19),
                               ("00002-011", (0, 26), (0, 8), 26)):
    X = [r for r in T if r["item"] == item and r["case"] == "1"]
    check(f"{item}, characters", len(X), cases)
    for name in ("public code", "東密", "師密", "戰密", "希密"):
        if (k := sum(agrees(r, RULES[name]) for r in X)) > 2:
            check(f"{item}, frozen rule {name}, at most 2", k, 2)
    X = [r for r in X if any(RULE(n) for n in r["n"])]
    test(f"{item}, the rule of 勝密", X, RULE, want)
    E = [r for r in X if all((n - 1) // 100 not in SEEN for n in r["n"])]
    check(f"{item}, on extrapolated pages", (sum(agrees(r, RULE) for r in E), len(E)), new)
X = [r for r in T if r["part"] != "body" and r["item"] != "00005-004"]
check("public code, address and signature of six sheets", (sum(r["k"] for r in X if agrees(r, RULES["public code"])), sum(r["k"] for r in X)), (77, 89))
Q = [r for r in rows(HERE / "key_refined.tsv") if r["part"] == "page"]
check("key_refined.tsv: the frozen pages, plus 46 -> 90", {int(r["public"]): int(r["written"]) for r in Q} == {**PAGE, 46: 90}, True)
check("key_refined.tsv: extrapolated on the first sheet, seen since, still not seen",
      (len(PAGE) - len(SEEN), sum(int(r["public"]) not in SEEN and r["places_agree"] != "0" for r in Q if r["public"] != "46"), sum(r["places_agree"] == "0" for r in Q)), (43, 30, 13))

# part 3: three later sheets, which name other codes
T = rows(HERE / "pairs_tests_2.tsv")
for r in T:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
check("public numbers of the three later sheets", all(public[r["character"]] <= set(r["n"]) for r in T), True)
X2 = defaultdict(dict)
for r in rows(HERE / "key_exploratory.tsv"):
    X2[r["code"], r["part"]][int(r["public"])] = r["written"]


def exploratory(code):
    page, tens = X2[code, "page"], X2[code, "tens"]

    def f(n):
        p, t, u = (n - 1) // 100, (n - 1) // 10 % 10, (n - 1) % 10
        if code == "新捷密":
            return page[p] + X2[code, "units"][u] + tens[t]
        return page[p] + tens[t] + X2[code, "units on odd pages" if p % 2 else "units on even pages"][u]
    return f


NEW = {c: exploratory(c) for c in ("深密", "新捷密")}
for c, f in NEW.items():
    check(f"{c}, 10,000 numbers, distinct groups", len({f(n) for n in range(1, 10001)}), 10000)
for item, cases, sheng, zhan, own in (("00002-035", 106, (0, 106), (0, 106), ("深密", (85, 106))),
                                      ("00011-013", 123, (0, 122), (0, 123), ("新捷密", (109, 123))),
                                      ("00011-017", 132, (0, 131), (91, 132), None)):
    X = [r for r in T if r["item"] == item and r["case"] == "1"]
    check(f"{item}, characters", len(X), cases)
    test(f"{item}, the rule of 勝密", [r for r in X if any(RULE(n) for n in r["n"])], RULE, sheng)
    test(f"{item}, the rule of 戰密", [r for r in X if any(RULES["戰密"](n) for n in r["n"])], RULES["戰密"], zhan)
    for name in ("public code", "東密", "師密", "希密"):
        if (k := sum(agrees(r, RULES[name]) for r in X)) > 1:
            check(f"{item}, frozen rule {name}, at most 1", k, 1)
    if own:
        test(f"{item}, the rule of {own[0]} on the sheet it was made from (a fit, not a test)", X, NEW[own[0]], own[1])

# part 4: one more sheet that names 勝密, and the missing line of 00011-017
U = rows(HERE / "pairs_tests_3.tsv")
for r in U:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
check("public numbers of part 4", all(public[r["character"]] <= set(r["n"]) for r in U), True)
X = [r for r in U if r["item"] == "00003-014" and r["case"] == "1"]
test("00003-014, the rule of 勝密", X, RULE, (30, 39))
E = [r for r in X if all((n - 1) // 100 not in SEEN for n in r["n"])]
check("00003-014, on extrapolated pages", (sum(agrees(r, RULE) for r in E), len(E)), (10, 15))
for name in ("public code", "東密", "師密", "戰密", "希密"):
    check(f"00003-014, frozen rule {name}", sum(agrees(r, RULES[name]) for r in X), 0)
for c, f in NEW.items():
    check(f"00003-014, exploratory rule of {c}", sum(agrees(r, f) for r in X), 0)
ADDED = [r for r in U if r["item"] == "00011-017 line 13"]
OLD = [r for r in T if r["item"] == "00011-017" and r["part"] == "body"]
test("00011-017 with the added line, the rule of 戰密", [r for r in OLD + ADDED if r["case"] == "1"], RULES["戰密"], (93, 135))
for what, X, want in (("before", OLD, (131, 178)), ("the added line alone", ADDED, (6, 7)), ("after", OLD + ADDED, (137, 185))):
    X = [r for r in X if r["d"] >= 3]
    check(f"00011-017, 戰密, places with three digits or more, {what}", (sum(r["k"] for r in X if agrees(r, RULES["戰密"])), sum(r["k"] for r in X)), want)
sys.exit(bool(failed))
