"""Compare within-line gaps between identical ordered pairs on opposite faces."""
from collections import defaultdict
from itertools import pairwise, product
from random import Random
from statistics import mean, median

from last_line import transcription


def groups(column, before):
    lines = defaultdict(list)
    for row in transcription():
        lines[row[:2]].append(row)
    pairs = defaultdict(lambda: ([], []))
    for (face, _), line in lines.items():
        gaps = [int(b[3])-int(a[3]) for a, b in pairwise(line)]
        typical = median(gaps)
        for i, distance in enumerate(gaps):
            flank = i-1 if before else i+2
            if not 0 <= flank < len(line):
                continue
            key = line[i][column], line[i+1][column]
            neighbor = line[flank][column]
            if "?" not in key and neighbor != "?":
                outside = gaps[:max(0, i-1)] + gaps[i+2:]
                pairs[key][int(face == "v")].append(
                    (neighbor, distance, distance-typical, line[i][2],
                     distance-median(outside)))
    for key, (recto, verso) in pairs.items():
        same, other = [], []
        for i, j in product(range(len(recto)), range(len(verso))):
            (same if recto[i][0] == verso[j][0] else other).append((i, j))
        if same and other:
            yield key, recto, verso, same, other


def test(column, before, runs=10000):
    rng = Random(741)
    examples = list(groups(column, before))
    print("family" if column == 5 else "base", "before" if before else "after",
          len(examples), "pairs", *(sum(len(e[i]) for e in examples) for i in (3, 4)))
    for measure in (1, 2, 4):
        def scores(shuffle):
            values = []
            for _, r, v, same, other in examples:
                a = [row[measure] for row in r]
                b = [row[measure] for row in v]
                if shuffle:
                    rng.shuffle(a)
                    rng.shuffle(b)
                values.append(tuple(sum(abs(a[i]-b[j]) for i, j in group)/len(group)
                                    for group in (same, other)))
            return values

        observed = scores(False)
        differences = [y-x for x, y in observed]
        total = sum(differences)
        count = sum(sum(y-x for x, y in scores(True)) >= total for _ in range(runs))
        minimum = (total-max(differences))/(len(differences)-1)
        print(measure, *(round(mean(t), 3) for t in zip(*observed)),
              "shuffle", count, "of", runs, "drop one", round(minimum, 3))
        if measure == 2:
            for (_, r, v, _, _), diff in zip(examples, differences):
                print("  ", round(diff, 2), *(str(t[3])+":"+str(t[2]) for t in r+v))


if __name__ == "__main__":
    for column in (5, 6):
        for before in (True, False):
            test(column, before)
