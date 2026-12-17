"""Compare the supplied column order and local alterations against grammar anchors."""

from collections import Counter
import csv
from itertools import combinations
from pathlib import Path
from random import Random


HERE = Path(__file__).resolve().parent
CONTROL_COUNT = 499


def load_expected(height, width):
    anchors = [dict() for _ in range(width)]
    with (HERE / "grammar-anchors.tsv").open(encoding="utf-8", newline="") as source:
        for entry in csv.DictReader(source, delimiter="	"):
            start = (int(entry["row"]) - 1) * width + int(entry["column"]) - 1
            for offset, expected in enumerate(entry["expected"]):
                if expected == ".":
                    continue
                row, column = divmod((start + offset) % (height * width), width)
                prior = anchors[column].setdefault(row, expected)
                if prior != expected:
                    raise ValueError(f"Conflicting anchor at row {row + 1}, column {column + 1}: "
                                     f"{prior} vs {expected} ({entry['phrase']})")
    return anchors


def agreement(actual, expected):
    return int(actual == expected) - int(actual != expected and actual != "?")


def column_score(letters, expectations, roll=0):
    return sum(agreement(letters[(row + roll) % len(letters)], expected)
               for row, expected in expectations.items())


def changes(columns, anchors):
    base = [column_score(column, expected) for column, expected in zip(columns, anchors)]
    for a, b in combinations(range(len(columns)), 2):
        new_a = column_score(columns[b], anchors[a])
        new_b = column_score(columns[a], anchors[b])
        yield new_a + new_b - base[a] - base[b], ("swap", a, b)
    for index, column in enumerate(columns):
        for roll in range(1, len(column)):
            yield (column_score(column, anchors[index], roll) - base[index],
                   ("roll", index, roll))


def comparison(columns, anchors, alteration=None):
    adjusted = list(columns)
    if alteration:
        kind, first, second = alteration
        if kind == "swap":
            adjusted[first], adjusted[second] = adjusted[second], adjusted[first]
        elif kind == "roll":
            adjusted[first] = adjusted[first][second:] + adjusted[first][:second]
        else:
            adjusted = [column[second:] + column[:second] for column in adjusted]
    outcomes = Counter()
    differences = []
    for column, expected_cells in enumerate(anchors):
        for row, expected in expected_cells.items():
            old, new = columns[column][row], adjusted[column][row]
            outcomes["match" if new == expected else "hole" if new == "?" else "mismatch"] += 1
            if (old == expected) != (new == expected):
                differences.append((row + 1, column + 1, old, new, expected))
    return outcomes, sorted(differences)


def shuffled(anchors, rng):
    permuted = []
    for column in anchors:
        values = list(column.values())
        rng.shuffle(values)
        permuted.append(dict(zip(column, values)))
    return permuted


def describe(change):
    kind, first, second = change
    if kind == "swap":
        return f"swap C{first + 1} and C{second + 1}"
    return f"roll C{first + 1} forward by {second} rows"


def main():
    rows = (HERE.parents[1] / "decryption.txt").read_text(encoding="utf-8").splitlines()
    height, width = len(rows), len(rows[0])
    columns = list(zip(*rows))
    anchors = load_expected(height, width)
    print("C1–C21 below denote one-based positions in the supplied plaintext order.")
    print(f"Anchored positions={sum(map(len, anchors))}")
    baseline, _ = comparison(columns, anchors)
    print(f"Baseline={dict(baseline)} score={baseline['match'] - baseline['mismatch']}")
    ranked = sorted(changes(columns, anchors), reverse=True)
    rng = Random(6216)
    null = sorted(max(changes(columns, shuffled(anchors, rng)))[0] for _ in range(CONTROL_COUNT))
    max_gain = ranked[0][0]
    p = (1 + sum(gain >= max_gain for gain in null)) / (1 + CONTROL_COUNT)
    print(f"Tested {len(ranked)} alterations; null 99th percentile={null[494]}, p(max)={p:.3f}")
    for score, change in ranked[:10]:
        counts, affected = comparison(columns, anchors, change)
        gained = [cell for cell in affected if cell[3] == cell[4]]
        lost = [cell for cell in affected if cell[2] == cell[4]]
        print(f"{describe(change)}: gain={score}, {dict(counts)}")
        print(f"  gained matches={gained}; lost matches={lost}")

    base_score = baseline["match"] - baseline["mismatch"]
    row_rolls = []
    for roll in range(1, height):
        counts, _ = comparison(columns, anchors, ("whole-row-roll", 0, roll))
        row_rolls.append((counts["match"] - counts["mismatch"], roll))
    print(f"Most compatible nonzero whole-row roll at frozen offsets={max(row_rolls)}; baseline={base_score}")
    print("Positions of exact glyph evidence are held fixed when assessing the row-roll scores.")


if __name__ == "__main__":
    main()
