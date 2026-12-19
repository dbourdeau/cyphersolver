"""Combine separate image trials without changing the reviewed export."""

import argparse
import csv
from collections import Counter
from pathlib import Path

from combined_trial import repeats
from last_line import transcription

TRIALS = {
    "crossing_controls": {"r6.7": "r17.5", "r13.18": "r17.5"},
    "family_controls": {"r4.13": "r10.19", "r23.2": "r10.25"},
    "footed_cross": {"r15.24": "r21.20", "r21.20": "r21.20"},
    "upper_dots": {"r12.32": "r17.6", "v7.19": "r17.6"},
    "lower_brackets": {"v10.25": "r7.33"},
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--right-arm", action="store_true", help="include the r18.30 trial")
    args = parser.parse_args()
    trials = TRIALS.copy()
    if args.right_arm:
        trials["right_arm"] = {"r18.30": "r10.17"}
    rows = list(transcription())
    combined = rows.copy()
    parts = {r[5]: r[6:8] for r in rows}
    parts["r21.20"] = ("cross_with_lower_bar", "curl")
    for trial, expected in trials.items():
        changes = {}
        with (args.folder / (trial + ".tsv")).open(encoding="utf8") as f:
            for i, (a, line) in enumerate(
                zip(rows, csv.reader(f, delimiter="\t"), strict=True)
            ):
                b = tuple(line)
                if a == b:
                    continue
                assert a == combined[i] and len(a) == len(b)
                assert a[:5] == b[:5] and a[8:10] == b[8:10] and parts[b[5]] == b[6:8]
                assert a[5] == ("r18.14" if a[2] == "r12.32" else "?")
                changes[a[2]] = b[5]
                combined[i] = b
        assert changes == expected
    counts = Counter(r[5] for r in combined if r[5] != "?")
    print(len(rows), sum(counts.values()), len(counts), min(counts.values()))
    assert min(counts.values()) >= 2
    for col in (5, 6):
        old = repeats(rows, col)
        new = repeats(combined, col)
        print(
            col,
            "gained",
            Counter(len(a) for a, b in new - old),
            "lost",
            Counter(len(a) for a, b in old - new),
        )
        for a, b in sorted(old - new):
            print("lost", a, b)
        for a, b in sorted(new - old):
            if len(a) >= 4:
                print("gain", a, b)
        for trial, changes in trials.items():
            alone = repeats(
                [b if a[2] in changes else a for a, b in zip(rows, combined)], col
            )
            print(trial, len(alone - old), len(old - alone))
    if args.output:
        with args.output.open("x", encoding="utf8", newline="") as f:
            csv.writer(f, delimiter="\t", lineterminator="\n").writerows(combined)


if __name__ == "__main__":
    main()
