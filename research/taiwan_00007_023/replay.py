"""Recounts the figures of README.md. Exit code 1 if one differs.

    python replay.py

A question mark in a group is a digit hidden by the ink. A pair agrees when every digit that was read is the one expected.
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


def fits(group, number):
    return number is not None and all(a in ("?", b) for a, b in zip(group, number))


def private(n):
    """Public number to private group: the page changes, the last two digits stay."""
    p = int(n[:2])
    q = p + 70 if p < 30 else 69 - p if p < 70 else 113 - p if p < 74 else None
    return None if q is None else f"{q:02d}{n[2:]}"


public = lambda n: n
plus7 = lambda n: str((int(n[0]) + 7) % 10) + n[1:]
pairs = [dict(r, numbers=[] if r["public_numbers"] == "-" else r["public_numbers"].split()) for r in rows(HERE / "pairs.tsv")]


def count(rs, rule):
    return sum(int(r["places"]) for r in rs if any(fits(r["group"], rule(n)) for n in r["numbers"])), sum(int(r["places"]) for r in rs)


NUM = {}
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        NUM.setdefault(r["character"], set()).update(r["code"].split())
for r in pairs:
    if not NUM.get(r["character"], set()) <= set(r["numbers"]):
        check("public numbers of " + r["character"], r["numbers"], sorted(NUM[r["character"]]))
for r in rows(HERE / "page_table.tsv"):
    if private(r["public_page"] + "00")[:2] != r["private_page"]:
        check("page " + r["public_page"], r["private_page"], private(r["public_page"] + "00")[:2])

part = lambda *p: [r for r in pairs if r["part"] in p]
learn, held = part("body_learning"), part("body_held_out")
check("public code without key, learning half", count(learn, public), (1, 41))
check("public code without key, held-out half", count(held, public), (2, 41))
check("one additive key 7000, held-out half", count(held, plus7), (26, 41))
check("page rule, learning half", count(learn, private), (35, 41))
check("page rule, held-out half", count(held, private), (34, 41))
full = [r for r in held if "?" not in r["group"]]
check("page rule, held-out half, four digits read", count(full, private), (10, 11))
no_sig = lambda rs: [r for r in rs if r["signature"] == "no"]
check("afterwards: page rule, held-out half without the signature", count(no_sig(held), private), (34, 38))
check("afterwards: public code, signature, held-out half", count([r for r in held if r["signature"] == "yes"], public), (2, 3))

rnd, best = random.Random(717018), 0
numbers = [r["numbers"] for r in held for _ in range(int(r["places"]))]
groups = [r["group"] for r in held for _ in range(int(r["places"]))]
for _ in range(200):
    rnd.shuffle(numbers)
    best = max(best, sum(any(fits(g, private(n)) for n in ns) for g, ns in zip(groups, numbers)))
print("     best of 200 shuffles here:", best, "of 41 (4 of 41 in the measure itself, other order of the pairs)")
check("best shuffle below 0.20", best < 0.20 * 41, True)
sys.exit(bool(failed))
