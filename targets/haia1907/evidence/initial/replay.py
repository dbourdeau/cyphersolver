"""Fixed reset-Vigenere replay for the June 1907 Brazilian telegrams."""

from pathlib import Path
from string import ascii_uppercase
import sys

ALPHABET = ascii_uppercase
KEY = Path(__file__).with_name("key.txt").read_text().strip()
SHIFTS = tuple(ALPHABET.index(letter) for letter in KEY)


def transform(group, direction):
    output = []
    for index, symbol in enumerate(group):
        if symbol == "?":
            output.append(symbol)
        else:
            offset = direction * SHIFTS[index % len(SHIFTS)]
            output.append(ALPHABET[(ALPHABET.index(symbol) + offset) % 26])
    return "".join(output)


if __name__ == "__main__":
    for name in sys.argv[1:]:
        print(name)
        for row in Path(name).read_text().splitlines():
            label, groups = row.split("\t")
            print(label, " ".join(transform(group, -1) for group in groups.split()))
