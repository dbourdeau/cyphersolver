"""Reconcile the two Newcastle inventories and replay the published semaphore values."""

from collections import defaultdict
import csv
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
BEARINGS = {name: idx for idx, name in enumerate("N NE E SE S SW W NW".split())}
SOFT_BREAKS = {(3, 2), (4, 4)}

DIVIDED = False
POLYPHONY = {}
SOURCES = {"transcription": "transcription.tsv", "key": "semaphore.tsv", "reading": "reading.md"}


def tsv(path):
    with (HERE / path).open(encoding="utf-8") as file:
        yield from csv.DictReader(file, delimiter="\t")


def pair(label):
    parts = label.split("+")
    if len(parts) == 1:
        parts.append("S")
    return tuple(sorted(parts, key=BEARINGS.__getitem__))


def flag_values():
    standard = {pair(row["directions"]): row["letter"] for row in tsv("semaphore.tsv")}
    cold = {pair(row["spokes"]): row["letter"] for row in tsv("frozen/cold-semaphore.tsv")}
    if len(standard) != 26 or standard != cold:
        raise ValueError("The two references must give the same full semaphore alphabet")
    return standard


def reconcile():
    cold = defaultdict(list)
    for sample in tsv("frozen/cold-signs.tsv"):
        cold[int(sample["line"])].append(sample)
    first = list(tsv("frozen/primary-signs.tsv"))
    if list(cold) != list(range(1, len(first) + 1)):
        raise ValueError("Unexpected physical line breaks")
    rows = []
    for line, sample in enumerate(first, 1):
        signs = sample["position_pairs"].split()
        wide, geometry = set(), []
        for sign in signs:
            if sign == "|":
                wide.add(len(geometry) + 1)
            else:
                geometry.append(pair(sign))
        if geometry != [pair(row["sign"]) for row in cold[line]]:
            raise ValueError(f"Readers disagree on the arms in line {line}")
        for column, bearing in enumerate(geometry, 1):
            gap = "wide" if column in wide else "probable" if (line, column) in SOFT_BREAKS else ""
            mark = "dot after" if line == 6 else ""
            rows.append((line, column, "+".join(bearing), gap, mark))
    return rows


def literal():
    key = flag_values()
    display = defaultdict(list)
    for row in tsv("transcription.tsv"):
        line = int(row["line"])
        if row["space_before"]:
            display[line].append(" ")
        display[line].append(key[pair(row["arms"])])
        if row["mark_after"]:
            display[line].append(".")
    out = {line: "".join(chars) for line, chars in display.items()}
    out[3] = "“" + out[3]
    out[4] += "”"
    return out


def mechanical():
    key = flag_values()
    lines = defaultdict(list)
    for row in tsv("transcription.tsv"):
        lines[int(row["line"])].append((row["arms"], key[pair(row["arms"])]))
    yield "card", list(lines.values())


def reading():
    source = (HERE / "reading.md").read_text(encoding="utf-8")
    return {"card": source.split("## Reading\n", 1)[1].strip()}


def main():
    if "--transcription" in sys.argv:
        writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
        writer.writerow(("line", "position", "arms", "space_before", "mark_after"))
        writer.writerows(reconcile())
    else:
        print("\n".join(literal().values()))


if __name__ == "__main__":
    main()
