#!/usr/bin/env python3
import argparse
import csv
import random
from pathlib import Path


HERE = Path(__file__).resolve().parent
FROZEN = HERE.parent / "frozen" / "first"
CRIB_TOKENS = {"ne9e", "2f", "u2p29ef", "2pbe9u83", "be95e"}


def rows(name):
    with (FROZEN / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


parser = argparse.ArgumentParser()
parser.add_argument("--exclude-crib-tokens", action="store_true")
args = parser.parse_args()
words = set((HERE / "rodriguez-lexicon.txt").read_text(encoding="utf-8").splitlines())
key = {row["glyph"]: row["plain"] for row in rows("KEY_v1.tsv")}
windows = []
for row in rows("literal.tsv"):
    if row["row"] in {"3", "4"}:
        continue
    for token in row["reading"].split():
        token = token.strip(".,—-:;")
        if args.exclude_crib_tokens and token in CRIB_TOKENS:
            continue
        if len(token) >= 4 and set(token) <= key.keys():
            windows.append((row["row"], token))


def run(mapping):
    return [(row, token, "".join(mapping[c] for c in token))
            for row, token in windows]


print("row\tcipher\tliteral\tcorpus_word")
checks = run(key)
for row, token, plain in checks:
    print(row, token, plain, "yes" if plain in words else "no", sep="\t")

observed = {plain for _, _, plain in checks if plain in words}
rng = random.Random(152)
labels = list(key)
values = list(key.values())
null_scores = []
for _ in range(9999):
    rng.shuffle(values)
    mapping = dict(zip(labels, values))
    null_scores.append(len({plain for _, _, plain in run(mapping) if plain in words}))
print(f"Scorable windows: {len(windows)}. Distinct matched words: {len(observed)}.")
print(f"Matched words: {', '.join(sorted(observed)) or 'none'}.")
print(f"Null best {max(null_scores)}. Ties or better: "
      f"{sum(s >= len(observed) for s in null_scores)}/{len(null_scores)}.")
