"""Recounts the figures of NOTES.md from key.tsv and rule.py. Exit code 1 if one differs.

    python replay.py
"""
import csv, importlib.util, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("rule", HERE / "rule.py")
rule = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rule)
with open(HERE / "key.tsv", encoding="utf-8") as h:
    rows = list(csv.DictReader(h, delimiter="\t"))
failed = 0


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


check("one to one from 1 to 9000", sum(rule.decode(rule.encode(n)) == f"{n:04d}" for n in range(1, 9001)), 9000)
one = {r["group"]: r["character"] for r in rows if r["seen_pages_1_2"] != "0"}
two = [(r["group"], r["character"], int(r["seen_pages_3_4"]), r["public_number"]) for r in rows if r["seen_pages_3_4"] != "0"]
check("different groups", len({r["group"] for r in rows}), 208)
check("places", sum(int(r["seen_pages_1_2"]) + int(r["seen_pages_3_4"]) for r in rows), 331)
check("groups learned on pages 1-2", len(one), 120)
cover = [(g, c, k) for g, c, k, _ in two if g in one]
check("measure 1, places of pages 3-4 covered", sum(k for *_, k in cover), 62)
check("measure 1, same character", sum(k for g, c, k in cover if one[g] == c), 62)
seen = set(one.values())
new = [(g, n) for g, c, _, n in two if c not in seen and n != "-"]
check("measure 3, pairs with a new character", len(new), 78)
check("measure 3, whole groups given by the rule", sum(rule.encode(n) == g for g, n in new), 76)
rng, best = random.Random(3112), 0
for _ in range(200):
    ns = [n for _, n in new]
    rng.shuffle(ns)
    best = max(best, sum(rule.encode(n) == g for (g, _), n in zip(new, ns)))
check("measure 3, best of 200 shuffles below 10 pairs", best < 10, True)
num = [r for r in rows if r["public_number"] != "-"]
check("pairs with a public number", len(num), 207)
check("pairs that follow the rule", sum(rule.encode(r["public_number"]) == r["group"] for r in num), 186)
sys.exit(bool(failed))
