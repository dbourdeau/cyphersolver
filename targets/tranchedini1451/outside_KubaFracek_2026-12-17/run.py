"""Decode two postscripts of Nicodemo Tranchedini with his own key sheet (DECODE R5318).

signs_r*.txt and key.tsv are our own readings of the DECODE images; no image is
needed here and none is stored in the repository. key.tsv has only the signs
that occur in the two letters.
"""
import argparse
from collections import Counter
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.exp27_sforza_cotta import run as cotta  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = ROOT / "data/processed/nicodemo_reading.tsv"
RECORDS = "5433 5435".split()


def decode(record):
    return cotta.decode(record, here=HERE)


def read_edition():
    return cotta.read_edition(HERE)


def departures(edition):
    return cotta.departures(edition, RECORDS, HERE)


def table():
    return cotta.table(RECORDS, HERE)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    edition = read_edition()
    for n, text in edition.items():
        print(n, text)
    bad = departures(edition)
    for row in bad:
        print(*row, sep="\n  ")
    if bad:
        raise ValueError(f"Edition departs from the decode in {len(bad)} rows")
    for rec in RECORDS:
        print(rec, dict(Counter(r["kind"] for r in decode(rec))))
    if args.write:
        OUT.write_text(table(), encoding="utf8", newline="\n")
    elif OUT.read_text(encoding="utf8") != table():
        raise ValueError("Saved table differs")


if __name__ == "__main__":
    main()
