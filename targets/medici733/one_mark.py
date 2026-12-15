"""List four-base passages in a coordinate export that differ in one full sign."""
import csv
import sys
from collections import defaultdict
from itertools import combinations, groupby


def line_id(row):
    return row["surface"], row["cipher_line"]


def main():
    rows = csv.DictReader(sys.stdin, delimiter="\t")
    by_bases = defaultdict(list)
    for _, group in groupby(rows, key=line_id):
        line = list(group)
        for i in range(len(line) - 3):
            window = line[i:i + 4]
            families = tuple(row["sign_family"] for row in window)
            if "?" not in families:
                bases = tuple(row["base"] for row in window)
                by_bases[bases].append((window[0]["source_position"], families))

    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("first_start", "second_start", "offset_1_based", "first_family", "second_family"))
    for windows in by_bases.values():
        for (start, first), (other_start, second) in combinations(windows, 2):
            differences = [i for i in range(4) if first[i] != second[i]]
            if len(differences) == 1:
                i = differences[0]
                writer.writerow((start, other_start, i + 1, first[i], second[i]))


if __name__ == "__main__":
    main()
