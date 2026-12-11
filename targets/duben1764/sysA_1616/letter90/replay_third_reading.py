"""Apply the third-reading tables to Kvant's D copy and print changed lines."""

import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "../../kvant_90R-93L/r31_2026-12-09"
TABLES = ("90r-third-reading.tsv", "91l-third-reading.tsv", "91r-third-reading.tsv", "92l-third-reading.tsv", "92r-third-reading.tsv", "93l-third-reading.tsv")


def rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        yield from csv.DictReader(stream, delimiter="\t")


def decode(groups, key):
    return " ".join(
        value for group in groups if (value := key.get(group, f"[{group}]"))
    )


def main():
    original = {
        str(int(row["page"].split("_")[0])) + row["page"][-1] + row["line"][1:]: row["groups"].split()
        for row in rows(SOURCE / "transcription_90R_93L_D.tsv")
    }
    key = {
        row["code"]: row["value"]
        for row in rows(SOURCE / "key_490_plus_30_provenance.tsv")
    }
    revised = {}
    checked = set()
    for table in TABLES:
        for row in rows(HERE / table):
            line = row["line"]
            index = int(row["group"]) - 1
            position = (line, index)
            if position in checked or original[line][index] != row["Kvant_D"]:
                raise ValueError(f"{line} group {index + 1}: duplicate or D copy mismatch")
            checked.add(position)
            replacement = row.get("third_reading") or row["visual_preference"]
            if replacement.isdecimal() and replacement != row["Kvant_D"]:
                revised.setdefault(line, original[line].copy())[index] = replacement

    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("line", "D_groups", "revised_groups", "D_replay", "revised_replay"))
    for line in sorted(revised):
        before, after = original[line], revised[line]
        writer.writerow(
            (line, " ".join(before), " ".join(after), decode(before, key), decode(after, key))
        )


if __name__ == "__main__":
    main()
