"""Decode two unsigned slips from Genoa with the key "Cum nobili Blasio de Gradi" (ms. Albertoni 97).

signs_r*.txt and key.tsv are our own readings of the DECODE images and of the
register page; no image is needed here and none is stored in the repository.
key.tsv has only the signs that occur in the two slips.
"""
import argparse
from collections import Counter
import math
from pathlib import Path
import random
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.exp27_sforza_cotta import run as cotta  # noqa: E402
from experiments.exp33_sforza_blasio import run as blasio  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = ROOT / "data/processed/galee_reading.tsv"
RECORDS = "5459 5460".split()


def decode(record, key=None):
    return cotta.decode(record, key, HERE)


def read_edition():
    return cotta.read_edition(HERE)


def departures(edition):
    return cotta.departures(edition, RECORDS, HERE)


def table():
    return cotta.table(RECORDS, HERE)


def control(trials=200, seed=34):
    """Mean log score a letter by letter pairs of the EXP33 letters, and for shuffled letter values."""
    model = "".join(cotta.cipher_text(blasio.decode(r)) for r in blasio.RECORDS)
    pairs, firsts = Counter(zip(model, model[1:])), Counter(model)
    key, rng = cotta.read_key("", HERE), random.Random(seed)

    def score(k):
        text = "".join(cotta.cipher_text(decode(r, k)) for r in RECORDS)
        return sum(math.log((pairs[p] + .1) / (firsts[p[0]] + 2.6)) for p in zip(text, text[1:])) / len(text)

    signs = [s for s, v in key.items() if v.isalpha()]
    best = -math.inf
    for _ in range(trials):
        values = [key[s] for s in signs]
        rng.shuffle(values)
        best = max(best, score({**key, **dict(zip(signs, values))}))
    return score(key), best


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
        print("Letter pairs of EXP33: key %.2f a letter, best of 200 shuffled keys %.2f" % control())
    if args.write:
        OUT.write_text(table(), encoding="utf8", newline="\n")
    elif OUT.read_text(encoding="utf8") != table():
        raise ValueError("Saved table differs")


if __name__ == "__main__":
    main()
