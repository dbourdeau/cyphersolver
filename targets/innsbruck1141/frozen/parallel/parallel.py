import csv
from itertools import permutations
from pathlib import Path
import re

with Path(__file__).with_name("parallel.tsv").open() as source:
    rows = tuple(csv.DictReader(source, delimiter="\t"))

vowels = "aeiou"
stroke = re.compile(r"\{p([1-5])\}")

def decode(glyphs, order):
    return stroke.sub(lambda match: order[int(match[1]) - 1], glyphs)

def score(order):
    return sum(decode(row["glyphs"], order) == row["aligned_witness"] for row in rows)

for row in rows:
    result = decode(row["glyphs"], vowels)
    print(row["row"], row["slot"], row["glyphs"], result, row["aligned_witness"],
          "exact" if result == row["aligned_witness"] else "gap", sep="\t")

alternate = max(score("".join(order)) for order in permutations(vowels)
                if "".join(order) != vowels)
print(f"Ordinal {score(vowels)}/{len(rows)}. Best other order {alternate}/{len(rows)}.")
print(f"Historical points order iaeou {score('iaeou')}/{len(rows)}.")
print(f"Corroboration threshold met: {score(vowels) >= 6 and score(vowels) > alternate}.")
