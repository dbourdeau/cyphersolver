#!/usr/bin/env python3
"""Check archived objective values and, optionally, a new fixed-budget run."""
import argparse
from array import array
import csv
from hashlib import sha256
from math import isclose
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
ALPHABET = {char: index for index, char in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ?")}


def mean_score(projection, table):
    context = 26 * 729 + 26 * 27 + 26
    score = 0.0
    for char in projection:
        offset = 27 * context + ALPHABET[char]
        score += table[offset]
        context = offset % 19683
    return score / len(projection)


def archived(name, table):
    with (HERE / name).open(newline="", encoding="utf-8") as stream:
        records = list(csv.DictReader(stream, delimiter="\t"))
    for row in records:
        mean = mean_score(row["projection"], table)
        assert isclose(mean, float(row["score_per_cell"]), abs_tol=5.1e-7), row
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("model", type=Path, help="Rebuilt four-gram table")
    parser.add_argument("--refit", type=Path, help="New C++ output without a header")
    args = parser.parse_args()

    model_bytes = args.model.read_bytes()
    assert sha256(model_bytes).hexdigest() == (HERE / "model-hash.txt").read_text().split()[0]
    table = array("f")
    table.frombytes(model_bytes)
    assert len(table) == 27 ** 4

    screen = archived("screen.tsv", table)
    extended = archived("scores.tsv", table)
    assert len(screen) == 108 and len(extended) == 20
    assert {int(row["trial"]) for row in extended} == set(range(20))
    unshuffled, = (row for row in extended if row["trial"] == "0")
    assert unshuffled["projection"] == (TARGET / "decryption.txt").read_text().strip()
    actual = float(unshuffled["score_per_cell"])
    highest = max(float(row["score_per_cell"]) for row in extended if row["trial"] != "0")
    assert (actual, highest) == (0.663487, 0.314569)
    print(f"Verified {len(screen)} screening and {len(extended)} extended objective values.")
    print(f"265-cell fit {actual:.6f} per cell; best of 19 shuffled fits {highest:.6f}.")
    for name in ("decryption-rechecked.txt", "frozen/failed-275.txt"):
        plain = (TARGET / name).read_text().strip()
        print(f"Fixed-order score for {name}: {mean_score(plain, table):.6f} per cell.")
    if args.refit:
        with args.refit.open(newline="", encoding="utf-8") as stream:
            refitted = list(csv.reader(stream, delimiter="\t"))
        archived_rows = [list(row.values()) for row in extended]
        assert sorted(refitted) == sorted(archived_rows)
        print("Fresh extended refit matches all archived trials, orders, projections and scores.")


if __name__ == "__main__":
    main()
