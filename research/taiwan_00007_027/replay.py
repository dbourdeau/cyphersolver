"""Recounts the figures of README.md from pairs.tsv and rule.py. Exit code 1 if one differs.

    python replay.py
"""
import csv, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
from rule import INVERSE, encode

LEFT_OUT = set("慶貞率")     # named to the writer before the protocol
failed = 0


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


with open(HERE / "pairs.tsv", encoding="utf-8") as h:
    rows = list(csv.DictReader(h, delimiter="\t"))
for r in rows:
    r["n"], r["places"] = r["public_numbers"].split(), int(r["places"])
part = lambda item, name: [r for r in rows if r["item"] == item and r["part"] == name]
places = lambda rs, test=lambda r: True: sum(r["places"] for r in rs if test(r))
rule = lambda r, ns=None: any(encode(n) == r["group"] for n in (ns or r["n"]))
public = lambda r: r["group"] in r["n"]
a, b = part("027", "body"), part("028", "body")
b_test = [r for r in b if r["character"] not in LEFT_OUT]

check("the rule gives 9000 different groups", len(INVERSE), 9000)
check("027 body: places, public code, rule", (places(a), places(a, public), places(a, rule)), (77, 0, 72))
check("028 body: places, public code, rule", (places(b), places(b, public), places(b, rule)), (75, 0, 69))
for item, want in (("027", (14, 14)), ("028", (9, 9))):
    ends = part(item, "address") + part(item, "signature")
    check(item + " address and signature, public code", (places(ends, public), places(ends)), want)
for item, rs in (("027", a), ("028", b), ("both", a + b)):
    seen = {}
    for r in rs:
        seen.setdefault(r["group"], set()).add(r["character"])
    check(item + ": groups with two characters", sum(len(v) > 1 for v in seen.values()), 0)

table = {r["group"]: r["character"] for r in a}
known = [r for r in b_test if r["group"] in table]
check("measure 1: same number, same character", (places(known, lambda r: table[r["group"]] == r["character"]), places(known)), (21, 21))

learned = {r["character"] for r in a}
new = [r for r in b_test if r["character"] not in learned]
check("028: distinct pairs with a new character, rule", (sum(map(rule, new)), len(new)), (40, 46))
# 團 was copied as 1044 and, further on, as 1046. The measure counted each character once, where it is first met.
new = [r for r in new if (r["group"], r["character"]) != ("1046", "團")]
check("028 new characters: one group each", len(new), len({r["character"] for r in new}))
check("measure 3: rule on new characters", (sum(map(rule, new)), len(new)), (40, 45))
pages = {(int(n) - 1) // 100 for r in a for n in r["n"] if encode(n) == r["group"]}
fresh = [r for r in new if all((int(n) - 1) // 100 not in pages for n in r["n"])]
check("of these, on pages never met in 027", (sum(map(rule, fresh)), len(fresh)), (10, 10))
rnd, numbers, best = random.Random(700027), [r["n"] for r in new], 0
for _ in range(200):
    q = numbers[:]
    rnd.shuffle(q)
    best = max(best, sum(rule(r, n) for r, n in zip(new, q)))
# Not the shuffle of the measure (0.044), which drew on the characters of both sheets: here the 45 numbers are
# exchanged among themselves, so a character more often falls back on its own number.
check("best of 200 shuffles among the 45", best, 5)
sys.exit(bool(failed))
