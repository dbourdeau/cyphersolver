"""Decode DECODE R5528 from our sign list with the archive's key sheet, R5347.

signs.txt and key.tsv are our own readings of the DECODE images. No image is
needed here and none is stored in the repository. A code such as e2 means the
second sign that the sheet gives for the letter e.
"""
import argparse
from collections import Counter
import csv
from io import StringIO
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = ROOT / "data/processed/r5528_reading.tsv"


def read_signs(path=HERE / "signs.txt"):
    return {int(s[:2]): s[3:].split() for s in path.read_text(encoding="utf8").splitlines()}


def read_key(path=HERE / "key.tsv"):
    with path.open(encoding="utf8", newline="") as handle:
        return {r["code"]: r for r in csv.DictReader(handle, delimiter="\t")}


def read_edition(path=HERE / "edition.txt"):
    return {int(s[:2]): s[3:] for s in path.read_text(encoding="utf8").splitlines()}


def decode(rows, key):
    return [dict(line=n, token=j, sign=s, value=key[s]["value"], kind=key[s]["kind"])
            for n, signs in sorted(rows.items()) for j, s in enumerate(signs, 1)]


def units(text):
    """Letters and {sheet words} of an edition row; the sheet has one sign set for u and v."""
    return [a or b.lower().replace("u", "v") for a, b in re.findall(r"\{([^}]*)\}|([A-Za-z?])", text)]


def table(records):
    buf = StringIO()
    writer = csv.DictWriter(buf, list(records[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    return buf.getvalue()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    records = decode(read_signs(), read_key())
    for line, words in read_edition().items():
        ours = [r["value"] for r in records if r["line"] == line and r["value"]]
        if units(words) != ours:
            raise ValueError(f"Edition row {line:02} departs from the decode: {ours}")
        print(f"{line:02} {words}")
    print("signs:", len(records), dict(Counter(r["kind"] for r in records)))
    text = table(records)
    if args.write:
        OUT.write_text(text, encoding="utf8", newline="\n")
    elif OUT.read_text(encoding="utf8") != text:
        raise ValueError("Saved table differs")


if __name__ == "__main__":
    main()
