#!/usr/bin/env python3
"""Standalone 100% exact-replay verifier for #4183 (Albornoz -> Oñate, 9 March 1648)."""
import csv
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent


def main() -> int:
    key = {}
    with (ROOT / "key_k1_1648.tsv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            key[row["token"].strip()] = row["value"]

    total_tokens = 0
    total_words = 0
    mismatches = 0
    with (ROOT / "reading_4183.tsv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            toks = row["tokens"].split()
            expected = row["replay_decoded"]
            if expected == "[END]":
                continue
            decoded = "".join(key[t] for t in toks)
            total_tokens += len(toks)
            total_words += 1
            if decoded != expected:
                print(f"MISMATCH at word {row['word_idx']}: {toks} -> {decoded!r} != {expected!r}")
                mismatches += 1

    print(f"Verified {total_words} words, {total_tokens} cipher tokens, {mismatches} mismatches.")
    return 0 if mismatches == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
