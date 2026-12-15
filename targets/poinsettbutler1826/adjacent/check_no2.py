"""Replay the frozen No. 2 local gloss comparison under a fixed historical table."""
from argparse import ArgumentParser
import csv
from pathlib import Path
from random import Random
import re
import sys

here = Path(__file__).resolve().parent
parser = ArgumentParser(description=__doc__)
parser.add_argument("key", type=Path)
args = parser.parse_args()


def raw_letters(value):
    return re.sub(r"[^a-z]", "", value.lower())


def fold(value):
    letters = raw_letters(value)
    return letters.translate(str.maketrans("jv", "iu"))


with args.key.open(newline="", encoding="utf-8") as file:
    key = {row["code_number"]: row["reading"].strip()
           for row in csv.DictReader(file) if row["reading"].strip() not in {"", "?", "—"}}
with (here / "no2-groups.tsv").open(newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file, delimiter="\t"))
assert len(rows) == 10
assert sum(len(record["groups"].split()) for record in rows) == 39


def normalized_unit(record, table):
    values = []
    for token in record["groups"].split():
        number = token.removesuffix("o")
        base = table.get(number)
        if base is None:
            values.append("?")
            continue
        # A full-table cell containing an alphabet pair denotes one letter.
        if raw_letters(base) in {"ij", "uv"}:
            base = raw_letters(base)[0]
        values.append(fold(base) + ("s" if token.endswith("o") else ""))
    return "".join(values)


def test(table):
    return sum(normalized_unit(row, table) == fold(row["clerk"]) for row in rows)


writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(("unit", "groups", "literal_table_values", "normalized_key", "interline", "match"))
for row in rows:
    values = [key.get(group.removesuffix("o"), "?") + ("{s}" if group.endswith("o") else "")
              for group in row["groups"].split()]
    norm = normalized_unit(row, key)
    writer.writerow((row["unit"], row["groups"], " | ".join(values), norm, row["clerk"], norm == fold(row["clerk"])))
seed = Random(20261212)
numbers = sorted(key, key=int)
values = [key[n] for n in numbers]
controls = []
for _ in range(99):
    seed.shuffle(values)
    controls.append(test(dict(zip(numbers, values))))
observed = test(key)
result = "pass" if observed >= 8 and observed > max(controls) else "miss"
print(f"{observed}/10 normalized exact units; best of 99 shuffles {max(controls)}/10; {result}", file=sys.stderr)
