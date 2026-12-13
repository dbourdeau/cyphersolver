#!/usr/bin/env python3
"""Replay the width-15 order and trace the Warsaw manuscript cells."""
import csv
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {
    "key": "key.json",
    "transcription": "ciphertext.txt; positions from evidence/manuscript-groups.tsv",
    "reading": "evidence/spans.tsv; editorial cipher spans",
}


def rows(name):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def text(name):
    return (HERE / name).read_text(encoding="utf-8").strip()


def grouped_rows(name):
    return [line.upper().split() for line in text(name).splitlines()]


@lru_cache(maxsize=1)
def verified():
    key = json.loads(text("key.json"))
    order = key["wire_block_for_each_plain_column_zero_based"]
    assert key["width"] == len(order) == 15
    assert sorted(order) == list(range(15))
    groups = grouped_rows("evidence/cold-rows.txt")
    assert groups == grouped_rows("evidence/first-rows.txt")
    assert [len(row) for row in groups] == [4, 5, 5, 5, 5, 5, 2]
    wire = text(key["input"])
    assert len(wire) == 155 and len(set(wire)) == 26
    coordinates = []
    ledger = []
    for row_number, row in enumerate(groups, 1):
        for group_number, group in enumerate(row, 1):
            assert len(group) == 5
            start = len(coordinates) + 1
            ledger.append(("133", str(row_number), str(group_number), str(len(ledger) + 1),
                           str(start), str(start + 4), group))
            coordinates.extend((str(row_number), str(group_number), str(pitch)) for pitch in range(1, 6))
    assert ledger == [tuple(row.values()) for row in rows("evidence/manuscript-groups.tsv")]
    assert "".join(group[-1] for group in ledger) == wire

    slots = sorted(range(len(wire)), key=lambda i: (order[i % len(order)], i))
    trace = sorted(zip(slots, range(len(wire))))
    projection = "".join(wire[source] for _, source in trace)
    assert projection == text("decryption.txt")
    assert "".join(projection[slot] for slot in slots) == wire
    assert [(str(slot + 1), str(source + 1), wire[source], *coordinates[source])
            for slot, source in trace] == [
        tuple(row.values()) for row in rows("evidence/position-trace.tsv")
    ]
    selected = text("evidence/selected-fit.tsv").split("\t")
    assert selected == [key["fit_label"], "0", "15", "1.64226", ",".join(map(str, order)), projection]
    assert selected == next(row for row in table("short") if row[1:3] == ["0", "15"])
    assert selected == next(row for row in table("shortlist") if row[1] == "0")

    spans = rows("evidence/spans.tsv")
    end = 0
    for span in spans:
        assert int(span["start"]) == end + 1
        end = int(span["end"])
        assert span["literal"] == projection[int(span["start"]) - 1:end]
    assert end == len(projection)
    assert Counter(row["status"] for row in spans) == {
        "exact": 18, "open": 1, "restored": 1, "marker": 10, "marker-restored": 1,
    }
    assert projection[124:143] == "NOMERDVASEMQCHETYRE"
    return spans, [source + 1 for _, source in trace]


def table(name):
    return [line.split("\t") for line in text(f"recovery/{name}.tsv").splitlines()]


def words():
    spans, sources = verified()
    for span in spans:
        if span["status"].startswith("marker"):
            continue
        start, end = int(span["start"]) - 1, int(span["end"])
        yield span, sources[start:end]


def mechanical():
    for span, sources in words():
        cells = [(str(source), letter) for source, letter in zip(sources, span["literal"])]
        yield span["start"], [cells]


def reading():
    result = {}
    for span, _ in words():
        literal = span["literal"]
        value = {
            "exact": literal,
            "restored": f"[{span['restored_latin']}]",
            "open": "#" * len(literal),
        }[span["status"]]
        result[span["start"]] = value
    return result


def main():
    verified()
    raw = [row for row in table("short") if row[1] == "0"]
    direct = max(raw, key=lambda row: float(row[3]))
    width_control = next(row for row in table("short") if row[1:3] == ["1", "15"])
    controls = [row for row in table("shortlist") if row[1] != "0"]
    assert {int(row[2]) for row in raw} == set(range(11, 31))
    assert {int(row[1]) for row in controls} == set(range(1, 40))
    assert (direct[2], direct[3], width_control[3]) == ("15", "1.64226", "0.107528")
    assert max(float(row[3]) for row in controls) == 0.201282
    print("Two image transcriptions, 31 groups, 155 letters and every source coordinate agree.")
    print("The width-15 permutation reproduces the projection and its inverse, including serial 274.")
    print("Editorial spans: 18 direct, one restored, one open. Eleven punctuation markers are separate.")
    print("Width-15 real 1.64226; highest of 39 selected-width shuffled refits 0.201282.")


if __name__ == "__main__":
    main()
