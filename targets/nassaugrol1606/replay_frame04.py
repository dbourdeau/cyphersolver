"""Replay the transcribed samples with the lower grid of C 667 frame 55."""

import csv
from pathlib import Path


DIRECTORY = Path(__file__).resolve().parent


def read_tsv(name):
    with (DIRECTORY / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def decode(sign, key):
    if sign == "?":
        return "[?]"
    shape, count = sign
    values = key[shape]
    if count == "?":
        return "{" + "".join(values) + "}"
    value = values[int(count)]
    if not value:
        raise ValueError(f"No letter for {sign}")
    return value


if __name__ == "__main__":
    key = {
        row["shape"]: [row[column].replace("-", "") for column in ("zero", "one", "two")]
        for row in read_tsv("lower-grid.tsv")
    }
    for row in read_tsv("frame04-samples.tsv"):
        reading = "".join(decode(sign, key) for sign in row["signs"].split())
        print(f"{row['region']} | {row['run']} | {reading} | {row['status']}")
