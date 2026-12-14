#!/usr/bin/env python3
"""Compare image transcripts and apply the saved training keys to the cold variants."""
import csv
import json
import random
import string
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parent
HISTORICAL = ROOT / "verification"
archive = run_path(str(HISTORICAL / "key_test.py"))
ours = json.loads((ROOT / "evidence/first-input.json").read_text(encoding="utf-8"))


def key_from_swaps(swaps):
    key = {}
    for first, second in swaps.split():
        key.update({first: second, second: first})
    return key


def main():
    with (ROOT / "evidence/cold/cipher.tsv").open(encoding="utf-8") as stream:
        cold = {
            f"{row['id']}-{row['part'].lower()}": "".join(row["cipher"].lower().split())
            for row in csv.DictReader(stream, delimiter="\t")
        }
    for label, base in ours.items():
        if len(base) != len(cold[label]):
            raise ValueError(f"Unequal run lengths at {label}")
        agreement = sum(a == b for a, b in zip(base, cold[label]))
        print(f"{label}\t{agreement}/{len(base)} cipher letters agree")

    old = json.loads((HISTORICAL / "results.json").read_text(encoding="utf-8"))
    k499 = key_from_swaps(old["training12"]["key_pairs"])
    k286 = key_from_swaps(old["training16"]["key_pairs"])
    decode, lcs = archive["decode"], archive["lcs"]
    p499c = old["training12"]["plain"]
    p286a = old["training16"]["clear_suffix"]
    for label, runs in (("recorded input", ours), ("cold variants", cold)):
        train499 = sum(a == b for a, b in zip(decode(k499, runs["499-c"][1:]), p499c))
        train286 = sum(a == b for a, b in zip(decode(k286, runs["286-a"][25:]), p286a))
        held499 = sum(
            lcs(decode(k499, runs[part]), row["clear_copy"])
            for part, row in zip(("499-a", "499-b"), old["training12"]["held_out"])
        )
        held286 = lcs(decode(k286, runs["286-a"][1:17]), old["training16"]["held_out"]["clear"])
        print(f"{label}\t499 train {train499}/44\t499 held apart {held499}/66"
              f"\t286 train {train286}/24\t286 held apart {held286}/16")

    with (ROOT / "evidence/cold/cold-key.tsv").open(encoding="utf-8") as stream:
        cold_499 = {row["cipher"]: row["plain"] for row in csv.DictReader(stream, delimiter="\t")}
    assert cold_499 == key_from_swaps(old["training12"]["full_table"])

    def score_499(key):
        passages = old["training12"]["held_out"]
        return sum(lcs(decode(key, cold[part]), row["clear_copy"])
                   for part, row in zip(("499-a", "499-b"), passages))

    rng = random.Random(191305)
    shuffled_scores = []
    for _ in range(2000):
        letters = list(string.ascii_lowercase)
        rng.shuffle(letters)
        swaps = " ".join(a + b for a, b in zip(letters[::2], letters[1::2]))
        shuffled_scores.append(score_499(key_from_swaps(swaps)))
    print(f"Cold 499 extended key\t{score_499(cold_499)}/66\tbest shuffled {max(shuffled_scores)}")

    with (ROOT / "evidence/cold/clear.tsv").open(encoding="utf-8") as stream:
        cold_clear_286 = next(row["clear"] for row in csv.DictReader(stream, delimiter="\t")
                              if row["id"] == "286")
    cold_suffix = archive["norm"](cold_clear_286)[25:]
    cold_286 = archive["fit_reciprocal"](cold["286-a"][25:], cold_suffix)
    print(f"286 suffix pairs in common\t{archive['paired']({a: b for a, b in cold_286.items() if k286.get(a) == b})}")
    print(f"286 cold suffix fit\t{archive['paired'](cold_286)}")


if __name__ == "__main__":
    main()
