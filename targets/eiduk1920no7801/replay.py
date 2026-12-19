#!/usr/bin/env python3
"""Reconstruct the hypothetical wire and trace every projected cell."""
import csv
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {
    "key": "key.json",
    "transcription": "ciphertext.txt; five modeled cells traced in evidence/position-trace.tsv",
    "reading": "evidence/frozen-spans.tsv and evidence/replay-restorations.tsv",
}


def text(name):
    return (HERE / name).read_text(encoding="utf-8").strip()


def tsv(name):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def project(wire, ranks):
    width = len(ranks)
    slots = sorted(range(len(wire)), key=lambda slot: (ranks[slot % width], slot))
    wires = [0] * len(wire)
    for source, slot in enumerate(slots):
        wires[slot] = source
    projection = "".join(wire[source] for source in wires)
    assert "".join(projection[slot] for slot in slots) == wire
    return projection, wires


def ink_entries():
    cold = [line.split() for line in text("evidence/cold-rows.txt").splitlines()]
    first = [row["groups"].split() for row in tsv("evidence/first-rows.tsv")]
    assert cold == first
    assert [len(line) for line in cold] == [4, *([5] * 20), 2]
    groups, entries = [], []
    for row, line in enumerate(cold, 1):
        page, physical_row = (132, row) if row <= 17 else (133, row - 17)
        for group, letters in enumerate(line, 1):
            beginning = len(entries) + 1
            groups.append((str(len(groups) + 1), str(page), str(page + 700),
                           str(physical_row), str(group), str(beginning),
                           str(beginning + len(letters) - 1), letters))
            entries.extend((str(len(entries) + 1), letter, str(page), str(physical_row), str(group), str(pitch))
                           for pitch, letter in enumerate(letters, 1))
    assert [len(row[-1]) for row in groups] == [5] * 105 + [1]
    assert groups == [tuple(row.values()) for row in tsv("evidence/manuscript-groups.tsv")]
    return entries


@lru_cache(maxsize=1)
def verified():
    key = json.loads(text("key.json"))
    ranks = key["wire_block_for_each_plain_column_zero_based"]
    assert key["width"] == len(ranks) == 26 and sorted(ranks) == list(range(26))
    assert key["fit_label"] == "6702ink"
    layout = key["layout"]
    offset, inserted = layout["hypothetical_insertion_after_observed_position"], layout["inserted_positions"]
    assert (offset, inserted) == (260, 5)
    ink = ink_entries()
    wire = text(key["input"])
    assert wire == "".join(row[1] for row in ink)
    assert len(wire) == layout["observed_positions"] == 526
    assert len(set(wire)) == 26 and wire[255:265] == "XYOEEKAEXT"
    entries = ink[:offset] + [("", "?", "", "", "", "")] * inserted + ink[offset:]
    assert len(entries) == layout["modeled_positions"] == 531
    projection, sources = project("".join(record[1] for record in entries), ranks)
    assert projection == text("decryption.txt")
    fit = text("evidence/selected-fit.tsv").split("\t")
    assert fit == [key["fit_label"], "0", "26", "0.978349", ",".join(map(str, ranks)), projection, "260"]
    assert [i for i, symbol in enumerate(projection, 1) if symbol == "?"] == [408, 434, 460, 486, 512]
    assert [(str(i), str(source + 1), *entries[source]) for i, source in enumerate(sources, 1)] == [
        tuple(row.values()) for row in tsv("evidence/position-trace.tsv")
    ]
    return wire, projection, [entries[source][0] for source in sources], ranks


def spans():
    _, projection, _, _ = verified()
    editorial = {row["start"]: row for row in tsv("evidence/replay-restorations.tsv")}
    end = 0
    for row in tsv("evidence/frozen-spans.tsv"):
        assert int(row["start"]) == end + 1
        end = int(row["end"])
        assert row["literal"] == projection[int(row["start"]) - 1:end]
        if row["status"] == "marker":
            continue
        draft = editorial.pop(row["start"], None)
        if draft:
            assert draft["literal"] == row["literal"]
        if draft and draft["latin"]:
            assert row["status"] in ("repair", "uncertain")
            yield row, "restored", f"[{draft['latin']}]"
        elif row["status"] == "visible" and draft is None:
            yield row, "exact", row["literal"]
        else:
            assert draft or row["status"] != "repair"
            yield row, "open", "#" * len(row["literal"])
    assert end == len(projection) and not editorial


def mechanical():
    _, _, trace, _ = verified()
    for span, _, _ in spans():
        start, end = int(span["start"]) - 1, int(span["end"])
        cells = [
            (position or f"pad-{i}", None if letter == "?" else letter)
            for i, (position, letter) in enumerate(zip(trace[start:end], span["literal"]), start + 1)
        ]
        yield span["start"], [cells]


def reading():
    return {span["start"]: edited for span, _, edited in spans()}


def main():
    _, projection, _, _ = verified()
    count = Counter(status for _, status, _ in spans())
    assert count == {"exact": 58, "restored": 15, "open": 10}
    offsets = [row.split("\t") for row in text("recovery/offset6702.tsv").splitlines()]
    assert len(offsets) == 527
    assert offsets[0][1] == "258"
    assert next(row[1] for row in offsets if int(row[1]) % 5 == 0) == "260"
    assert next(row[2] for row in offsets if row[1] == "260") == projection
    assert sum(len(set(cell)) == 1 for cell in zip(*(row[2] for row in offsets[:5]))) == 523
    print("Two independent ink readings agree on 526 letters; 531-cell projection and trace reproduce.")
    print("Five layout masks; group boundary 260 leads among boundaries and offset 258 leads overall.")
    print("Top five fixed-rank offsets share 523/531 projected cells.")
    print("Adapter spans: 58 direct, 15 restored and 10 open, with 26 punctuation markers excluded.")


if __name__ == "__main__":
    main()
