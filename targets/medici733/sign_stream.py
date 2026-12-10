"""Write the current sign stream to stdout. Each ? is one unclassified candidate."""
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def main():
    families = {}
    for row in read("concordance.tsv"):
        names = row["checked_positions"].split()
        if row["exemplar"] not in names:
            raise ValueError(f"unlisted exemplar {row['exemplar']}")
        for p in names:
            if p in families:
                raise ValueError(f"duplicate assignment at {p}")
            families[p] = row["exemplar"]
    lines = defaultdict(list)
    for row in read("signs.tsv"):
        if row["surface"] == "candidate":
            face, line, position = row["face"], row["line"], row["position"]
            lines[face, line].append(families.pop(f"{face}{line}.{position}", "?"))
    if families:
        raise ValueError(f"assignments outside the foreground ledger: {list(families)}")
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("face", "line", "signs"))
    for (face, line), signs in lines.items():
        writer.writerow((face, line, " ".join(signs)))


if __name__ == "__main__":
    main()
