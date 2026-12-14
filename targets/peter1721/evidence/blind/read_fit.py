#!/usr/bin/env python3
"""Render the frozen statistical key against the frozen image transcription."""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    alphabet = (HERE / "model-alphabet.txt").read_text(encoding="utf-8").strip()
    with (HERE / "refits.tsv").open(encoding="utf-8") as source:
        _, symbols = next(source).strip().split("\t")
        fits = list(csv.DictReader(source, delimiter="\t"))
    actual = fits[0]
    key = {symbol: alphabet[int(index)] for symbol, index in zip(
        symbols, actual["key"].split(",")
    )}
    observed = float(actual["score"])
    null_scores = [float(row["score"]) for row in fits[1:]]
    print(f"Observed: {observed:.8f}")
    print(f"Controls: {len(null_scores)}")
    print(f"Best control: {max(null_scores):.8f}")
    print(f"Empirical upper-tail p: {(1 + sum(x >= observed for x in null_scores)) / (1 + len(null_scores)):.3f}")
    print("Key:", "  ".join(f"{symbol}={letter}" for symbol, letter in key.items()))
    print((HERE / "cipher-frozen.txt").read_text().translate(str.maketrans(key)), end="")


if __name__ == "__main__":
    main()
