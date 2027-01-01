"""Recounts the figures of README.md from pairs.tsv. Exit code 1 if one differs.

    python replay.py

Five of the 25 rules are written here; the 20 others are in the folders named in README.md and are not recounted.
The shuffles use their own seed, so the best one can differ a little from the figure of the measure.
"""
import csv, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
failed = 0


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def make(page, tens, units, last):
    """Public number n: n - 1 is split into page, tens and units; each part goes through its own table."""
    def f(n):
        p, t, u = (n - 1) // 100, (n - 1) // 10 % 10, (n - 1) % 10
        return None if n < 1 or p > last else f"{page(p):02d}{tens[t]}{units[u]}"
    return f


def page_dong(p):
    start = (41, 40, 21, 60, 61, 80, 81, 99)[p // 10]     # up, down, up, down ... by tens of pages
    return start + p % 10 if p // 10 % 2 == 0 else start - p % 10


RULES = {
    "東密": make(page_dong, "0975324681", "6853914027", 78),
    "public code": lambda n: f"{n:04d}",
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680", 98),
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681", 89),
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890", 98),
}
fits = lambda group, value: value is not None and all(a in ("?", b) for a, b in zip(group, value))
agrees = lambda group, numbers, f: any(fits(group, f(n)) for n in numbers)

P = []
with open(HERE / "pairs.tsv", encoding="utf-8") as h:
    for r in csv.DictReader(h, delimiter="\t"):
        r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
        P.append(r)
body = [r for r in P if r["part"] == "body"]
whole = [r for r in body if r["d"] == 4]
cases = [r for r in body if r["case"] == "1"]
three = [r for r in body if r["d"] >= 3]
count = lambda rs, f, k=lambda r: r["k"]: (sum(k(r) for r in rs if agrees(r["group"], r["n"], f)), sum(map(k, rs)))
one = lambda r: 1

dong = RULES["東密"]
check("example 軍 6511", dong(6511), "8696")
for name, f in RULES.items():
    check(f"main count, {name}", count(whole, f), (121 if name == "東密" else 0, 130))
    check(f"one case per character, {name}", count(cases, f, one), (109 if name == "東密" else 0, 118))
groups, numbers = [r["group"] for r in whole for _ in range(r["k"])], [r["n"] for r in whole for _ in range(r["k"])]
rnd, best = random.Random(1), 0
for _ in range(200):
    rnd.shuffle(numbers)
    best = max(best, sum(agrees(g, n, dong) for g, n in zip(groups, numbers)))
print(f"     東密, best of 200 shuffles {best} of {len(groups)}")
check("東密 over the bar", 121 / 130 >= max(.85, best / 130 + .30), True)
check("every place, three digits or more, 東密", count(three, dong), (140, 150))
table = [r for r in whole if r["wang_jun_table"]]
check("table of 王俊", (sum(r["k"] for r in table if r["wang_jun_table"] == r["character"]), sum(r["k"] for r in table)), (42, 42))
new = [r for r in cases if r["new_character"] != "no"]
check("characters not in the table of 王俊", count(new, dong, one), (72, 79))
check("nor on the other 東密 sheets", count([r for r in new if r["new_character"] == "yes"], dong, one), (43, 46))
absent = [r for r in whole if not r["wang_jun_table"]]
check("whole groups not in the table of 王俊", count(absent, dong, one), (64, 72))
for part, want in (("address", (8, 8)), ("signature", (6, 8))):
    check(f"public code, {part}", count([r for r in P if r["part"] == part and r["d"] >= 3], RULES["public code"]), want)
check("rule_agrees", all((r["rule_agrees"] == "yes") == agrees(r["group"], r["n"], dong) for r in body), True)
sys.exit(bool(failed))
