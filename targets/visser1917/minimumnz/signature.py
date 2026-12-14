"""Align the surname on M1085-301-2853 against L8 without using L8 values."""
from collections import defaultdict
from itertools import combinations

from replay import rows

NAME = "HOROTWISCHKA"


def label(row, column):
    return row[column].split()[0].strip('?"')


def compare(table, column, omit_doubtful):
    observed = defaultdict(set)
    for row in table:
        if row["line"] == "L8" or (omit_doubtful and row["proposed"].startswith("?")):
            continue
        group = label(row, column)
        if group != "#":
            observed[group].add(row["value"])
    last = [(int(r["position"]), label(r, column)) for r in table if r["line"] == "L8"]
    assert len(last) == len(NAME) + 1
    print(column, "omit doubtful training positions" if omit_doubtful else "all training positions")
    print("gap supported absent unseen conflicting_pairs")
    for i, (position, _) in enumerate(last):
        pairs = list(zip(last[:i] + last[i+1:], NAME, strict=True))
        absent, unseen = [], []
        for (p, group), letter in pairs:
            if not observed[group]:
                unseen.append(p)
            elif letter not in observed[group]:
                absent.append(p)
        conflicts = [(a, b) for ((a, x), c), ((b, y), d) in combinations(pairs, 2)
                     if x == y and c != d]
        print(position, len(NAME) - len(absent) - len(unseen), absent, unseen, conflicts)


if __name__ == "__main__":
    table = rows("positions.tsv")
    for column in ("v3", "proposed"):
        for omit in (False, True):
            compare(table, column, omit)
