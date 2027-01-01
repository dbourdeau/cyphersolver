"""Recounts the figures of README.md from pairs.tsv and key.tsv. Exit code 1 if one differs.

    python replay.py

Places on the forms are not published. The additive key needs them and is not recounted. The shuffles here use their
own seed, so the best one can differ a little from the figure of the measure.
"""
import csv, random, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUN = HERE.parents[1] / "targets" / "sunyatsen"
TENS, UNITS = "0975324681", "6853914027"            # the rule of the code 東密
TENS_003, UNITS_003 = "0759368142", "1357924680"    # item 003, exploratory
failed = 0


def rows(path, sep="\t"):
    with open(path, encoding="utf-8") as h:
        return list(csv.DictReader(h, delimiter=sep))


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def page(p):
    start = (41, 40, 21, 60, 61, 80, 81, 99)[p // 10]     # up, down, up, down ... by tens of pages
    return start + p % 10 if p // 10 % 2 == 0 else start - p % 10


def encode(n):
    m = n - 1
    if not 0 <= m < 7900:
        return None
    return f"{page(m // 100):02d}{TENS[m // 10 % 10]}{UNITS[m % 10]}"


def encode_003(n):
    m = n - 1
    p = m // 100
    return f"{99 - p if p < 20 else p - 19:02d}{TENS_003[m // 10 % 10]}{UNITS_003[m % 10]}"


def fits(group, value):
    return value is not None and all(a in ("?", b) for a, b in zip(group, value))


def agrees(r, rule=encode, numbers=None):
    return any(fits(r["group"], rule(n)) for n in (numbers or r["n"]))


P = rows(HERE / "pairs.tsv")
for r in P:
    r["n"], r["k"] = [int(x) for x in r["public_numbers"].split()], int(r["places"])
    r["d"] = 4 - r["group"].count("?")
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(not public[r["character"]] or public[r["character"]] <= set(r["n"]) for r in P), True)
total = lambda rs, test=lambda r: True: sum(r["k"] for r in rs if test(r))
body = lambda what, digits: [r for r in P if r["set"] == what and r["part"] == "body" and r["d"] >= digits]

votes = defaultdict(Counter)
for r in body("learned", 4):
    votes[r["group"]][r["character"]] += r["k"]
table = {g: min(v, key=lambda c: (-v[c], c)) for g, v in votes.items()}
seen = [r for r in body("measured", 4) if r["group"] in table]
check("M1, same number, same character", (total(seen, lambda r: table[r["group"]] == r["character"]), total(seen)), (123, 127))
rnd, chars, best = random.Random(1), [r["character"] for r in seen for _ in range(r["k"])], 0
groups = [r["group"] for r in seen for _ in range(r["k"])]
for _ in range(200):
    rnd.shuffle(chars)
    best = max(best, sum(table[g] == c for g, c in zip(groups, chars)))
print("     best of 200 shuffles", best, "of", len(chars))

new = [r for r in P if r["new_character_test"] == "1"]
check("M2, rule on characters not in the learning part", (sum(map(agrees, new)), len(new)), (60, 67))
numbers, best = [r["n"] for r in new], 0
for _ in range(200):
    rnd.shuffle(numbers)
    best = max(best, sum(agrees(r, encode, n) for r, n in zip(new, numbers)))
print("     best of 200 shuffles", best, "of", len(new))

for what, want in (("learned", ((174, 209), (321, 383))), ("measured", ((264, 283), (410, 442)))):
    got = tuple((total(X, agrees), total(X)) for X in (body(what, 4), body(what, 3)))
    check(f"rule on the {what} part, whole groups, then three digits or more", got, want)
for item, want in (("001", (47, 49)), ("096", (26, 32)), ("097", (191, 202))):
    X = [r for r in body("measured", 4) if r["item"] == item]
    check(f"rule on {item}, whole groups", (total(X, agrees), total(X)), want)
other = [r for r in P if r["item"] == "003" and r["part"] == "body" and r["d"] >= 3]
check("item 003, rule of 東密", (total(other, agrees), total(other)), (0, 51))
check("item 003, its own candidate rule", (total(other, lambda r: agrees(r, encode_003)), total(other)), (45, 51))
plain = lambda r: agrees(r, lambda n: f"{n:04d}")
for part, want in (("address", (9, 15)), ("body", (2, 442)), ("signature", (16, 16))):
    X = [r for r in P if r["set"] == "measured" and r["part"] == part and r["d"] >= 3]
    check(f"public code without key, measured part, {part}", (total(X, plain), total(X)), want)

K = rows(HERE / "key.tsv")
check("key.tsv: rows, numbers", (len(K), len({r["group"] for r in K})), (264, 260))
check("key.tsv: status and rule", dict(Counter((r["status"], r["rule_agrees"]) for r in K)),
      {("exploratory", "no"): 53, ("exploratory", "yes"): 163, ("measured", "yes"): 48})
check("key.tsv: rule_agrees", all((r["rule_agrees"] == "yes") == any(encode(int(n)) == r["group"] for n in r["public_numbers"].split()) for r in K), True)
codes = [encode(n) for n in range(1, 7901)]
check("different groups for the 7900 public numbers", len(set(codes)), 7900)
sys.exit(bool(failed))
