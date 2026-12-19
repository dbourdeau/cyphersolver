"""Decode five letters from Genoa in sign family L (R5564, R5565, R5582 upper slip,
R5583, R5584); the key was found from the ciphertext alone, all five together.

The sign lists and key.tsv are our own readings of the DECODE images; no image
is needed here and none is stored in the repository.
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
OUT = ROOT / "data/processed/fiesco_reading.tsv"
RECORDS = ["5564", "5565", "5582", "5583", "5584"]


def decode(record, key=None):
    return cotta.decode(record, key, HERE)


def read_edition():
    return cotta.read_edition(HERE)


def departures(edition):
    return cotta.departures(edition, RECORDS, HERE)


def table():
    return cotta.table(RECORDS, HERE)


def words(record="5564", key=None):
    """The decode cut at the word stops of the leaf."""
    out, cur = [], ""
    for r in decode(record, key):
        if r["sign"] == "/" or r["kind"] == "clear":
            out.append(cur)
            cur = ""
        elif r["kind"] in ("sign", "doubtful"):
            cur += cotta.letters(r["value"])
    out.append(cur)
    return [w for w in out if w]


def control(trials=200, seed=42):
    """Mean log score a letter by letter pairs of other Sforza editions, and for shuffled letter values."""
    model = ""
    for name in "exp27_sforza_cotta exp30_sforza_carretto exp33_sforza_blasio exp37_sforza_verulano exp38_sforza_basilea".split():
        model += "".join(cotta.letters(t) for t in cotta.read_edition(ROOT / "experiments" / name).values())
    pairs, firsts = Counter(zip(model, model[1:])), Counter(model)
    key, rng = cotta.read_key("5564", HERE), random.Random(seed)

    def score(k):
        text = "".join(cotta.cipher_text(decode(r, k)) for r in RECORDS)
        return sum(math.log((pairs[p] + .1) / (firsts[p[0]] + 2.6)) for p in zip(text, text[1:])) / len(text)

    signs = [s for s, v in key.items() if v.isalpha() and len(v) == 1]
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
    print(" ".join(words()))
    if args.control:
        print("Letter pairs of other Sforza letters: key %.2f a letter, best of 200 shuffled keys %.2f" % control())
    if args.write:
        OUT.write_text(table(), encoding="utf8", newline="\n")
    elif OUT.read_text(encoding="utf8") != table():
        raise ValueError("Saved table differs")


if __name__ == "__main__":
    main()
