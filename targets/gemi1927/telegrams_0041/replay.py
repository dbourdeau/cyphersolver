"""Recounts the figures of README.md from the two pair files. Exit code 1 if one differs.

    python replay.py
"""
import csv, importlib.util, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("gemi", HERE.parent / "rule.py")
gemi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gemi)


def xingemi(n):
    """The 新革密 formula of 30 December 2026: digits 1-2 are 90 - p, digit 3 from the units, digit 4 from the tens."""
    m = int(n) - 1
    p = m // 100
    return None if p > 90 else f"{90 - p:02d}" + "0864213579"[m % 10] + "2609814735"[m // 10 % 10]


def swapped(n):
    g = xingemi(n)
    return g and g[:2] + g[3] + g[2]


def rows(name, column):
    with open(HERE / name, encoding="utf-8") as h:
        return [(r["group"], r["public_number"]) for r in csv.DictReader(h, delimiter="\t")
                if int(r[column]) and r["public_number"] != "-"]


def measure(rule, pairs):
    good = lambda ns: sum(rule(n) == g for (g, _), n in zip(pairs, ns))
    numbers = [n for _, n in pairs]
    rng, best = random.Random(3112), 0
    for _ in range(200):
        ns = numbers[:]
        rng.shuffle(ns)
        best = max(best, good(ns))
    return good(numbers), len(pairs), best


failed = 0
a, b = rows("pairs_031.tsv", "places_in_body"), rows("pairs_022.tsv", "places_in_body")
half = rows("pairs_022.tsv", "places_in_second_half")
for what, rule, pairs, want in (
        ("0041-031, 革密 rule (measured once)", gemi.encode, a, (46, 53, 4)),
        ("0041-022, second half, public code (measured once)", lambda n: n, half, (5, 52, 1)),
        ("0041-022, body, 新革密 formula", xingemi, b, (11, 84, 1)),
        ("0041-022, body, 新革密 with digits 3 and 4 exchanged (seen afterwards)", swapped, b, (73, 84, None))):
    got = measure(rule, pairs)
    ok = got[:2] == want[:2] and want[2] in (None, got[2])
    failed += not ok
    print("ok  " if ok else "DIFF", what, f"{got[0]} of {got[1]}, best of 200 shuffles {got[2]}", "" if ok else f"expected {want}")
sys.exit(failed > 0)
