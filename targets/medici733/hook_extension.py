"""Check the proposed sixth sign at v8.18 without either recto passage as an exemplar."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path

import numpy as np

from combined_trial import repeats
from context_predictions import contexts_for, score
from crossing_controls import compare, registered
from last_line import transcription


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scans", type=Path)
    parser.add_argument("--trial", type=Path)
    args = parser.parse_args()
    rows = list(transcription())
    sections = defaultdict(list)
    for row in rows:
        sections[row[0], row[0] == "v" and int(row[1]) >= 12].append(row)
    print("five preceding signs", score(contexts_for(sections, 5, 5, 0), 5))
    labels = np.array([r[5] for r in rows])
    refs = np.array([r[2] for r in rows])
    target = list(refs).index("v8.18")
    family = "r15.22"
    assert labels[target] == "?"
    # Exclude the entire repeated neighbourhood on both recto lines.
    omit = [f"r9.{i}" for i in range(18, 34)] + [f"r19.{i}" for i in range(1, 18)]
    pool = np.flatnonzero((labels != "?") & ~np.isin(refs, omit))
    pages = dict(registered(args.scans))
    print("family", sum(labels == family), "other known", sum((labels != family) & (labels != "?")))
    for height in (40, 52, 64):
        for weight in (0, .25, .5, .75, 1):
            matrix = compare(rows, pages, weight, height)
            np.fill_diagonal(matrix, -np.inf)
            top = pool[np.argsort(-matrix[:, pool], axis=1)[:, :3]]
            hits = np.all(labels[top] == family, axis=1)
            print(height, weight, *refs[top[target]], "known", sum(hits & (labels == family)),
                  "other", *refs[hits & (labels != family) & (labels != "?")],
                  "open", *refs[hits & (labels == "?")], flush=True)

    example = rows[list(refs).index(family)]
    trial = rows.copy()
    row = rows[target]
    trial[target] = (*row[:5], *example[5:8], *row[8:10], "Trial only, see hook_extension.py")
    for col in (5, 6):
        extra = repeats(trial, col) - repeats(rows, col)
        print(col, sorted((len(a), a[0], b[0]) for a, b in extra))
    if args.trial:
        with args.trial.open("x", encoding="utf8", newline="") as out:
            csv.writer(out, delimiter="\t", lineterminator="\n").writerows(trial)


if __name__ == "__main__":
    main()
