"""Apply the documented mark interpretations to selected occurrences in No. 60."""

import argparse
import csv
from pathlib import Path
import runpy
import sys


ROOT = Path(__file__).resolve().parent


def main():
    literal = runpy.run_path(str(ROOT / "replay.py"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key", type=Path, default=literal["DEFAULT_KEY"])
    args = parser.parse_args()
    key = literal["load_key"](args.key)
    groups = {(frame, row): written.split() for frame, row, written, _ in literal["rows"]("poinsett60", key)}
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("frame", "row", "slot", "code", "key_value", "expanded", "word"))
    with (ROOT / "no60-marks.tsv").open(encoding="utf-8", newline="") as source:
        for record in csv.DictReader(source, delimiter="\t"):
            frame, row, slot = record["frame"], int(record["row"]), int(record["slot"])
            written = groups[frame, row][slot - 1]
            match = literal["GROUP"].fullmatch(written)
            value, mark = key[match[1]], match[2]
            if written != record["written"] or value != record["key_value"]:
                raise ValueError(f"Unexpected cipher or key at {frame}.{row}.{slot}")
            index = int(record["index"])
            if record["operation"] == "double" and mark == "+" and 1 <= index <= len(value):
                expanded = value[:index] + value[index - 1:]
            elif record["operation"] == "withdraw-tail" and mark == "v" * index and 1 <= index < len(value):
                expanded = value[:-index]
            else:
                raise ValueError(f"Invalid mark operation at {frame}.{row}.{slot}")
            writer.writerow((frame, row, slot, written, value, expanded, record["word"]))


if __name__ == "__main__":
    main()
