"""Check the faint rightward arm at r18.30 against both faces of MAP 137, 741."""
import argparse
import csv
from collections import Counter
from itertools import product
from pathlib import Path

import numpy as np

from combined_trial import repeats
from crossing_controls import registered
from last_line import transcription
from upper_dots import contrast_test, dots


def measure(images, row, margin=5, dx=0, dy=0):
    x, y = map(int, row[3:5])
    front, back = images
    face = front[y-14:y+15, x-34:x+35]
    reverse = back[y-14+dy:y+15+dy, x-34+dx:x+35+dx]
    assert face.shape == reverse.shape == (29, 69)
    ink = (face < 125) & (face + margin < reverse)
    # Choose the tallest three-column strip. Break ties towards the ledger centre.
    height, _, stem = max(
        (int(ink[3:-3, i-1:i+2].any(axis=1).sum()), -abs(i-34), i)
        for i in range(20, 49)
    )

    def reach(direction):
        # A blank column stops a run. Do not change bands within the run.
        columns = stem + direction * np.arange(1, 21)
        return max(
            int(np.logical_and.accumulate(ink[j-1:j+2, columns].any(axis=0)).sum())
            for j in range(7, 22)
        )

    return x + stem - 34, height, reach(-1), reach(1)


def fits(result):
    _, height, left, right = result
    return height >= 16 and right >= 18 and left <= 6


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scans", type=Path)
    parser.add_argument("--trial", type=Path)
    args = parser.parse_args()
    pages = dict(registered(args.scans))
    compare = contrast_test({side: pair[0] for side, pair in pages.items()})
    rows = list(transcription())
    by_id = {r[2]: r for r in rows}
    for cutoff in (96, 106, 116):
        counts = Counter()
        for row in rows:
            side, ref, family = row[0], row[2], row[5]
            front = pages[side][0]
            pairs = [
                pair for pair in dots(front, row, cutoff)
                if all(compare(side, *point)[1] > 0 for point in pair)
            ]
            if not pairs:
                continue
            category = "arm" if family == "r10.17" else "open" if family == "?" else "other"
            result = measure(pages[side], row)
            counts[category, fits(result)] += 1
            if fits(result) or cutoff == 106:
                print(cutoff, ref, family, pairs, result)
        print(cutoff, counts)
    for row in rows:
        if row[5] == "r10.17" or row[2] in {"r18.30", "v4.14"}:
            print(row[2], [
                sum(fits(measure(pages[row[0]], row, m, i, j))
                    for i, j in product(range(-2, 3), repeat=2))
                for m in (0, 5, 10, 15)
            ])

    assert by_id["r18.30"][5] == "?"
    trial = [
        (*r[:5], *by_id["r10.17"][5:8], *r[8:10], "Trial only, see right_arm.py")
        if r[2] == "r18.30" else r for r in rows
    ]
    for col in (5, 6):
        print("extra pairs", col, sorted(repeats(trial, col) - repeats(rows, col)))
    if args.trial:
        with args.trial.open("x", encoding="utf8", newline="") as out:
            csv.writer(out, delimiter="\t", lineterminator="\n").writerows(trial)


if __name__ == "__main__":
    main()
