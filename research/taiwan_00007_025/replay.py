"""Recounts the figures of README.md from pairs.tsv and table.tsv. Exit code 1 if one differs.

    python replay.py

The place of each pair on the forms is not published. The additive-key measure needs the places and is not replayed.
"""
import csv, random, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUN = HERE.parents[1] / "targets" / "sunyatsen"
P1, P3, P4 = "23987654", "1067892354", "4532987601"
failed = 0


def rows(path, sep="\t"):
    with open(path, encoding="utf-8") as h:
        return list(csv.DictReader(h, delimiter=sep))


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def rule(number, p1=P1, p3=P3, p4=P4):
    """The 帷密 rule, as frozen on 30 December 2026 from another telegram."""
    n = number - 1
    page = n // 100
    q = page + 1 if page <= 28 else page + 2
    return None if q > 79 else p1[q // 10] + str(q % 10) + p3[n // 10 % 10] + p4[n % 10]


public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
public["為"] |= public["爲"] | public["为"]  # the tables list this character under other forms
table, pairs = rows(HERE / "table.tsv"), rows(HERE / "pairs.tsv")
number = {}
for r in table:
    if r["public_number"] == "-":
        continue
    number[r["character"]] = int(r["public_number"])
    if int(r["public_number"]) not in public[r["character"]]:
        check("public number of " + r["character"], r["public_number"], sorted(public[r["character"]]))
    if (rule(int(r["public_number"])) == r["group"]) != (r["fits"] == "yes"):
        check("column fits of " + r["group"], r["fits"], "the other value")


def places(test):
    return [(r["group"], r["character"]) for r in pairs if test(r) for _ in range(int(r["places"]))]


body = lambda r: r["part"].startswith("body")
b25, b26 = places(lambda r: body(r) and r["item"] == "025"), places(lambda r: body(r) and r["item"] == "026")
early, late = places(lambda r: r["part"] == "body_p2-4"), places(lambda r: r["part"] == "body_p5-6")
check("body places settled, -025 and -026", (len(b25), len(b26)), (396, 113))
check("body in public code", sum(int(g) in public[c] for g, c in b25 + b26), 0)


def same(learn, test):
    seen = defaultdict(Counter)
    for g, c in learn:
        seen[g][c] += 1
    told = [(g, c) for g, c in test if g in seen]
    return sum(min(seen[g], key=lambda z: (-seen[g][z], z)) == c for g, c in told), len(told)


check("same number, same character: pages 2-4 of -025, then 5-6", same(early, late), (47, 51))
check("same number, same character: -025, then -026", same(b25, b26), (53, 54))


def frozen(pairs_, seed=19271230):
    groups = defaultdict(set)
    for g, c in pairs_:
        groups[c].add(g)
    q = [(number[c], next(iter(groups[c]))) for c in sorted(groups) if len(groups[c]) == 1 and c in number]
    rnd, best = random.Random(seed), 0
    for _ in range(200):
        t = ["".join(rnd.sample("0123456789", k)) for k in (8, 10, 10)]
        best = max(best, sum(rule(n, *t) == g for n, g in q))
    return sum(rule(n) == g for n, g in q), len(q), best


check("frozen rule on -025: fits, distinct pairs, best of 200", frozen(b25), (207, 234, 5))
check("frozen rule on -026: fits, distinct pairs, best of 200", frozen(b26), (73, 83, 1))
check("frozen rule by place, -025 and -026",
      tuple(sum(c in number and rule(number[c]) == g for g, c in b) for b in (b25, b26)), (355, 96))
by_group = defaultdict(list)
for g, c in b25 + b26:
    by_group[g].append(c)
again = [v for v in by_group.values() if len(v) > 1]
check("both items: distinct groups, repeated, always one character",
      (len(by_group), len(again), sum(len(set(v)) == 1 for v in again)), (304, 92, 88))
check("table rows, rows that fit", (len(table), sum(r["fits"] == "yes" for r in table)), (309, 256))
sys.exit(bool(failed))
