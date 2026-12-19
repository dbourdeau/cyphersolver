"""Decode five letters of the Duke of Milan to Otto del Carretto in Rome (about 1456 to 1458).

The key is in ms. Albertoni 97, f. 69v (DECODE R2853, image P82), "Cum domino
Ottone de Carreto". signs_r*.txt and key.tsv are our own readings of the DECODE
images; no image is needed here and none is stored in the repository.
"""
import argparse
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path
import random
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.exp27_sforza_cotta import run as cotta  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = ROOT / "data/processed/carretto_reading.tsv"
RECORDS = "5530 5487 5486 5449 5448".split()


def decode(record, key=None):
    return cotta.decode(record, key, HERE)


def read_edition():
    return cotta.read_edition(HERE)


def departures(edition):
    return cotta.departures(edition, RECORDS, HERE)


def table():
    return cotta.table(RECORDS, HERE)


def clear_copy():
    """The decipherment that a hand of the time wrote under R5530."""
    lines = (HERE / "clear_r5530.txt").read_text(encoding="utf8").splitlines()
    return cotta.letters("".join(s for s in lines if s[0] != "#")).removeprefix("perche")


def control(trials=200, seed=30):
    """Likeness of the decode of R5530 to that old copy, and for keys with shuffled values."""
    key, clear, rng = cotta.read_key("5530", HERE), clear_copy(), random.Random(seed)
    signs = [s for s, v in key.items() if v.isalpha() and len(v) <= 2]

    def likeness(k):
        return SequenceMatcher(None, cotta.cipher_text(decode("5530", k)), clear, autojunk=False).ratio()

    best = 0
    for _ in range(trials):
        values = [key[s] for s in signs]
        rng.shuffle(values)
        best = max(best, likeness({**key, **dict(zip(signs, values))}))
    return likeness(key), best


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--control", action="store_true")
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
    if args.control:
        print("R5530 against the old decipherment: key %.3f, best of 200 shuffled keys %.3f" % control())
    if args.write:
        OUT.write_text(table(), encoding="utf8", newline="\n")
    elif OUT.read_text(encoding="utf8") != table():
        raise ValueError("Saved table differs")


if __name__ == "__main__":
    main()
