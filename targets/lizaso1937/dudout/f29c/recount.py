#!/usr/bin/env python3
"""Recount the f. 29 / f. 28 comparison from pairs.tsv (places only, no text).

python3 recount.py             the hashed measure
python3 recount.py --exploratory   also without the three letter indicators (chosen after the result; counts for nothing)
"""
import csv
import random
import sys
from pathlib import Path

F28_WORDS = 16


def pairing(sets, order):
    """Length of the longest one-to-one pairing that keeps the order of both texts."""
    row = [0] * (F28_WORDS + 1)
    for i in order:
        new = [0] * (F28_WORDS + 1)
        for j in range(1, F28_WORDS + 1):
            new[j] = max(row[j], new[j - 1], row[j - 1] + 1 if j in sets[i] else 0)
        row = new
    return row[-1]


def main():
    path = Path(__file__).with_name("pairs.tsv")
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    runs = [("hashed measure", rows)]
    if "--exploratory" in sys.argv[1:]:
        runs.append(("exploratory, indicators left out", [r for r in rows if r["kind"] != "indicator"]))
    for title, use in runs:
        n = len(use)
        print(f"{title}: {n} places")
        for k in ("1", "2"):
            cells = [r[f"judge{k}_places_f28"] for r in use]
            sets = [set() if c == "-" else {int(x) for x in c.split(",")} for c in cells]
            score = pairing(sets, range(n)) / n
            rng = random.Random(20261231)
            controls = []
            for _ in range(200):
                order = list(range(n))
                rng.shuffle(order)
                controls.append(pairing(sets, order) / n)
            ok = score >= 0.85 and score >= max(controls) + 0.30
            print(f"  judge {k}: {score:.3f}, best control {max(controls):.3f}: {'met' if ok else 'not met'}")
        strict = [r for r in use if r["strict"] == "yes"]
        print(f"  strict (key alone): {len(strict)} of {n} words, "
              f"{sum(int(r['code_groups']) for r in strict)} of {sum(int(r['code_groups']) for r in use)} groups")


if __name__ == "__main__":
    main()
