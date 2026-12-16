"""Compare the same image alignment to Heidelberg's wording as printed."""
import csv
from itertools import permutations
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
with (root / "frozen/parallel/parallel.tsv").open(encoding="utf-8") as source:
    rows = list(csv.DictReader(source, delimiter="\t"))
printed = "lieb haben und meiden ist ein bitter leiden".split()
assert len(printed) == len(rows)
pattern = re.compile(r"\{p([1-5])\}")

def decode(glyphs, order):
    return pattern.sub(lambda match: order[int(match[1]) - 1], glyphs)

def score(order, reference):
    return sum(decode(row["glyphs"], order) == word for row, word in zip(rows, reference))

orders = ["".join(order) for order in permutations("aeiou")]
for label, reference in [
    ("Heidelberg wording as printed", printed),
    ("With Innsbruck spellings ain and pitter", [row["aligned_witness"] for row in rows]),
]:
    ordinal = score("aeiou", reference)
    alternate = max(score(order, reference) for order in orders if order != "aeiou")
    points = score("iaeou", reference)
    print(f"{label}: ordinal {ordinal}/8, best alternate {alternate}/8, points {points}/8.")
