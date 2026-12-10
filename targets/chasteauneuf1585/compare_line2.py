"""Compare the November reading of line 2 with the BnF decipherment slip."""

import csv
from itertools import chain
from pathlib import Path

TARGET = Path(__file__).resolve().parent


def read_rows(filename, column):
    with (TARGET / filename).open(encoding="utf-8") as source:
        return {int(row["line"]): row[column].split()
                for row in csv.DictReader(source, delimiter="\t")}


def main():
    signs = read_rows("ciphertext.tsv", "labels")
    old = read_rows("november_values.tsv", "values")
    assert signs.keys() == old.keys() == set(range(1, 7))
    for line in signs:
        assert len(signs[line]) == len(old[line])
    print("Signs per line:", [len(row) for row in signs.values()])
    print("Total:", sum(map(len, signs.values())))

    # One comparison cell per manuscript sign. Position 22 could encode a word.
    words = ["ais", "il", "ny", "entrera", "encores", ["quil"], "en", "soit", "fort"]
    expected = list(chain.from_iterable(words))
    assert len(expected) == len(signs[2])
    exact = []
    compatible = []
    for pos, (label, prior, wanted) in enumerate(zip(signs[2], old[2], expected), 1):
        if prior == wanted:
            exact.append(pos)
        elif (label, wanted) in {("ꝩ", "l"), ("#", "f")}:
            compatible.append(pos)
        else:
            print(f"{pos:2}  {label}: November {prior}, slip {wanted}")
    print("Exact positions in the November value row:", len(exact))
    print("Additional matches in its published key:", compatible)
    print("Previously available sign values:", len(exact) + len(compatible), "/", len(expected))


if __name__ == "__main__":
    main()
