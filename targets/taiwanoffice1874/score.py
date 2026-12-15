#!/usr/bin/env python3
"""Compare frozen August and September tables to the observed dispatch groups."""
import csv
import random
import sys
from pathlib import Path
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent))
from decoder import ROOT, coordinate, load, rows

NORMALIZED = {
    "ヿ": "コト", "大久保辨理大臣": "辨理大臣",
    "臺": "台", "濱": "浜", "國": "国", "來": "来",
}


def canon(value):
    for source, target in NORMALIZED.items():
        value = value.replace(source, target)
    return "".join(value.split())


def grade(prediction, expected):
    if not prediction:
        return "unmapped"
    if "".join(prediction.split()) == "".join(expected.split()):
        return "exact"
    if canon(prediction) == canon(expected):
        return "equivalent"
    return "different"


def shuffle(table, rng):
    strata = defaultdict(list)
    for code, value in table.items():
        strata[code[0].isdigit()].append((code, value))
    shuffled = {}
    for cells in strata.values():
        codes, values = zip(*sorted(cells))
        values = list(values)
        rng.shuffle(values)
        shuffled.update(zip(codes, values))
    return shuffled


def matching(table, positions):
    return sum(grade(table.get(group, ""), gloss) in ("exact", "equivalent")
               for group, gloss in positions)


def test(era, data, table):
    rng = random.Random(18740910)
    for wire, positions in data.items():
        grades = [grade(table.get(group, ""), gloss) for group, gloss in positions]
        exact = grades.count("exact")
        extra = grades.count("equivalent")
        print(f"{era:10s} {wire:15s} {exact:2d}/{len(positions):2d} exact; "
              f"{exact + extra:2d}/{len(positions):2d} with declared equivalences; "
              f"{grades.count('unmapped'):2d} unmapped")
    others = [position for wire in ("19", "12", "39") for position in data[wire]]
    matched = matching(table, others)
    controls = [matching(shuffle(table, rng), others) for _ in range(1000)]
    maximum = max(controls)
    passed = 10 * matched >= 9 * len(others) and matched > maximum
    print(f"{era:10s} November excluding 35: {matched}/{len(others)}; "
          f"shuffled maximum {maximum}/1000 trials; {'PASS' if passed else 'MISS'}")


def main():
    tables, letters = load()
    data = defaultdict(list)
    for row in rows(ROOT / "witnesses/aug20-no156.tsv"):
        data["156"].append((row["group_normalized"], row["clerk_gloss"]))
    for row in rows(ROOT / "witnesses/november.tsv"):
        if row["kind"] == "code":
            data[row["wire"]].append((coordinate(row["written"], letters), row["gloss"]))

    with (ROOT / "comparison.tsv").open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(["era", "wire", "code_position", "group", "gloss", "prediction", "assessment"])
        for era in ("april", "august", "september"):
            table = tables[era]
            for wire, positions in data.items():
                for i, (group, gloss) in enumerate(positions, start=1):
                    predicted = table.get(group, "")
                    writer.writerow([era, wire, i, group, gloss, predicted, grade(predicted, gloss)])
            test(era, data, table)
    overlap = [(group, value, tables["august"].get(group)) for group, value in tables["april"].items()]
    print(f"April and August numerical cells: {sum(a == b for _, a, b in overlap)}/{len(overlap)} exact")
    for group, reference, observed in overlap:
        if reference != observed:
            print(group, reference, observed)


if __name__ == "__main__":
    main()
