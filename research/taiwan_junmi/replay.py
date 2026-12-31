"""Recounts the figures of README.md from pairs.tsv and key.tsv. Exit code 1 if one differs.

    python replay.py

A case is one character, at its first place in the body with three digits or more settled. It agrees when every settled
digit is the one the rule gives for a public number of that character. The shuffles use their own seed: the best one can
differ a little from the figure of the measure. The agreement between copyists is not recounted.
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


def rule(n):
    """n - 1 is split into page (hundreds), tens and units; each part is renumbered."""
    p, t, u = (n - 1) // 100, (n - 1) // 10 % 10, (n - 1) % 10
    return f"{p + 51 if p < 49 else p - 48:02d}{'0864297531'[t]}{'2418639570'[u]}" if 1 <= n <= 9899 else None


K = {(r["part"], int(r["public"])): r["written"] for r in rows(HERE / "key.tsv")}
check("key.tsv is the rule, 1 to 9899", all(K["page", (n - 1) // 100] + K["tens", (n - 1) // 10 % 10] + K["units", (n - 1) % 10] == rule(n) for n in range(1, 9900)), True)

P = rows(HERE / "pairs.tsv")
public = {}
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public.setdefault(r["character"], set()).update(int(x) for x in r["code"].split())
for r in P:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
check("public numbers agree with the public tables", all(public.get(r["character"], set()) <= set(r["n"]) for r in P), True)


def fits(r, numbers=None, f=rule):
    return any(g and all(a in ("?", b) for a, b in zip(r["group"], g)) for g in map(f, numbers or r["n"]))


def test(what, X, want):
    hits, numbers, rnd, best, n = sum(fits(r) for r in X), [r["n"] for r in X], random.Random(1), 0, len(X)
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(fits(r, q) for r, q in zip(X, numbers)))
    verdict = "none" if n < 12 else "pass" if hits / n >= 0.85 and hits / n >= best / n + 0.30 else "fail"
    check(f"{what} (best shuffle {best / n:.3f})", (hits, n, verdict), want)


# item, copy: all characters; characters absent from the learning part of 00008-011, 00008-047, 00003-013; places
WANT = {
    ("00008-021", "1"): ((74, 83, "pass"), (55, 61, "pass"), (58, 65, "pass"), (61, 69, "pass"), (121, 131)),
    ("00008-022", "1"): ((79, 89, "pass"), (60, 68, "pass"), (59, 67, "pass"), (66, 75, "pass"), (99, 111)),
    ("00008-027", "1"): ((128, 176, "fail"), (109, 150, "fail"), (107, 142, "fail"), (119, 161, "fail"), (172, 242)),
    ("00008-030", "1"): ((83, 103, "fail"), (66, 83, "fail"), (72, 86, "fail"), (72, 90, "fail"), (131, 159)),
    ("00008-032", "1"): ((123, 130, "pass"), (98, 105, "pass"), (96, 103, "pass"), (111, 118, "pass"), (188, 198)),
    ("00002-011", "3"): ((23, 27, "pass"), (18, 19, "pass"), (17, 21, "fail"), (22, 25, "pass"), (27, 31)),
    ("00008-047", "1"): ((83, 109, "fail"), (70, 88, "fail"), None, (74, 96, "fail"), (113, 149)),
    ("00008-017", "1"): ((72, 83, "pass"), (58, 65, "pass"), (59, 69, "pass"), (61, 69, "pass"), (93, 107)),
    ("00008-017", "2"): ((75, 86, "pass"), (57, 66, "pass"), (60, 71, "fail"), (61, 70, "pass"), (101, 114)),
    ("00008-014", "1"): ((28, 35, "fail"), (16, 22, "fail"), (20, 25, "fail"), (24, 31, "fail"), (32, 39)),
    ("00008-011", "1"): ((89, 104, "pass"), (32, 36, "pass"), (67, 77, "pass"), (76, 87, "pass"), (136, 153)),
    ("00008-011", "2"): ((87, 105, "fail"), (30, 37, "fail"), (65, 77, "fail"), (73, 88, "fail"), (142, 163)),
    ("00003-013", "1"): ((67, 84, "fail"), (55, 69, "fail"), (51, 64, "fail"), (31, 39, "fail"), (98, 122)),
    ("00008-008", "1"): ((0, 170, "fail"), (0, 150, "fail"), (0, 136, "fail"), (0, 160, "fail"), (0, 264)),
}
total = [0, 0]
for (item, copy), want in WANT.items():
    X = [r for r in P if (r["item"], r["copy"]) == (item, copy)]
    C = [r for r in X if r["case"] == "1"]
    test(f"{item}, copy {copy}, all characters", C, want[0])
    for col, w in zip(("absent_from_011", "absent_from_047", "absent_from_013"), want[1:4]):
        if w:
            test(f"    {col}", [r for r in C if r[col] == "1"], w)
    B = [r for r in X if r["part"] == "body" and r["d"] >= 3]
    check("    places of the body", (sum(r["k"] for r in B if fits(r)), sum(r["k"] for r in B)), want[4])
    if item in ("00008-021", "00008-022", "00008-027", "00008-030", "00008-032"):
        total = [total[0] + sum(map(fits, C)), total[1] + len(C)]
check("five new sheets together, descriptive", tuple(total), (487, 581))
for item, want in (("00008-021", (17, 17)), ("00008-027", (18, 28)), ("00008-030", (3, 3)), ("00008-032", (3, 3)), ("00002-011", (10, 12))):
    A = [r for r in P if r["item"] == item and r["copy"] in ("1", "3") and r["part"] == "address" and r["d"] >= 3]
    check(f"{item}, address, public code", (sum(r["k"] for r in A if fits(r, None, "{:04d}".format)), sum(r["k"] for r in A)), want)
for item, want in (("00008-047", (12, 13)), ("00008-017", (6, 7))):
    A = [r for r in P if (r["item"], r["copy"]) == (item, "foot") and r["d"] >= 3]
    check(f"{item}, foot of the page, places", (sum(r["k"] for r in A if fits(r)), sum(r["k"] for r in A)), want)
sys.exit(bool(failed))
