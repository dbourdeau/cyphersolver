"""Find stable mutual neighbours across folio 741 without using family labels."""
import argparse
import csv
from itertools import product
from pathlib import Path

import numpy as np

from combined_trial import repeats
from crossing_controls import compare, registered
from last_line import transcription


def mutual(matrix, faces):
    matrix[faces[:, None] == faces] = -np.inf
    best = matrix.argmax(axis=1)
    margin = matrix[np.arange(len(best)), best] - np.partition(matrix, -2, axis=1)[:, -2]
    return {(i, j) for i, j in enumerate(best)
            if i < j and best[j] == i and min(margin[i], margin[j]) > 0}


def report(rows, pairs):
    known = [(i, j) for i, j in sorted(pairs) if "?" not in (rows[i][5], rows[j][5])]
    print("pairs, classified, same family, same base", len(pairs), len(known),
          *(sum(rows[i][col] == rows[j][col] for i, j in known) for col in (5, 6)))
    for i, j in sorted(pairs):
        if (i, j) not in known or rows[i][5] != rows[j][5]:
            print(rows[i][2], rows[i][5], rows[j][2], rows[j][5])


def strokes(front, back):
    for name, x, y, w, h, direction in (
        ("top", 361, 250, 15, 3, -1), ("bend", 362, 254, 3, 6, -1),
        ("arm", 372, 265, 8, 3, -1), ("foot", 354, 276, 22, 3, 1),
        ("upright", 368, 268, 2, 7, 1),
    ):
        a = front[y:y+h, x:x+w]
        votes = [int(np.count_nonzero((back[y+j:y+h+j, x+i:x+w+i] - a)*direction > 10))
                 for i, j in product(range(-2, 3), repeat=2)]
        print(name, "area, aligned, minimum, maximum", w*h, votes[12], min(votes), max(votes))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scans", type=Path)
    parser.add_argument("--trial", type=Path)
    args = parser.parse_args()
    pages = dict(registered(args.scans))
    rows = list(transcription())
    faces = np.array([r[0] for r in rows])
    all_heights = []
    for height in (52, 32, 40, 64, 76):
        runs = [mutual(compare(rows, pages, w, height), faces) for w in (.25, .5, .75)]
        shared = set.intersection(*runs)
        print("height", height)
        report(rows, shared)
        all_heights.append(shared)
        if height == 52:
            print("also require weights 0 and 1")
            report(rows, shared.intersection(*(mutual(compare(rows, pages, w, height), faces)
                                               for w in (0, 1))))
    print("all 15 intermediate settings")
    surviving = set.intersection(*all_heights)
    report(rows, surviving)
    strokes(*pages["r"])
    assert ("r2.6", "v5.18") in {(rows[i][2], rows[j][2]) for i, j in surviving}
    example = next(r for r in rows if r[2] == "v5.18")
    assert example[5:8] == ("r13.11", "triangle_on_baseline", "none")
    assert next(r for r in rows if r[2] == "r2.6")[5] == "?"
    trial = [(*r[:5], *example[5:8], *r[8:10], "Trial only, see mutual_shapes.py")
             if r[2] == "r2.6" else r for r in rows]
    for col in (5, 6):
        print("extra pairs", col, sorted(repeats(trial, col) - repeats(rows, col)))
    if args.trial:
        with args.trial.open("x", encoding="utf8", newline="") as out:
            csv.writer(out, delimiter="\t", lineterminator="\n").writerows(trial)


if __name__ == "__main__":
    main()
