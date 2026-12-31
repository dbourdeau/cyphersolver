"""Recounts the figures of README.md. Exit code 1 if one differs.

    python replay.py

The place of each pair on the form is not published, so a pair of the body counts here when its group is a public
number of the character plus ANY of the five key groups. This is looser than the measure of the README, which asked
for the key group of that place.
"""
import csv, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUN = HERE.parents[1] / "targets" / "sunyatsen"
KEY = {"花": "5363", "落": "5507", "知": "4249", "多": "1122", "少": "1421"}
failed = 0


def rows(path, sep="\t"):
    with open(path, encoding="utf-8") as h:
        return list(csv.DictReader(h, delimiter=sep))


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def add(a, b):
    """Digit by digit, without carry."""
    return "".join(str((int(x) + int(y)) % 10) for x, y in zip(a, b))


def body_fits(group, numbers):
    return any(add(n, k) == group for n in numbers for k in KEY.values())


def places(rs, test):
    return sum(int(r["places"]) for r in rs if test(r["group"], r["public_numbers"].split())), sum(int(r["places"]) for r in rs)


NUM = {}
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        NUM.setdefault(r["character"], set()).update(r["code"].split())
pairs = rows(HERE / "pairs.tsv")
read = [r for r in pairs if r["character"] != "?"]
part = lambda p: [r for r in read if r["part"] == p]
public = lambda g, ns: g in ns

for r in read:
    if not NUM.get(r["character"], set()) <= set(r["public_numbers"].split()):
        check("public numbers of " + r["character"], r["public_numbers"], sorted(NUM[r["character"]]))
for c, k in KEY.items():
    check("public number of the key character " + c, k in NUM[c], True)
check("four-digit groups", sum(int(r["places"]) for r in pairs), 55)
check("body groups without a settled character", len(pairs) - len(read), 2)
check("address, public code", places(part("address"), public), (10, 10))
check("signature, public code", places(part("signature"), public), (8, 9))
body = part("body_choice") + part("body_held_out")
check("body, public code", places(body, public), (0, 34))
check("body used to choose, key", places(part("body_choice"), body_fits), (12, 13))
check("body held out, key", places(part("body_held_out"), body_fits), (20, 21))

rnd, numbers, best = random.Random(460090), [r["public_numbers"].split() for r in part("body_held_out")], 0
for _ in range(200):
    q = numbers[:]
    rnd.shuffle(q)
    best = max(best, sum(body_fits(r["group"], n) for r, n in zip(part("body_held_out"), q)))
# A shuffle can leave a character with its own number, which then counts as a fit: hence 5 and not 0 or 1.
check("body held out, any of the five key groups, best of 200 shuffles", best, 5)
sys.exit(bool(failed))
