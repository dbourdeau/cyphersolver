"""Apply the third-reading tables to Kvant's D copy and print changed lines."""

import argparse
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



def write_affected_words(writer, original, revised, key_rows):
    before = [group for groups in original.values() for group in groups]
    after = [group for line, groups in original.items() for group in revised.get(line, groups)]
    words = list(rows(SOURCE / "reading_90R_93L.tsv"))
    if [group for word in words for group in word["groups"].split()] != before:
        raise ValueError("D word readings do not match the D transcription")
    key = {code: row["value"] for code, row in key_rows.items()}

    writer.writerow(("word_index", "lines", "original_word", "original_status",
                     "D_groups", "revised_groups", "D_replay", "revised_replay",
                     "revised_unwitnessed"))
    start = 0
    for word in words:
        groups = word["groups"].split()
        stop = start + len(groups)
        changed = after[start:stop]
        start = stop
        if groups == changed:
            continue
        unwitnessed = dict.fromkeys(
            group for group in changed
            if key_rows.get(group, {}).get("provenance")
            not in {"witnessed_glossed", "witnessed_null"}
        )
        writer.writerow(
            (word["idx"], word["lines"], word["word"], word["status"], word["groups"],
             " ".join(changed), decode(groups, key), decode(changed, key), " ".join(unwitnessed))
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--words", action="store_true", help="compare affected D reading rows")
    args = parser.parse_args()
    original = {
        str(int(row["page"].split("_")[0])) + row["page"][-1] + row["line"][1:]: row["groups"].split()
        for row in rows(SOURCE / "transcription_90R_93L_D.tsv")
    }
    key_rows = {row["code"]: row for row in rows(SOURCE / "key_490_plus_30_provenance.tsv")}
    key = {code: row["value"] for code, row in key_rows.items()}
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
    if args.words:
        write_affected_words(writer, original, revised, key_rows)
        return
    writer.writerow(("line", "D_groups", "revised_groups", "D_replay", "revised_replay"))
    for line in sorted(revised):
        before, after = original[line], revised[line]
        writer.writerow(
            (line, " ".join(before), " ".join(after), decode(before, key), decode(after, key))
        )


if __name__ == "__main__":
    main()
