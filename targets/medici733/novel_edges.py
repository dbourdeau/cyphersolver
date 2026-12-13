"""Separate familiar sign pairs from new ones in the two-class trial."""
import csv
import random
from collections import defaultdict
from pathlib import Path

from last_line import transcription
from test_alternation import control, fit, manuscript, TRIALS


def current(column):
    lines = defaultdict(list)
    for row in transcription():
        lines[row[:2]].append(None if row[column] == "?" else row[column])
    return tuple([line for (f, _), line in lines.items() if f == face] for face in "rv")


def letters():
    parent = Path(__file__).resolve().parent.parent / "medici1521"
    with (parent / "decryption-tokens.tsv").open(encoding="utf8") as file:
        tokens = list(csv.DictReader(file, delimiter="\t"))
    key = {t["sign"]: t["value"] for t in tokens}
    halves = control()
    assert [s for half in halves for line in half for s in line] == [t["sign"] for t in tokens]
    assert all(t["value"] == key[t["sign"]] for t in tokens)
    assert sum(t["value"] == "<NULL>" for t in tokens) == 21
    return tuple([[s for s in line if key[s] != "<NULL>"] for line in half] for half in halves), {
        s: v in "aeiou" for s, v in key.items() if v != "<NULL>"}


def trial(train, test, oracle=None):
    side = fit(train)
    if oracle is not None:
        wrong = min((sorted(x for x in side if side[x] ^ flip != oracle[x])
                     for flip in (0, 1)), key=len)
        print("fitted disagreements", wrong, "of", len(side))
        side = {x: oracle[x] for x in side}
    edges = {(x, y) for line in train for x, y in zip(line, line[1:])
             if x in side and y in side}
    # Keep holes and unsupported signs in place.
    parts = []
    for line in test:
        indices = [i for i, x in enumerate(line) if x in side]
        adjacent = [i for i in range(len(indices)-1) if indices[i+1] == indices[i]+1]
        parts.append(([line[i] for i in indices], adjacent))

    def counts():
        n = [0]*4
        cross = [0]*4
        for seq, adjacent in parts:
            for i in adjacent:
                x, y = seq[i], seq[i+1]
                group = (0 if x == y else 1 if (x, y) in edges else
                         2 if (y, x) in edges else 3)
                n[group] += 1
                cross[group] += side[x] != side[y]
        return n, cross

    totals, hits = counts()
    rng = random.Random(1522)
    rates = []
    for _ in range(TRIALS):
        for seq, _ in parts:
            rng.shuffle(seq)
        n, c = counts()
        rates.append(c[3]/n[3])
    print(*(f"{x}/{y}" for x, y in zip(hits, totals)),
          f"new {hits[3]/totals[3]:.3f} shuffled {sum(rates)/TRIALS:.3f}",
          f"upper {(1+sum(r >= hits[3]/totals[3] for r in rates))/(TRIALS+1):.4f}")


if __name__ == "__main__":
    cleaned, vowels = letters()
    for label, halves, oracle in [
        ("733 previous mask", manuscript(), None),
        ("733 family", current(5), None),
        ("733 base", current(6), None),
        ("734", control(), None),
        ("734 omit nulls", cleaned, None),
        ("734 known classes", cleaned, vowels),
    ]:
        print(label, "identical direct reverse-only new")
        trial(*halves, oracle)
        trial(*halves[::-1], oracle)
