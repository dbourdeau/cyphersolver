"""Compare cross-face repeats with shuffles preserving adjacent sign pairs."""
from collections import Counter, defaultdict
from itertools import groupby
from random import Random

from last_line import transcription


BOUNDARY = "?"
LENGTHS = range(3, 8)
TRIALS = 3000


def assigned_runs():
    lines = defaultdict(list)
    for face, line, _, _, _, family, *_ in transcription():
        lines[face, line].append(family)

    runs = defaultdict(list)
    for (face, _), symbols in lines.items():
        runs[face].extend(
            list(group) for assigned, group in groupby(symbols, lambda sign: sign != BOUNDARY)
            if assigned
        )
    return runs


def repeat_counts(runs, size):
    windows = {
        face: Counter(
            tuple(run[start:start + size])
            for run in sequences
            for start in range(len(run) - size + 1)
        )
        for face, sequences in runs.items()
    }
    recto, verso = windows["r"], windows["v"]
    pairs = sum(count * verso[window] for window, count in recto.items())
    return pairs, sum(recto.values()), sum(verso.values())


def shuffled_runs(runs, rng):
    edges = defaultdict(list)
    for run in runs:
        path = [BOUNDARY, *run, BOUNDARY]
        for source, destination in zip(path, path[1:]):
            edges[source].append(destination)
    for outgoing in edges.values():
        rng.shuffle(outgoing)

    # Traverse each edge once. The shared boundary allows transitions to
    # move between runs, while the directed edge counts stay fixed.
    circuit = []
    trail = [BOUNDARY]
    while trail:
        outgoing = edges[trail[-1]]
        if outgoing:
            trail.append(outgoing.pop())
        else:
            circuit.append(trail.pop())
    return [
        list(group)
        for assigned, group in groupby(reversed(circuit), lambda sign: sign != BOUNDARY)
        if assigned
    ]


def main():
    observed = assigned_runs()
    rng = Random(2395)
    targets = {size: repeat_counts(observed, size) for size in LENGTHS}
    reached, maxima, recto_total, verso_total = (Counter() for _ in range(4))

    for _ in range(TRIALS):
        control = {face: shuffled_runs(runs, rng) for face, runs in observed.items()}
        for size in LENGTHS:
            pairs, recto, verso = repeat_counts(control, size)
            reached[size] += pairs >= targets[size][0]
            maxima[size] = max(maxima[size], pairs)
            recto_total[size] += recto
            verso_total[size] += verso

    print("length  observed  recto  verso  control recto  control verso  control max  reached")
    for size, (pairs, recto, verso) in targets.items():
        print(f"{size:6} {pairs:9} {recto:6} {verso:6}"
              f" {recto_total[size] / TRIALS:14.1f} {verso_total[size] / TRIALS:14.1f}"
              f" {maxima[size]:12} {reached[size]:4}/{TRIALS}")


if __name__ == "__main__":
    main()
