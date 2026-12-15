"""Print the full choices and check the proposed selection for each group."""
import csv
import itertools
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = HERE.parents[1] / "targets/figaro1887polyphone/key.tsv"


def read(path):
    with path.open(encoding="utf8") as handle:
        yield from csv.DictReader(handle, delimiter="\t")


table = {r["token"].split("/")[-1]: r["value"].split("/") for r in read(KEY)}
count = extra = 0
for row in read(HERE / "witnesses.tsv"):
    for group, word in zip(row["cipher"].split(), row["selection"].split(), strict=True):
        choices = [table[digit] for digit in reversed(group)]
        for digit, letter, values in zip(reversed(group), word, choices, strict=True):
            if letter not in values:
                if (group, digit, letter) != ("3162", "3", "x") or "x" in values:
                    raise ValueError((row["id"], group, word, letter, values))
                extra += 1
                print("Reinhard variant needed for 3162, X at digit 3")
        print(row["id"], group, " ".join("/".join(c) for c in choices), word, sep="\t")
        count += 1
print(count, "groups checked,", extra, "need the variant")
names = list(itertools.product(*(table[d] for d in "62761"[::-1])))
print(len(names), "possible strings for 62761")
