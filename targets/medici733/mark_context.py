"""Compare mark agreement between faces with the neighbour's base fixed."""
import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path

import numpy as np

from last_line import transcription


def contexts(rows, step):
    grouped = defaultdict(lambda: {"r": [], "v": []})
    for i, row in enumerate(rows):
        if not 0 <= i+step < len(rows):
            continue
        other = rows[i+step]
        if row[:2] != other[:2] or "?" in (row[5], other[5]):
            continue
        grouped[row[6]][row[0]].append((row[7], other[6], other[5], row[2]))
    return grouped


def test(rows, step, trials):
    rng = np.random.default_rng(733)
    total = np.zeros((trials+1, 2))
    count = distinct = different = agree = 0
    for base, sides in contexts(rows, step).items():
        r, v = sides["r"], sides["v"]
        marks = sorted({x[0] for x in r+v})
        if len(marks) < 2:
            continue
        pairs = [(i, j) for i, a in enumerate(r) for j, b in enumerate(v) if a[1] == b[1]]
        if not pairs:
            continue
        freq = Counter(r[i][1] for i, j in pairs)
        weight = np.array([1/freq[r[i][1]] for i, j in pairs])

        def shuffled(side):
            matrix = np.tile([marks.index(x[0]) for x in side], (trials+1, 1))
            matrix[1:] = rng.permuted(matrix[1:], axis=1)
            return matrix

        left, right = zip(*pairs)
        matches = shuffled(r)[:, left] == shuffled(v)[:, right]
        total[:, 0] += matches.sum(axis=1)
        total[:, 1] += (matches*weight).sum(axis=1)
        count += len(pairs)
        distinct += len(freq)
        for i, j in pairs:
            if r[i][2] != v[j][2]:
                different += 1
                agree += r[i][0] == v[j][0]
        if base == "looped_bar":
            print(base, Counter(r[i][1] for i, j in pairs if r[i][0] == v[j][0]))
    for scores, n in zip(total.T, (count, distinct)):
        print(n, "observed", round(scores[0], 3), "shuffle mean", round(scores[1:].mean(), 3),
              "at least observed", int((scores[1:] >= scores[0]-1e-9).sum()), "of", trials)
    print("different neighbour family", agree, "/", different)



def shared(rows, step, trials, marked_only=False, omit=None):
    # Preserve all within-base matches. Rename each base's marks on both faces together.
    rng = np.random.default_rng(733)
    groups = contexts(rows, step)
    marks = sorted({m for sides in groups.values() for side in sides.values()
                    for m, _, _, _ in side})
    neighbours = sorted({b for sides in groups.values() for side in sides.values()
                         for _, b, _, _ in side})
    pooled = np.zeros((2, trials+1, len(marks), len(neighbours)))
    within = 0
    for base, sides in groups.items():
        if base == omit:
            continue
        if marked_only:
            sides = {f: [x for x in side if x[0] != "none"] for f, side in sides.items()}
        names = sorted({x[0] for side in sides.values() for x in side})
        if len(names) < 2:
            continue
        selected = [marks.index(m) for m in names]
        order = np.tile(np.arange(len(names)), (trials+1, 1))
        order[1:] = rng.permuted(order[1:], axis=1)
        vectors = []
        for i, face in enumerate("rv"):
            table = np.zeros((len(names), len(neighbours)))
            for m, b, _, _ in sides[face]:
                table[names.index(m), neighbours.index(b)] += 1
            table -= table.sum(axis=1, keepdims=True)*table.sum(axis=0)/max(1, table.sum())
            vectors.append(table)
            pooled[i][:, selected] += table[order]
        within += (vectors[0]*vectors[1]).sum()
    scores = np.einsum("ijk,ijk->i", *pooled) - within
    print("different bases", "marked only" if marked_only else "all", "omit", omit, round(scores[0], 3), "shuffle mean", round(scores[1:].mean(), 3),
          "at least observed", int((scores[1:] >= scores[0]-1e-9).sum()), "of", trials)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trial", type=Path, help="optional combined_trial.py headerless TSV")
    args = parser.parse_args()
    rows = list(transcription())
    if args.trial:
        with args.trial.open(encoding="utf8") as f:
            trial = list(csv.reader(f, delimiter="\t"))
        assert [r[2] for r in rows] == [r[2] for r in trial]
        rows = trial
    for step in (1, -1):
        print("following" if step == 1 else "preceding")
        test(rows, step, 9999)
        shared(rows, step, 9999)
        shared(rows, step, 9999, marked_only=True)
    for base in ("left_open_bracket", "right_terminal_bar"):
        shared(rows, 1, 9999, omit=base)
