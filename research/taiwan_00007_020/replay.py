"""Recounts the figures of README.md. Exit code 1 if one differs.

    python replay.py

The place of each pair on the form is not published, so the additive-key test (which needs the places) cannot be
replayed from here. The rule below was completed AFTER the measures: its counts are not a test.
"""
import csv, random, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUN = HERE.parents[1] / "targets" / "sunyatsen"
TENS, UNITS = "0975324681", "2187394560"
failed = 0


def rows(path, sep="\t"):
    with open(path, encoding="utf-8") as h:
        return list(csv.DictReader(h, delimiter=sep))


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def rule(number):
    """Public number -> group. Exploratory rule; pages 00 to 88 only."""
    m = int(number) - 1
    p, t, u = m // 100, m // 10 % 10, m % 10
    if not 0 <= p <= 88:
        return None
    page = 0 if p == 0 else 11 - p if p <= 10 else 99 - p
    return f"{page:02d}{TENS[t]}{UNITS[u]}"


NUM = {}
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        NUM.setdefault(r["character"], set()).update(r["code"].split())
pairs = [dict(r, places=int(r["places"]), numbers=r["public_numbers"].split()) for r in rows(HERE / "pairs.tsv")]
read = [r for r in pairs if r["character"] != "?"]
part = lambda *ps: [r for r in read if r["part"] in ps]
total = lambda rs: sum(r["places"] for r in rs)
public = lambda r: r["group"] in r["numbers"]
fits = lambda r: any(rule(n) == r["group"] for n in r["numbers"])

for r in read:
    if not NUM.get(r["character"], set()) <= set(r["numbers"]):
        check("public numbers of " + r["character"], r["numbers"], sorted(NUM[r["character"]]))
body = part("body_first_half", "body_second_half")
check("settled four-digit groups", total(pairs), 49)
check("of these, with a settled character", total(read), 47)
check("public code, all", total(filter(public, read)), 5)
check("public code, body", (total(filter(public, body)), total(body)), (1, 42))
same = Counter()
for r in read:
    same[r["group"]] += r["places"]
check("groups seen twice", sum(k > 1 for k in same.values()), 4)
check("groups with two different characters", len({r["group"] for r in read}) - len({(r["group"], r["character"]) for r in read}), 0)

# The measure: tables of tens and units learned on the first half, last two digits predicted on the second half.
tens, units = {}, {}
one = lambda r: r["numbers"][0]
first, second = part("body_first_half"), part("body_second_half")
for r in first:
    tens.setdefault(one(r)[2], Counter())[r["group"][2]] += r["places"]
    units.setdefault(one(r)[3], Counter())[r["group"][3]] += r["places"]
best = lambda c: min(c, key=lambda d: (-c[d], d))
seen = {(r["group"], r["character"]) for r in first}
new = [r for r in second if (r["group"], r["character"]) not in seen]
usable = [r for r in new if one(r)[2] in tens and one(r)[3] in units]
good = [r for r in usable if best(tens[one(r)[2]]) + best(units[one(r)[3]]) == r["group"][2:]]
check("held-out half: places without a pair already seen", total(new), 20)
check("held-out half, last two digits", (total(good), total(usable)), (9, 12))

# Exploratory, after the measures.
check("the rule gives distinct groups", len({rule(n) for n in range(1, 8901)}), 8900)
check("completed rule, whole groups, body", (total(filter(fits, body)), total(body)), (35, 42))
check("completed rule, distinct pairs", (len({(r["group"], r["character"]) for r in body if fits(r)}), len({(r["group"], r["character"]) for r in body})), (31, 38))
rnd, numbers, top = random.Random(20020), [r["numbers"] for r in body], 0
for _ in range(200):
    q = numbers[:]
    rnd.shuffle(q)
    top = max(top, sum(r["places"] for r, n in zip(body, q) if any(rule(x) == r["group"] for x in n)))
print("    completed rule, best of 200 shuffles of the characters:", top)
sys.exit(bool(failed))
