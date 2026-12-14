"""Rebuild the conditional wire, apply and invert the fixed order, and audit the ledgers."""

import argparse
from collections import Counter
import csv
from functools import lru_cache
from io import StringIO
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
EVIDENCE = HERE / "evidence"
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "source-cells.txt",
           "reading": "evidence/word-alignment.tsv"}
ANCHORS = ("ZAKAZAL", "MOLOTILOK", "PIATQSOT", "DOSTAVKA", "DEKABRIA", "VYSYLAEM", "BERLIN")
LETTERS = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "абцдефгхийклмнопьрстувшхыз"))
LETTERS.update(J="ж", W="{W}", X="{X}")
DIGRAPHS = {"SHCH": "щ", "SH": "ш", "CH": "ч", "IA": "я"}


def rows(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def stream(path):
    return "".join(path.read_text(encoding="utf-8").split())


def transliterate(text):
    result = []
    position = 0
    while position < len(text):
        for key, value in DIGRAPHS.items():
            if text.startswith(key, position):
                result.append(value)
                position += len(key)
                break
        else:
            result.append(LETTERS.get(text[position], text[position]))
            position += 1
    return "".join(result)


def as_tsv(columns, records):
    out = StringIO()
    writer = csv.writer(out, delimiter="\t", lineterminator="\n")
    writer.writerow(columns)
    writer.writerows(records)
    return out.getvalue()


def wire_to_plain(length, order):
    width = len(order)
    return [i for column in sorted(range(width), key=order.__getitem__)
            for i in range(column, length, width)]


def decipher(wire, order):
    output = [""] * len(wire)
    for position, glyph in zip(wire_to_plain(len(wire), order), wire):
        output[position] = glyph
    return "".join(output)


def inverse(plain, order):
    return "".join(plain[i] for i in wire_to_plain(len(plain), order))


def source_map():
    source = rows(EVIDENCE / "source-map.tsv")
    earlier = stream(EVIDENCE / "ink-first.txt")
    revised = stream(HERE / "source-cells.txt")
    assert len(source) == 775 and len(earlier) == len(revised) == 768
    groups = rows(EVIDENCE / "groups-first.tsv")
    assert "".join(r["literal"] for r in groups) == earlier
    assert [int(c["ink_position"]) for c in source if c["ink_position"]] == list(range(1, 769))
    for number, cell in enumerate(source, 1):
        assert int(cell["grid_position"]) == number
        ink_position = cell["ink_position"]
        mark = cell["image_mark"]
        cell["rechecked"] = "?" if mark in (".", "~") else mark
        cell["first"] = earlier[int(ink_position) - 1] if ink_position else "?"
    assert "".join(c["rechecked"] for c in source if c["ink_position"]) == revised
    assert "".join(c["rechecked"] for c in source) == stream(EVIDENCE / "space-grid.txt")
    assert sum(c["kind"] == "typed dot" for c in source) == 5
    assert sum(not c["ink_position"] for c in source) == 7
    return source


def trial(source, *, keep, drop):
    """Pick one of two similar pairs and omit one pitch of the six-letter field."""
    removed_pair = {"later": {6, 7}, "earlier": {8, 9}}[keep]
    trial_cells = []
    for cell in source:
        row, field, pitch = (int(cell[name]) for name in ("body_row", "field", "field_pitch"))
        if row == 4 and field == 1 and pitch == drop + 1:
            assert cell["first"] == "YTEDSQ"[drop]
            continue
        if row == 7 and field in removed_pair:
            continue
        trial_cells.append(cell)
    assert len(trial_cells) == 764
    return trial_cells


@lru_cache(maxsize=1)
def verified():
    key = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    order = key["wire_block_for_each_plain_column_zero_based"]
    assert key["width"] == len(order) == 26 and sorted(order) == list(range(26))
    source = source_map()
    cells = trial(source, keep="later", drop=0)
    first_wire = "".join(c["first"] for c in cells)
    new_wire = "".join(c["rechecked"] for c in cells)
    assert first_wire == stream(EVIDENCE / "fitted-wire.txt")
    assert len(first_wire) == len(new_wire) == 764 and first_wire.count("?") == new_wire.count("?") == 30
    first = decipher(first_wire, order)
    update = decipher(new_wire, order)
    assert first == stream(HERE / "decryption.txt")
    assert update == stream(HERE / "decryption-rechecked.txt")
    assert inverse(first, order) == first_wire and inverse(update, order) == new_wire
    positions = wire_to_plain(len(cells), order)
    plain_to_wire = [i for i, _ in sorted(enumerate(positions), key=lambda row: row[1])]
    slots = rows(EVIDENCE / "word-alignment.tsv")
    cursor = 1
    revised_spans = []
    for slot in slots:
        a, b = int(slot["first"]), int(slot["last"])
        assert a == cursor and first[a - 1:b] == slot["projection"]
        changed = update[a - 1:b] != slot["projection"]
        assert not changed or slot["status"] != "strict"
        revised_spans.append(update[a - 1:b])
        cursor = b + 1
    assert cursor == 765
    assert Counter(r["status"] for r in slots if r["scope"] == "message") == {
        "strict": 42, "restored": 53, "hole": 9
    }
    exact_first = [r["word"] for r in slots if r["scope"] == "message"
                   and transliterate(r["projection"]) == r["russian"].lower()]
    exact_rechecked = [r["word"] for r, span in zip(slots, revised_spans) if r["scope"] == "message"
                       and transliterate(span) == r["russian"].lower()]
    assert exact_first == [r["word"] for r in slots if r["scope"] == "message" and r["status"] == "strict"]
    assert len(exact_first) == 42 and len(exact_rechecked) == 43
    assert set(exact_rechecked) - set(exact_first) == {"74"}
    return order, source, cells, first, update, plain_to_wire, slots, revised_spans


def mechanical():
    _, _, _, _, _, plain_to_wire, slots, revised_spans = verified()
    groups = []
    for row, span in zip(slots, revised_spans):
        if row["scope"] == "message":
            start = int(row["first"]) - 1
            groups.append([(plain_to_wire[start + i] + 1, None if ch == "?" else ch)
                           for i, ch in enumerate(span)])
    return [("6758", groups)]


def reading():
    _, _, _, _, _, _, slots, _ = verified()
    return {"6758": " ".join(row["projection"] if row["status"] == "strict" else "#" * len(row["projection"])
                              for row in slots if row["scope"] == "message")}


def audit():
    order, source, cells, first, update, plain_to_wire, slots, revised_spans = verified()
    slot_changes = []
    for row, span in zip(slots, revised_spans):
        a, b = int(row["first"]), int(row["last"])
        if row["projection"] != span:
            wire_cells = [plain_to_wire[i] + 1 for i in range(a - 1, b) if first[i] != update[i]]
            slot_changes.append((str(a), str(b), row["projection"], span, row["russian"], row["status"],
                                 ",".join(map(str, wire_cells))))
    archived_changes = rows(EVIDENCE / "projected-changes.tsv")
    assert [tuple(r.values()) for r in archived_changes] == slot_changes
    changes = []
    positions = wire_to_plain(len(cells), order)
    for index, cell in enumerate(cells):
        if cell["first"] != cell["rechecked"]:
            changes.append((cell["ink_position"], cell["body_row"], cell["field"], cell["field_pitch"],
                            index + 1, positions[index] + 1, cell["first"], cell["rechecked"]))
    assert [int(c[0]) for c in changes] == [21, 36, 337, 442, 506, 552, 663, 686]
    assert sorted(int(c[5]) for c in changes) == [36, 155, 174, 214, 319, 461, 534, 670]
    omitted = [c for c in source if c not in cells]
    assert [int(c["ink_position"]) for c in omitted] == [136, *range(292, 302)]

    alt_records = []
    for keep in ("later", "earlier"):
        for drop in (0, 1, 5):
            variant = trial(source, keep=keep, drop=drop)
            wire = "".join(c["first"] for c in variant)
            projection = decipher(wire, order)
            assert inverse(projection, order) == wire
            matches = sum(phrase in projection for phrase in ANCHORS)
            assert matches == len(ANCHORS)
            differences = ",".join(str(i) for i, (a, b) in enumerate(zip(first, projection), 1) if a != b)
            alt_records.append((f"{keep}{drop}", len(wire), wire.count("?"), matches, differences or "none"))
    raw = stream(EVIDENCE / "ink-first.txt")
    raw_projection = decipher(raw, order)
    assert inverse(raw_projection, order) == raw and all(phrase not in raw_projection for phrase in ANCHORS)
    alt_records.append(("raw", len(raw), raw.count("?"), 0, "different length"))

    with (EVIDENCE / "stable-6758.tsv").open(newline="", encoding="utf-8") as handle:
        refits = sorted(csv.reader(handle, delimiter="\t"), key=lambda row: int(row[1]))
    assert [int(r[1]) for r in refits] == list(range(20))
    for label, number, width, score, trial_order, projection in refits:
        assert label == "6758later0" and width == "26" and len(projection) == len(first)
        refit_order = list(map(int, trial_order.split(",")))
        assert sorted(refit_order) == list(range(26))
        refit_wire = inverse(projection, refit_order)
        original_wire = stream(EVIDENCE / "fitted-wire.txt")
        assert Counter(refit_wire) == Counter(original_wire)
        assert [i for i, glyph in enumerate(refit_wire) if glyph == "?"] == [
            i for i, glyph in enumerate(original_wire) if glyph == "?"
        ]
    assert refits[0][4] == ",".join(map(str, order)) and refits[0][5] == first
    selected = float(refits[0][3])
    maximum = max(float(r[3]) for r in refits[1:])
    assert selected == 0.575376 and maximum == -0.146417

    position_records = []
    for i, source_offset in enumerate(plain_to_wire, 1):
        c = cells[source_offset]
        position_records.append((i, source_offset + 1, c["ink_position"], c["grid_position"],
                                 c["body_row"], c["field"], c["field_pitch"], c["kind"],
                                 first[i - 1], update[i - 1]))
    print("768 source positions. The 764-position construction replays and inverts both projections exactly.")
    print("Eight collation changes. The frozen reading has 42 strict of 104 editorial message entries.")
    print("The rechecked projection adds one literal match: entry 74, conditional on the rechecked Q.")
    print(f"Saved selected fit {selected:.6f}, best of 19 shuffled refits {maximum:.6f}, 0 exceedances.")
    return {
        "evidence/fitted-wire-rechecked.txt": inverse(update, order) + "\n",
        "evidence/variants.tsv": as_tsv(("variant", "cells", "masks", "exact_anchor_types",
                                      "changed_projection_positions"), alt_records),
        "evidence/source-changes.tsv": as_tsv(("source_cell", "row", "field", "pitch", "trial_cell",
                                             "projection_cell", "first", "rechecked"), changes),
        "evidence/projection-map.tsv": as_tsv(("projection_cell", "trial_cell", "source_cell", "grid_cell",
                                             "row", "field", "pitch", "kind", "first", "rechecked"),
                                            position_records),
        "evidence/alignment-rechecked.tsv": as_tsv(("seq", "word", "scope", "first", "last", "initial",
                                                  "rechecked", "russian", "initial_status"),
                                                 [(r["seq"], r["word"], r["scope"], r["first"], r["last"],
                                                   r["projection"], v, r["russian"], r["status"])
                                                  for r, v in zip(slots, revised_spans)]),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="rebuild deterministic evidence tables")
    options = parser.parse_args()
    for filename, content in audit().items():
        path = HERE / filename
        expected = content.encode("utf-8")
        if options.write:
            path.write_bytes(expected)
        else:
            assert path.read_bytes() == expected, filename
