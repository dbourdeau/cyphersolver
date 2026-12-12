"""Replay the exploratory frequency sweep for the seven Pope–Ferguson groups.

Run with Python, NumPy, the 1888 Slater rank index (number and word in the
first two TSV columns), and the word counts from norvig.com/ngrams/count_1w.txt.
The index is obtained from the Internet Archive scan telegraphiccodet00slatuoft
and its OCR. Numbered entries absent from the OCR get zero weight unless
added below from the printed pages. The sweep scores words individually.
"""
import argparse
import csv
import random
import re
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 25_000
PRINTED = {
    3353: "Calculated", 8512: "Exorciser", 12423: "Jar", 12424: "Jargon",
    12454: "Jerking", 12462: "Jesuit", 12557: "Jumble", 12558: "Jumbled", 12559: "Jumbling",
}


def canon(word):
    return re.sub("[^a-z]", "", word.lower())


def main(index, counts):
    with index.open(encoding="utf-8") as source:
        book = {int(n): word for n, word, *_ in csv.reader(source, delimiter="\t") if n.isdigit()} | PRINTED
    with counts.open(encoding="utf-8") as source:
        rank = {word: i for i, (word, _) in enumerate(csv.reader(source, delimiter="\t"), 1) if i <= 20_000}
    weights = np.zeros(N, dtype=np.int16)
    for n, word in book.items():
        r = rank.get(canon(word), 20_001)
        weights[n - 1] = (r <= 20_000) + (r <= 3_000) + (r <= 300)
    with (HERE / "key.tsv").open(encoding="utf-8") as source:
        rows = list(csv.DictReader((line for line in source if not line.startswith("#")), delimiter="\t"))
    codes = [int(row["code_number"]) for row in rows if row["read"] != "doubtful"]
    offsets = np.arange(N)
    scores = weights[(np.asarray(codes)[:, None] - offsets - 1) % N].sum(axis=0)
    best = np.flatnonzero(scores == scores.max())
    target = -970 % N
    print(f"Groups scored: {len(codes)}. Offsets checked: {N}. Top scores: {[(int(k), int(scores[k])) for k in best]}.")
    print(f"Rank of -970: {1 + sum(scores > scores[target])}. Score: {scores[target]}.")
    randomizer = random.Random(1891)
    control_count = 499
    match = 0
    for _ in range(control_count):
        sample = randomizer.sample(range(1, N + 1), len(codes))
        random_scores = weights[(np.asarray(sample)[:, None] - offsets - 1) % N].sum(axis=0)
        match += int(random_scores.max() >= scores[target])
    print(f"Random controls reaching the observed score: {match}/{control_count}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", type=Path)
    parser.add_argument("counts", type=Path)
    args = parser.parse_args()
    main(args.index, args.counts)
