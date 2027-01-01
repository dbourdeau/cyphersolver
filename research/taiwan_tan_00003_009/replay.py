"""Recounts the figures of README.md from pairs.tsv, pairs_second_copy_044.tsv and key.tsv. Exit code 1 if one differs.

    python replay.py

The shuffles use their own seed: the best one can differ a little from the figure of the measure. The rules of other
folders, except those written out below, are not run again.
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
JIE = make(lambda p: p + 15, "9358614027", "8635190472")
RULES = {
    "傑密": JIE,
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"),
    "東密": make(lambda p: None if p > 79 else DONG[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"),
    "public code": lambda n: f"{n:04d}",
}
P, S = rows(HERE / "pairs.tsv"), rows(HERE / "pairs_second_copy_044.tsv")
for r in P + S:
    r["n"], r["k"] = [int(x) for x in r["public_numbers"].split()], int(r["places"])
    r["d"] = 4 - r["group"].count("?")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(public[r["character"]] <= set(r["n"]) for r in P + S), True)


def agrees(group, numbers, rule):
    return any(v is not None and all(a in ("?", b) for a, b in zip(group, v)) for v in map(rule, numbers))


def cases(items, without=()):
    seen, out = set(without), []
    for item in items:
        for r in P:
            if r["item"] == item and r["counted"] == "1" and r["character"] not in seen:
                seen.add(r["character"])
                out.append(r)
    return out


def measure(what, X, rule, want):
    check(what, (sum(agrees(r["group"], r["n"], rule) for r in X), len(X)), want)
    rnd, numbers, best = random.Random(1), [r["n"] for r in X], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r["group"], n, rule) for r, n in zip(X, numbers)))
    print(f"     best of 200 shuffles {best} of {len(X)}")


LEARN = "00003-009"
OTHERS = ["00012-001", "00003-035", "00005-014", "00005-006"]
old = {r["character"] for r in P if r["item"] == LEARN and r["part"] == "body" and r["d"] >= 3}
SIZE = {LEARN: 33, "00012-001": 41, "00003-035": 8, "00005-014": 24, "00005-006": 56, "00026-020": 32, "00002-044": 15}
FIT = {("傑密", LEARN): 29, ("傑密", "00012-001"): 36, ("傑密", "00003-035"): 6, ("傑密", "00005-014"): 16, ("傑密", "00005-006"): 45,
       ("戰密", "00026-020"): 31, ("師密", "00002-044"): 12}
for item, n in SIZE.items():
    for code, rule in RULES.items():
        got = sum(agrees(r["group"], r["n"], rule) for r in cases([item])), len(cases([item]))
        check(f"{item}, {code}", got, (FIT.get((code, item), 0), n))
measure("戰密 on 00026-020", cases(["00026-020"]), RULES["戰密"], (31, 32))
measure("師密 on 00002-044", cases(["00002-044"]), RULES["師密"], (12, 15))
second = [r for r in S if r["counted"] == "1"]
measure("師密 on 00002-044, second copy", second, RULES["師密"], (10, 12))
for code, rule in RULES.items():
    if code != "師密":
        check(f"00002-044, second copy, {code}", sum(agrees(r["group"], r["n"], rule) for r in second), 0)
for items, want in ((OTHERS[:1], (33, 38)), (OTHERS[:2], (38, 45)), (OTHERS[2:3], (12, 20)), (OTHERS[:3], (47, 62)), (OTHERS[3:], (39, 49)), (OTHERS, (83, 106))):
    measure("傑密, characters not in 00003-009: " + " ".join(items), cases(items, old), JIE, want)

# afterwards: which digit stands for each tens and units digit, one-number characters, all places with two digits or more
page, tens, units = Counter(), defaultdict(Counter), defaultdict(Counter)
for r in P:
    if r["code"] == "傑密" and r["part"] == "body" and len(r["n"]) == 1 and JIE(r["n"][0]):
        m, g = r["n"][0] - 1, r["group"]
        if "?" not in g[:2]:
            page[int(g[:2]) - m // 100] += r["k"]
        for d, t, c in ((g[2], tens, m // 10 % 10), (g[3], units, m % 10)):
            if d != "?":
                t[c][d] += r["k"]
top = lambda t: "".join(t[i].most_common(1)[0][0] for i in range(10))
check("written page less public page is 15", (page[15], sum(page.values())), (258, 286))
check("most frequent tens and units digits", (top(tens), top(units)), ("9358614027", "8635190472"))
right = lambda t: (sum(c.most_common(1)[0][1] for c in t.values()), sum(sum(c.values()) for c in t.values()))
print("     tens", right(tens), "units", right(units), "page differences", page.most_common(4))
codes = [JIE(n) for n in range(1, 8501)]
check("傑密: different groups for 8500 public numbers", len(set(codes)), 8500)
check("rule_agrees", all((r["rule_agrees"] == "yes") == agrees(r["group"], r["n"], RULES[r["code"]]) for r in P if r["part"] == "body"), True)
K = rows(HERE / "key.tsv")
check("key.tsv: rows by code, rule and status", dict(Counter((r["code"], r["rule_agrees"], r["status"]) for r in K)),
      {("傑密", "no", "exploratory"): 10, ("傑密", "yes", "exploratory"): 32, ("師密", "no", "exploratory"): 1,
       ("師密", "yes", "exploratory"): 2, ("戰密", "no", "exploratory"): 1, ("戰密", "yes", "measured"): 22})
sys.exit(bool(failed))
