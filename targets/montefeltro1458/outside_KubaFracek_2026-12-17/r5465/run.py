"""Decode R5465 with the key of Federico, count of Urbino (f. 75r of ms. Albertoni 97).

signs_r5465.txt and key.tsv are our own readings of the DECODE images; no image is
needed here and none is stored in the repository. The decoder is that of EXP27.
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

HERE = Path(__file__).resolve().parent
OUT = ROOT / "data/processed/r5465_reading.tsv"
RECORDS = "5465".split()


def decode(record):
    return cotta.decode(record, here=HERE)


def read_edition():
    return cotta.read_edition(HERE)


def departures(edition):
    return cotta.departures(edition, RECORDS, HERE)


def control(trials=200, seed=32):
    """Letter-pair score of the decode under the key, and the best under shuffled keys.

    The pairs are counted in the four Urbino letters of EXP29, so no reading of R5465 enters the model.
    """
    there = ROOT / "experiments/exp29_sforza_urbino"
    pairs, firsts = Counter(), Counter()
    for rec in "5559 5556 5556b 5555 5563".split():
        text = cotta.cipher_text(cotta.decode(rec, here=there))
        pairs.update(zip(text, text[1:]))
        firsts.update(text)

    def score(key):
        text = cotta.cipher_text(cotta.decode("5465", key, HERE))
        return sum(math.log((pairs[p] + .1) / (firsts[p[0]] + 2.6)) for p in zip(text, text[1:])) / len(text)

    key, rng = cotta.read_key("5465", HERE), random.Random(seed)
    signs = [s for s, v in key.items() if v.isalpha() and len(v) == 1 and v.islower()]
    shuffled = []
    for _ in range(trials):
        values = [key[s] for s in signs]
        rng.shuffle(values)
        shuffled.append(score({**key, **dict(zip(signs, values))}))
    return score(key), max(shuffled)


def table():
    return cotta.table(RECORDS, HERE)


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
        print("letter pairs: key %.3f, best of 200 shuffled keys %.3f" % control())
    if args.write:
        OUT.write_text(table(), encoding="utf8", newline="\n")


if __name__ == "__main__":
    main()
