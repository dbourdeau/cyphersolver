"""Check the nearest reviewed sign independently on each surface."""
import argparse
import csv
from collections import Counter
from pathlib import Path

import numpy as np

from crossing_controls import compare, registered
from last_line import transcription


def nearest(labels, faces, matrix):
    # columns give the best recto and verso neighbours respectively.
    np.fill_diagonal(matrix, -np.inf)
    result = []
    for face in ("r", "v"):
        subset = np.flatnonzero((faces == face) & (labels != "?"))
        result.append(subset[matrix[:, subset].argmax(axis=1)])
    return np.stack(result, axis=1)


def report(rows, labels, choices, title):
    predictions = labels[np.concatenate(choices, axis=1)]
    accept = np.all(predictions == predictions[:, :1], axis=1)
    known = labels != "?"
    same = labels == predictions[:, 0]
    print(title, "agree, disagree, open", (accept & known & same).sum(),
          (accept & known & ~same).sum(), (accept & ~known).sum())
    if title == "combined":
        for i in np.flatnonzero(accept & ~same):
            print(rows[i][2], labels[i], "->", predictions[i, 0])
    return {rows[i][2]: str(predictions[i, 0]) for i in np.flatnonzero(accept & ~known)}


def main(args):
    rows = list(transcription())
    pages = dict(registered(args.scans))
    labels = np.array([r[5] for r in rows])
    faces = np.array([r[0] for r in rows])
    all_choices = []
    for height in (52, 64, 76):
        choices = []
        for weight in (0, .4, .62, .8):
            matrix = compare(rows, pages, weight, height)
            picks = nearest(labels, faces, matrix)
            choices.append(picks)
        all_choices.extend(choices)
        report(rows, labels, choices, height)
    agreed = report(rows, labels, all_choices, "combined")
    for i, row in enumerate(rows):
        if row[2] in ("r4.13", "r23.2", "r13.19"):
            for side in (0, 1):
                ids = [int(c[i, side]) for c in all_choices]
                print(row[2], side, Counter(rows[j][2] for j in ids), Counter(labels[ids].tolist()))


    if args.trial:
        assert agreed["r23.2"] == "r10.25"
        refs = {r[2]: r for r in rows}
        i = next(i for i, r in enumerate(rows) if r[2] == "r4.13")
        assert sum(np.count_nonzero(labels[c[i]] == "r10.19") for c in all_choices) == 23
        with args.trial.open("x", encoding="utf8", newline="") as out:
            writer = csv.writer(out, delimiter="\t", lineterminator="\n")
            for row in rows:
                exemplar = {"r23.2": "r10.25", "r4.13": "r10.19"}.get(row[2])
                if exemplar:
                    assert row[5] == "?" and refs[exemplar][5] == exemplar
                    row = (*row[:5], *refs[exemplar][5:8], *row[8:10],
                           "Trial only, see family_controls.py")
                writer.writerow(row)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scans", type=Path)
    parser.add_argument("--trial", type=Path, help="new TSV for just the two bar proposals")
    main(parser.parse_args())
