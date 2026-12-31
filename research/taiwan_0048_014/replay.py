"""Recounts the figures of README.md. Exit code 1 if one differs.

    python replay.py
"""
import csv, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUN = HERE.parents[1] / "targets" / "sunyatsen"
VARIANTS = {"並": "竝并併", "暫": "蹔", "須": "湏"}  # written forms counted as one character


def rows(path, sep="\t"):
    with open(path, encoding="utf-8") as h:
        return list(csv.DictReader(h, delimiter=sep))


NUM = {}
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        NUM.setdefault(r["character"], set()).update(r["code"].split())
failed = 0


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def fits(group, numbers):
    return any(all(a in ("?", b) for a, b in zip(group, n)) for n in numbers)


def count(pairs):
    """(pairs that fit, pairs, best of 200 shuffles of the public numbers among the pairs)"""
    pairs = sorted((r["group"], r["character"], r["public_numbers"].split()) for r in pairs)
    rnd, numbers, best = random.Random(3112014), [p[2] for p in pairs], 0
    for _ in range(200):
        q = numbers[:]
        rnd.shuffle(q)
        best = max(best, sum(fits(p[0], n) for p, n in zip(pairs, q)))
    return sum(fits(p[0], p[2]) for p in pairs), len(pairs), best


S = "0864213579"


def rules(n):
    """The group each known rule gives for public number n (None: the rule says nothing)."""
    m = n - 1
    p, t, u = m // 100, m // 10 % 10, m % 10
    a, b = p // 2 // 9, p // 2 % 9
    q = p + 1 if p <= 28 else p + 2
    return {
        "革密": None if p > 80 else ("68471352"[p // 9 - 1] + str(p % 9 + 1) if p >= 9 else "897654321"[p] + "0") + S[u] + S[t],
        "新革密": None if p > 90 else "%02d" % (90 - p) + S[u] + "2609814735"[t],
        "戰密": None if p > 89 else (str(p // 9) + str(p % 9 + 1) if p >= 9 else "0" + str(9 - p)) + "0759368142"[t] + "0975324681"[u],
        "相密": None if a > 4 else ("79684"[a] + str(b + 1) if p % 2 == 0 else str(9 - b) + "0" if a == 0 else "5213"[a - 1] + str(9 - b)) + "0824359617"[u] + "3428071695"[t],
        "帷密": None if q > 79 else "23987654"[q // 10] + str(q % 10) + "1067892354"[t] + "4532987601"[u],
        "集密": "%d%d" % (9 - p // 10, (p + 1) % 10 if p < 10 else p % 10) + "1435870692"[t] + "2365870914"[u],
        "平密": None if p > 80 else str(p // 9 + 1) + str(p % 9 + 1) + "0864297531"[t] + "2468013579"[u],
        "參密": None if p > 79 else "97531864"[p // 10] + "1234567890"[p % 10] + "1357924680"[u] + "0864297531"[t],
    }


full, part = rows(HERE / "pairs.tsv"), rows(HERE / "pairs_three_digits.tsv")
for r in full + part:
    want = set().union(*(NUM.get(c, set()) for c in r["character"] + VARIANTS.get(r["character"], "")))
    if want != set(r["public_numbers"].split()) - {"-"}:
        check("public numbers of " + r["character"], r["public_numbers"], sorted(want))
known = [r for r in full if r["public_numbers"] != "-"]
on = lambda rs, *cols: [r for r in rs if any(int(r[c]) for c in cols)]
P1, AD, BO = "places_page_1", "places_page_2_address", "places_page_2_body"
check("page 1 (choice)", count(on(known, P1))[:2], (56, 62))
check("page 2 body (the measure)", count(on(known, BO)), (46, 57, 4))
check("page 2 address", count(on(known, AD))[:2], (8, 8))
check("page 2 whole", count(on(known, AD, BO)), (52, 63, 7))
check("three digits read, page 1", count(on(part, P1)), (33, 42, 3))
check("three digits read, page 2 body", count(on(part, BO)), (4, 5, 3))
hits = sum(g == r["group"] for r in known for n in r["public_numbers"].split() for g in rules(int(n)).values())
check("whole groups given by any of the eight rules", hits, 0)
sys.exit(bool(failed))
