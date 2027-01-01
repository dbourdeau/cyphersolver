"""Recounts the figures of README.md. Exit code 1 if one differs.

    python replay.py

'?' is a digit hidden by the brush. Only visible digits are counted. The places on the forms are not published, so the
repeating keys of period 2 to 12 cannot be recounted here.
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


def visible(g):
    return [(j, z) for j, z in enumerate(g) if z != "?"]


PUB = {}
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        PUB.setdefault(r["character"], set()).add(r["code"])
cells = [r for r in rows(HERE / "pairs.tsv") for _ in range(int(r["places"]))]
for r in cells:
    # the characters are given in one normalised form, so a listed number may come from a variant form
    if not PUB.get(r["character"], set()) <= set(r["public_numbers"].split()):
        check("public numbers of " + r["character"], r["public_numbers"], sorted(PUB[r["character"]]))


def part(item, *names):
    """Cells that enter the measures: at least one visible digit and a settled character."""
    return [(r["group"], r["character"], r["public_numbers"].split()) for r in cells
            if r["item"] == item and r["part"] in names and r["group"] != "????" and r["character"] != "?"]


def public(cs):
    q = [x for x in cs if x[2] != ["-"]]
    return sum(max(sum(z == n[j] for j, z in visible(g)) for n in ns) for g, c, ns in q), sum(len(visible(g)) for g, c, ns in q), len(q)


BODY = {i: part(i, "body", "body_title") for i in ("-014", "-015", "-016")}
check("-014 body in the public code (digits, visible, places)", public(BODY["-014"]), (151, 156, 69))
check("-016 body in the public code", public(BODY["-016"]), (138, 140, 49))
check("-015 body in the public code", public(BODY["-015"]), (31, 219, 89))
check("-015 body without the signer's title", public(part("-015", "body")), (17, 202, 83))
for i, a, s in (("-014", (24, 24, 8), (14, 14, 5)), ("-015", (28, 32, 11), (12, 12, 5)), ("-016", (18, 19, 7), (24, 24, 10))):
    check(i + " address in the public code", public(part(i, "address")), a)
    check(i + " signature in the public code", public(part(i, "signature")), s)

full = {i: {g for g, c, n in BODY[i] if "?" not in g} for i in BODY}
check("complete body groups -014, -015, -016", tuple(sum("?" not in g for g, c, n in BODY[i]) for i in BODY), (0, 11, 9))
check("complete groups shared by -015 and -014", len(full["-015"] & full["-014"]), 0)
check("complete groups shared by -016 and the two others", len(full["-016"] & (full["-015"] | full["-014"])), 0)


def carried(source, target):
    """Same character, same digits: majority digit of the source at each of the four positions."""
    v = defaultdict(Counter)
    for g, c, n in source:
        for j, z in visible(g):
            v[c, j][z] += 1
    m = {k: min(x, key=lambda z: (-x[z], z)) for k, x in v.items()}
    q = [[m[c, j] == z for j, z in visible(g) if (c, j) in m] for g, c, n in target]
    return sum(map(sum, q)), sum(map(len, q)), sum(map(bool, q))


check("same character, same digits, -015 to -014", carried(BODY["-015"], BODY["-014"]), (11, 39, 19))
check("same character, same digits, -015 and -014 to -016", carried(BODY["-015"] + BODY["-014"], BODY["-016"]), (16, 27, 10))

key = rows(HERE / "key_hemi_partial.tsv")
S = "".join(r["digit"] for r in key if r["table"] == "digit_3_and_4")
STEPS = [(int(r["index"]), int(r["digit"])) for r in key if r["table"] == "shift_from_public_number"]


def main_number(ns):
    """One number per character: the one the exploratory count used."""
    return int(ns[0])


def private(cs, steps):
    k = 0
    for g, n in cs:
        m = n - 1 + max((s for s in steps if s[0] <= n), key=lambda s: s[0])[1]
        k += (g[2] == S[m % 10]) + (g[3] == S[m // 10 % 10])
    return k


cs = [(g, 8982 if c == "線" else main_number(ns)) for g, c, ns in part("-015", "body")]
check("-015, visible digits 3 and 4", sum(z != "?" for g, n in cs for z in g[2:]), 110)
check("-015, table of ten digits, no shift", private(cs, [(0, 0)]), 74)
check("-015, table of ten digits, with the shift", private(cs, STEPS), 96)
rnd, best, numbers = random.Random(70015), 0, [n for g, n in cs]
for _ in range(200):
    rnd.shuffle(numbers)
    best = max(best, private([(g, n) for (g, _n), n in zip(cs, numbers)], STEPS))
print("     best of 200 shuffles with this table and shift fixed:", best)
sys.exit(bool(failed))
