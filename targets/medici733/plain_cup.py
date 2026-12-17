"""Compare the possible plain cup at r17.12 with the opposite face."""
import argparse
import csv
from collections import Counter
from pathlib import Path

import numpy as np

from combined_trial import repeats
from crossing_controls import compare, registered
from last_line import transcription


def controls(rows, scores):
    face = np.array([row[0] for row in rows])
    ids = [row[2] for row in rows]
    family = np.array([row[5] for row in rows])
    known = family != "?"
    target, witness = ids.index("r17.12"), ids.index("v9.3")
    order = np.argsort(-scores, axis=1)
    top = []
    for i, indexes in enumerate(order):
        pool = indexes[face[indexes] != face[i]]
        top.append(pool[0])
    print("all positions mutual", top[target] == witness and top[witness] == target)
    assert face[target] != face[witness]
    good = Counter()
    for i, indexes in enumerate(order):
        pool = indexes[(face[indexes] != face[i]) & known[indexes]]
        first, second = pool[:2]
        value = scores[i, first]
        lead = value - scores[i, second]
        if i == target:
            rank = 1 + int(np.flatnonzero(pool == witness)[0])
            print("target", ids[first], round(float(value), 4), round(float(lead), 4),
                  "v9.3 rank", rank)
        if not known[i]:
            continue
        mutual = top[i] == first and top[first] == i
        for name, ok in (("all", True), ("mutual", mutual),
                         ("mutual with lead", mutual and lead >= .09)):
            if ok:
                good[name, "total"] += 1
                good[name, "family"] += int(family[i] == family[first])
                good[name, "base"] += int(rows[i][6] == rows[first][6])
    for name in ("all", "mutual", "mutual with lead"):
        print(name, *(good[name, field] for field in ("total", "family", "base")))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scans", type=Path)
    parser.add_argument("--trial", type=Path)
    args = parser.parse_args()
    rows = list(transcription())
    subset = {"cross", "three", "crossed_three", "cup"}
    print(Counter(r[6:8] for r in rows if r[6] in subset))
    pages = dict(registered(args.scans))
    for height in (24, 40, 52):
        for weight in ((0, .25, .5, .75, 1) if height == 52 else (0, .5, 1)):
            print(height, weight)
            controls(rows, compare(rows, pages, weight, height))
    example = next(r for r in rows if r[2] == "v9.3")
    assert example[5:8] == ("r20.2", "cup", "none")
    assert next(r for r in rows if r[2] == "r17.12")[5] == "?"
    trial = [(*r[:5], *example[5:8], *r[8:10], "Trial only, see plain_cup.py")
             if r[2] == "r17.12" else r for r in rows]
    for col in (5, 6):
        print("extra pairs", col, sorted(repeats(trial, col) - repeats(rows, col)))
    if args.trial:
        with args.trial.open("x", encoding="utf8", newline="") as out:
            csv.writer(out, delimiter="\t", lineterminator="\n").writerows(trial)


if __name__ == "__main__":
    main()
