"""Decode both pages of DECODE R5581 with the archive's key sheet, R5347.

signs.txt is our own reading of the DECODE images; rows are numbered page.row.
The key is that of EXP23 with the further signs of key_extra.tsv. No image is
needed here and none is stored in the repository.
"""
import argparse
from collections import Counter
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from experiments.exp23_sforza_r5528.run import decode, read_key, table, units

HERE = Path(__file__).resolve().parent
OUT = ROOT / "data/processed/r5581_reading.tsv"


def read_rows(path):
    """Map page.row to the rest of the line."""
    return dict(s.split(" ", 1) for s in path.read_text(encoding="utf8").splitlines())


def read_records():
    rows = {n: s.split() for n, s in read_rows(HERE / "signs.txt").items()}
    return decode(rows, {**read_key(), **read_key(HERE / "key_extra.tsv")})


def compare(records, edition):
    """Return the rows where the edition departs from the valued signs."""
    ours = {}
    for r in records:
        ours.setdefault(r["line"], []).extend([r["value"]] if r["value"] else [])
    return [n for n in ours if units(edition.get(n, "")) != ours[n]]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    records, edition = read_records(), read_rows(HERE / "edition.txt")
    for line, words in edition.items():
        print(line, words)
    bad = compare(records, edition)
    for n in bad:
        print(n, "decode:", "".join(r["value"] for r in records if r["line"] == n))
    if bad:
        raise ValueError(f"Edition departs from the decode: {bad}")
    print("signs:", len(records), dict(Counter(r["kind"] for r in records)))
    text = table(records)
    if args.write:
        OUT.write_text(text, encoding="utf8", newline="\n")
    elif OUT.read_text(encoding="utf8") != text:
        raise ValueError("Saved table differs")


if __name__ == "__main__":
    main()
