"""Recounts the figures of README.md that do not need the places. Exit code 1 if one differs.

    python replay.py

The place of each pair on the form is not published, so the measure of the repeating key cannot be redone exactly.
Two looser counts replace it: a pair counts when ANY of the eleven key groups learned on 0048-015 and 0048-016 fits,
and the most frequent difference is given for each telegram.
"""
import csv, random, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = "0831 4276 4872 0080 0476 2439 2232 0276 0229 8269 0023".split()   # learned; it fails
UNITS = "0864213579"
failed = 0


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def gemi(n):
    """革密, as in targets/gemi1927/rule.py."""
    m = int(n) - 1
    p, t, u = m // 100, m // 10 % 10, m % 10
    if p > 80:
        return None
    head = "897654321"[p] + "0" if p < 9 else "?68471352"[p // 9] + str(p % 9 + 1)
    return head + UNITS[u] + UNITS[t]


def xingemi(n):
    """新革密, as frozen on 30 December 2026 from telegram 0049-007."""
    m = int(n) - 1
    return f"{90 - m // 100:02d}{UNITS[m % 10]}{'2609814735'[m // 10 % 10]}" if m < 9000 else None


def minus(a, b):
    """Digit by digit, without borrow."""
    return "".join(str((int(x) - int(y)) % 10) for x, y in zip(a, b))


def fits(rs, rule):
    return sum(any(rule(n) == r["group"] for n in r["numbers"]) for r in rs)


def places(rs, rule):
    return sum(int(r["places"]) for r in rs if any(rule(n) == r["group"] for n in r["numbers"]))


NUM = {}
for name in ("cn.csv", "tw.csv"):
    with open(HERE.parents[1] / "targets" / "sunyatsen" / name, encoding="utf-8") as h:
        for r in csv.DictReader(h):
            NUM.setdefault(r["character"], set()).update(r["code"].split())
with open(HERE / "pairs.tsv", encoding="utf-8") as h:
    pairs = list(csv.DictReader(h, delimiter="\t"))
for r in pairs:
    r["numbers"] = r["public_numbers"].split()
    if not NUM.get(r["character"], set()) <= set(r["numbers"]):
        check("public numbers of " + r["character"], r["public_numbers"], sorted(NUM[r["character"]]))
T = {t: [r for r in pairs if r["telegram"] == t] for t in sorted({r["telegram"] for r in pairs})}

WANT = {"0048-015": (60, 0, 58), "0048-016": (92, 0, 87), "0048-017": (37, 0, 31), "0048-030": (88, 71, 0),
        "0048-040": (265, 257, 0)}
for t, rs in T.items():
    check(f"{t}: places, 革密, 新革密", (sum(int(r["places"]) for r in rs), places(rs, gemi), places(rs, xingemi)), WANT[t])

for t, rs in T.items():
    c = Counter()
    for r in rs:
        for d in {minus(r["group"], n) for n in r["numbers"]}:
            c[d] += int(r["places"])
    check(f"{t}: places sharing the most frequent difference", max(c.values()),
          {"0048-015": 3, "0048-016": 3, "0048-017": 4, "0048-030": 4, "0048-040": 7}[t])
held = T["0048-017"] + T["0048-030"]
loose = lambda rs: sum(int(r["places"]) for r in rs if {minus(r["group"], n) for n in r["numbers"]} & set(KEY))
check("held out 017 + 030, any of the eleven key groups", (loose(held), sum(int(r["places"]) for r in held)), (2, 125))
check("0048-040, any of the eleven key groups", (loose(T["0048-040"]), 265), (0, 265))

rs = T["0048-030"]
check("0048-030: different pairs, 革密", (fits(rs, gemi), len(rs)), (48, 65))
rnd, numbers, best = random.Random(480112), [r["numbers"] for r in rs], 0
for _ in range(200):
    q = numbers[:]
    rnd.shuffle(q)
    best = max(best, sum(any(gemi(n) == r["group"] for n in ns) for r, ns in zip(rs, q)))
check("0048-030: best of 200 shuffles", best, 4)
near = sum(1 for r in rs if fits([r], gemi) == 0 and any(sum(a != b for a, b in zip(gemi(n) or "????", r["group"])) == 1 for n in r["numbers"]))
check("0048-030: misses one digit away", near, 9)
sys.exit(bool(failed))
