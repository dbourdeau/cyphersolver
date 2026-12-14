#!/usr/bin/env python3
"""Apply the existing M97 roll 13 collation, preserving uncertainty and line breaks."""
import argparse
import csv
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
KEY_PATH = Path("targets/morris1813/beling/key/codebook_M97_13_transcription.csv")
DEFAULT_KEY = HERE.parent / KEY_PATH.relative_to("targets")
DOCUMENTS = ("poinsett60", "poinsett154", "poinsett184", "butler177")
GROUP = re.compile(r"([0-9?]+)([o+v_]*)")
FRAME = re.compile(r"# (\d{3}-\d{4}(?:-?[LR])?)\b")


def load_key(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return {
            row["code_number"]: row["reading"].strip()
            for row in csv.DictReader(stream)
            if row["reading"].strip() not in {"", "?", "—"}
        }


def value(token, key):
    if token.startswith("[") and token.endswith("]"):
        return token
    match = GROUP.fullmatch(token)
    if not match:
        raise ValueError(f"Invalid transcription token {token!r}")
    number, marks = match.groups()
    if token == "1167+":
        return "well"
    reading = key.get(number)
    if reading is None:
        return f"⟨{token}⟩"
    if marks == "o":
        return reading + "s"
    return f"{reading}{{{marks}}}" if marks else reading


def rows(doc, key):
    frame = None
    for line in (HERE / f"{doc}-transcription.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if match := FRAME.match(line):
            frame = match[1]
            row = 0
        elif line and not line.startswith("#"):
            if frame is None:
                raise ValueError(f"{doc}: missing frame label")
            row += 1
            tokens = line.split()
            yield frame, row, line, " ".join(value(token, key) for token in tokens)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key", type=Path, default=DEFAULT_KEY, help="M97 roll 13 transcription CSV")
    parser.add_argument("--document", choices=DOCUMENTS)
    args = parser.parse_args()
    key = load_key(args.key)
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("document", "frame", "row", "groups", "WE028"))
    for doc in (args.document,) if args.document else DOCUMENTS:
        for row in rows(doc, key):
            writer.writerow((doc, *row))


if __name__ == "__main__":
    main()
