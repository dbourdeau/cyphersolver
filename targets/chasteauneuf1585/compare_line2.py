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

    # The manuscript separates two shapes that November labelled alike.
    # Each control is a different word on the original. See NOTES for the strokes.
    angular_c = [(2, 17), (3, 3), (5, 12)]
    hooked_o = [(4, 9), (5, 27), (2, 30)]
    assert all(signs[line][pos - 1] == "ч" for line, pos in angular_c)
    assert [signs[line][pos - 1] for line, pos in hooked_o] == ["ʃ", "ч", "ч"]
    assert old[4][8] == "o" and expected[29] == "o"
    supported = set(exact + compatible) | {30}
    print("With the manuscript o at 30:", len(supported), "/", len(expected))
    # These observations are tied to coordinates in the frozen transcription.
    # The proposed values include single-context hypotheses.
    reviewed = set()
    curls = {}
    with (TARGET / "sign-review.tsv").open(encoding="utf-8") as source:
        for row in csv.DictReader(source, delimiter="\t"):
            line, position = int(row["line"]), int(row["position"])
            assert (line, position) not in reviewed
            assert 1 <= position <= len(signs[line])
            assert signs[line][position - 1] == row["prior_label"]
            reviewed.add((line, position))
            if row["proposed_value"] == "quil":
                curls[line, position] = row["proposed_value"]
    assert curls == {(2, 22): expected[21], (4, 30): expected[21]}
    supported.add(22)
    print("With the repeated curl at 22:", len(supported), "/", len(expected))
    print("Outside this count:", sorted(set(range(1, len(expected) + 1)) - supported))
    print("Position references checked in sign review:", len(reviewed))


if __name__ == "__main__":
    main()
