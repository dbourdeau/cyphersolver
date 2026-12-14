#!/usr/bin/env python3
"""Replay SALAMBO 671 and prove that the apparatus accounts for its cells."""
import csv
import json
from collections import Counter
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.json",
    "transcription": "frozen/ink.txt and frozen/fit-input.txt",
    "reading": "frozen/positions.tsv and restorations.tsv",
}
ANCHORS = ("PROSIT", "SOOBSCITQ", "ZASHIFROVANA", "NEOBHODIMOSTI", "POEZDK")


def text(name):
    return (HERE / name).read_text(encoding="utf-8").strip()


def rows(name):
    with (HERE / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def geometry(length, order):
    """For each wire cell, return its zero-based position in the plain grid."""
    width = len(order)
    assert sorted(order) == list(range(width))
    return [slot for col in sorted(range(width), key=order.__getitem__)
            for slot in range(col, length, width)]


def project(wire, order):
    positions = geometry(len(wire), order)
    clear = [""] * len(wire)
    for slot, char in zip(positions, wire):
        clear[slot] = char
    projection = "".join(clear)
    assert "".join(projection[slot] for slot in positions) == wire
    return projection


@lru_cache(maxsize=1)
def verified():
    key = json.loads(text("key.json"))
    order = key["wire_block_for_each_plain_column_zero_based"]
    assert key["width"] == len(order) == 26

    raw, fit, rechecked = (text(name) for name in
                           ("frozen/ink.txt", "frozen/fit-input.txt", "ink-rechecked.txt"))
    assert (len(raw), len(fit), len(rechecked)) == (275, 265, 265)
    assert (raw.count("?"), fit.count("?"), rechecked.count("?")) == (12, 10, 2)
    assert fit == raw[:230] + raw[240:]

    ink_groups = rows("frozen/ink-groups.tsv")
    assert "".join(row["literal"] for row in ink_groups) == raw
    cold = rows("frozen/collation-cells.tsv")
    assert "".join(row["earlier"] for row in cold) == raw
    cold_rows = text("frozen/independent-rows.txt").replace("{", "").replace("}", "")
    assert "".join(row["cold"] for row in cold) == "".join(cold_rows.split())
    assert "".join(row["preferred_265"] for row in cold) == rechecked
    assert "".join(row["consensus_mask"] for row in cold) == text("frozen/consensus-full.txt")
    kept = [row for row in cold if row["position_265"]]
    assert [int(row["position_265"]) for row in kept] == list(range(1, 266))
    assert [int(row["raw_position"]) for row in cold if not row["position_265"]] == list(range(231, 241))
    assert "".join(row["consensus_mask"] for row in kept) == text("frozen/consensus-reduced.txt")
    assert (text("frozen/consensus-reduced.txt").count("?"),
            text("frozen/consensus-full.txt").count("?")) == (12, 18)
    assert Counter(row["comparison"] for row in cold) == {
        "agree-letter": 257, "both-masked": 9, "letter-conflict": 1, "one-reader-masked": 8,
    }

    projection, revised, failed = (project(wire, order) for wire in (fit, rechecked, raw))
    assert projection == text("decryption.txt")
    assert revised == text("decryption-rechecked.txt")
    assert failed == text("frozen/failed-275.txt")
    assert [projection.count(anchor) for anchor in ANCHORS] == [2, 1, 1, 1, 2]
    assert [failed.count(anchor) for anchor in ANCHORS] == [0] * len(ANCHORS)

    # Use the inverse position map to link every projection slot to the ink ledger.
    inverse = [0] * len(fit)
    for wire_pos, plain_pos in enumerate(geometry(len(fit), order), 1):
        inverse[plain_pos] = wire_pos
    positions = rows("frozen/positions.tsv")
    source = rows("frozen/source-alignment.tsv")
    assert len(positions) == len(source) == 45
    changes = []
    cursor = 1
    for left, right in zip(positions, source):
        start, end = int(left["start"]), int(left["end"])
        assert start == cursor and right["range"] == f"{start}-{end}"
        assert (left["group"], left["word"], left["projection"]) == (
            right["group"], right["word"], right["projection"],
        )
        fragment = projection[start - 1:end]
        correction = revised[start - 1:end]
        assert fragment == left["projection"]
        wire_cells = inverse[start - 1:end]
        traced = [kept[i - 1] for i in wire_cells]
        assert right["image_stream_positions"] == " ".join(row["raw_position"] for row in traced)
        loc = " ".join(".".join((row["body_row"], row["field"], row["pitch"])) for row in traced)
        assert right["image_row_group_cell"] == loc
        assert "".join(row["earlier"] for row in traced) == fragment
        if fragment != correction:
            changed_wire = [str(wire) for wire, a, b in zip(wire_cells, fragment, correction) if a != b]
            changes.append((str(start), str(end), fragment, correction, left["russian"],
                            left["assessed_status"], ",".join(changed_wire)))
        cursor = end + 1
    assert cursor == 266
    assert changes == [tuple(row.values()) for row in rows("frozen/changes.tsv")]
    assert (len(changes), sum(a != b for a, b in zip(projection, revised))) == (8, 9)

    body = [row for row in positions if row["kind"] == "body"]
    assert Counter(row["assessed_status"] for row in body) == {"strict": 13, "restored": 22, "hole": 3}
    assert Counter(row["assessed_status"] for row in positions if row["kind"] == "protocol") == {
        "visible": 5, "restored": 1, "hole": 1,
    }
    edits = {row["start"]: row["editorial_roman"] for row in rows("restorations.tsv")}
    assert edits.keys() == {row["start"] for row in body if row["assessed_status"] == "restored"}
    assert all(row["projection"] == row["candidate_roman"] for row in body if row["assessed_status"] == "strict")
    profile = json.loads(text("profile.json"))
    document, = profile["documents"]
    count = document["length"]
    assert count["tokens"] == len(raw) and count["distinct"] == len(set(raw) - {"?"})
    outcome = profile["outcome"]
    story, = outcome["texts"]
    # The segmentation is an editorial diagnostic, not an accepted reading share.
    assert story["state"] == "decoded, not read" and outcome["class"] == "not read"
    assert "fraction_read" not in outcome and "read_share" not in story
    assert len(body)==38 and sum(r["assessed_status"]!="strict" for r in body)==25
    return body, edits, inverse


def mechanical():
    slots, _, inverse = verified()
    output = []
    for row in slots:
        start, end = int(row["start"]), int(row["end"])
        positions = inverse[start - 1:end]
        output.append((row["start"], [[
            (str(wire), None if char == "?" else char)
            for wire, char in zip(positions, row["projection"])
        ]]))
    return output


def reading():
    slots, edits, _ = verified()
    output = {}
    for row in slots:
        start, status = row["start"], row["assessed_status"]
        if status == "strict":
            output[start] = row["projection"]
        elif status == "restored":
            output[start] = f"[{edits[start]}]"
        else:
            output[start] = "#" * len(row["projection"])
    return output


if __name__ == "__main__":
    verified()
    print("Both 265-cell readings and their inverses reproduce; nine recollated cells differ.")
    print("The 275-cell literal layout gives zero of five exact anchors at the fixed order.")
    print("Lexical ledger: 13 direct, 22 contextual restorations, 3 unresolved, 38 total.")
    print("Seven protocol spans are outside that count.")
