"""Replay the fitted SALAMBO layout and its ink alternatives using only this folder."""

import argparse
from collections import Counter
import csv
from functools import lru_cache
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt", "reading": "evidence/check-anchors.txt"}


def text(name):
    return (HERE / name).read_text(encoding="utf-8").strip()


def table(name):
    with (HERE / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def rows(name):
    with (HERE / name).open(encoding="ascii", newline="") as source:
        return list(csv.reader(source, delimiter="\t"))


def decode(wire, key):
    order = sorted(range(len(wire)), key=lambda i: (key[i % len(key)], i))
    plain = [""] * len(wire)
    for cell, char in zip(order, wire):
        plain[cell] = char
    output = "".join(plain)
    assert "".join(output[cell] for cell in order) == wire
    return output


def expand(wire, pad, gaps):
    assert wire[500:504] == "SVSP"
    if pad is not None:
        position = 500 + pad
        wire = wire[:position] + "?" + wire[position:]
    for line in sorted(gaps, reverse=True):
        assert 0 <= line <= len(wire)
        wire = wire[:line] + "?????" + wire[line:]
    return wire


def primary_ink():
    ink_rows = table("evidence/ink-primary-rows.tsv")
    ledger = table("evidence/groups.tsv")
    assert len(ink_rows) == 24
    primary = []
    marks = []
    for row in ledger:
        assert row["catalogue"] == "6892"
        group = row["literal"]
        if row["kind"] != "ciphertext":
            assert not row["start"] and not row["end"]
            marks.append(group)
            continue
        start, end = int(row["start"]), int(row["end"])
        assert start == sum(map(len, primary)) + 1 and end == start + len(group) - 1
        primary.append(group)
    assert [g for row in ink_rows for g in row["groups"].split() if not g.startswith("[")] == primary
    assert len(primary) == 189 and Counter(map(len, primary)) == {5: 188, 4: 1}
    assert primary[100] == "SVSP" and primary[126] == "CTALR"
    assert [mark for mark in marks if mark.startswith("CCC")] == [
        "CCC50CCC", "CCC100CCC", "CCC150CCC", "CCC200CCC"
    ]
    return primary


def cold_ink(primary, cold_layout):
    cold_rows = [line.split() for line in text("evidence/ink-cold-rows.txt").splitlines()]
    first_rows = table("evidence/ink-primary-rows.tsv")
    first_groups = [[g for g in row["groups"].split() if not g.startswith("[")] for row in first_rows]
    comparison = []
    offset = 0
    assert len(first_rows) == len(cold_rows)
    for row, original, new in zip(first_rows, first_groups, cold_rows):
        assert len(original) == len(new)
        for in_row, (left, right) in enumerate(zip(original, new), 1):
            if left != right:
                comparison.append((row["pdf_page"], row["row"], str(in_row), str(offset + in_row), right, left))
        offset += len(original)
    assert [tuple(row.values()) for row in table("evidence/ink-comparison.tsv")] == comparison
    assert len(comparison) == 47
    cold = [g for line in cold_rows for g in line]
    assert len(cold) == 189 and len("".join(cold)) == 943 and "".join(cold).count("?") == 7
    ordinal = cold_layout["group_number"] - 1
    assert cold[ordinal] == cold_layout["cold_group"] == "CTAK"
    assert primary[ordinal] == cold_layout["collation_group"] == "CTALR"
    cold[ordinal] = primary[ordinal]
    assert list(map(len, primary)) == list(map(len, cold))
    assert sum(a == b for a, b in zip(primary, cold)) == 143
    return "".join(cold)


def job_checks(raw, key, selected):
    three = [r for r in rows("recovery/three.tsv") if r[1] == "0"]
    assert len(three) == 3 and {r[0] for r in three} == {"6892pad0", "6892pad2", "6892pad4"}
    assert len({r[4] for r in three}) == 1
    assert sum(len(set(c)) == 1 for c in zip(*(r[5] for r in three))) == 955
    for name, _, width, _, ranks, projection, offsets in three:
        order = list(map(int, ranks.split(",")))
        assert int(width) == len(order) == 29 and order == key
        expanded = expand(raw, int(name[-1]), map(int, offsets.split(",")))
        assert decode(expanded, order) == projection

    controls = rows("recovery/threefull.tsv")
    assert {int(r[1]) for r in controls} == set(range(40)) and len(controls) == 40
    base_index = [i for i, char in enumerate(expand(raw, 4, [])) if char == "?"]
    for name, trial, width, _, ranks, projection, offsets in controls:
        assert name == "6892pad4" and width == "29"
        order = list(map(int, ranks.split(",")))
        assert sorted(order) == list(range(29))
        inserted = list(map(int, offsets.split(",")))
        assert len(inserted) == 3
        cipher = "".join(projection[i] for i in sorted(range(960), key=lambda i: (order[i % 29], i)))
        expanded = expand(raw, 4, inserted)
        assert Counter(cipher) == Counter(expanded)
        for band, offset in reversed(list(enumerate(sorted(inserted)))):
            start = offset + 5 * band
            assert cipher[start:start + 5] == "?????"
            cipher = cipher[:start] + cipher[start + 5:]
        assert [i for i, c in enumerate(cipher) if c == "?"] == base_index
        if trial == "0":
            assert order == key and projection == selected and cipher == expand(raw, 4, [])


@lru_cache(maxsize=1)
def verified():
    layout = json.loads(text("key.json"))
    key = layout["wire_block_for_each_plain_column_zero_based"]
    assert layout["width"] == 29 and sorted(key) == list(range(29))
    primary = primary_ink()
    raw = "".join(primary)
    assert raw == text("ciphertext.txt") and len(raw) == layout["primary_observed_slots"] == 944
    assert raw.count("?") == 9
    cold = cold_ink(primary, layout["cold_width_alignment"])
    shared = "".join(a if a == b else "?" for a, b in zip(raw, cold))
    assert len(cold) == len(shared) == len(raw) and shared.count("?") == 53
    assert layout["short_group_mask_after_observed_slots"] == 504
    assert layout["mask_blocks_after_padded_input_slots"] == [115, 115, 310]
    assert layout["mask_block_length"] == 5
    gaps = layout["mask_blocks_after_padded_input_slots"]
    projection = decode(expand(raw, 4, gaps), key)
    assert projection == text("decryption.txt") and len(projection) == 960
    assert projection.count("?") == 25
    cold_projection = decode(expand(cold, 4, gaps), key)
    shared_projection = decode(expand(shared, 4, gaps), key)
    variants = [decode(expand(raw, 4, [115, 115, end]), key)
                for end in layout["alternative_third_block_offsets"]]
    assert sum(a != b for a, b in zip(projection, cold_projection)) == 51
    assert sum(a != b for a, b in zip(projection, shared_projection)) == 44
    assert [sum(a != b for a, b in zip(projection, v)) for v in variants] == [4, 6]
    spans = table("evidence/frozen-spans.tsv")
    assert len(spans) == 10 and "".join(r["projection"] for r in spans) == projection
    cursor = 0
    for span in spans:
        assert int(span["start"]) == cursor + 1
        cursor += len(span["projection"])
        assert int(span["end"]) == cursor
    job_checks(raw, key, projection)
    return projection, cold_projection, shared_projection, variants


def audited_ranges():
    primary, _, shared, variants = verified()
    anchors = text("evidence/check-anchors.txt").splitlines()
    cursor = 0
    for line in anchors:
        offset, literal = line.split("\t")
        start = int(offset) - 1
        end = start + len(literal)
        assert start >= cursor and literal.isalpha() and literal == primary[start:end] == shared[start:end]
        assert all(output[start:end] == literal for output in variants)
        if start > cursor:
            yield cursor, start, "[...]"
        yield start, end, literal
        cursor = end
    if cursor < len(primary):
        yield cursor, len(primary), "[...]"


def mechanical():
    primary = verified()[0]
    for start, end, _ in audited_ranges():
        yield str(start + 1), [[(str(i + 1), None if primary[i] == "?" else primary[i])
                                for i in range(start, end)]]


def reading():
    return {str(start + 1): ("#" * (end - start) if literal == "[...]" else literal)
            for start, end, literal in audited_ranges()}


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--variants", action="store_true", help="print the five complete variant projections")
    args = cli.parse_args()
    primary, cold, shared, variants = verified()
    anchors = list(audited_ranges())
    if args.variants:
        for label, value in zip(("primary", "cold-CTALR", "shared-only", "offset312", "offset313"),
                                [primary, cold, shared] + variants):
            print(label, value, sep="\t")
        return
    print("944 observed slots in 189 groups plus 16 fitted slots, width 29.")
    print("47 raw ink-group differences, including the cold CTAK width, retained.")
    print("At the same rank and layout, collated cold ink changes 51 projected positions.")
    print("Agreement-only input changes 44 positions by masking conflicts.")
    print("Third block offset 312 or 313 changes 4 or 6 slots, respectively.")
    print("All three short-group pad winners agree at 955 of 960 positions.")
    print("All 39 shuffled transpositions reproduce their recorded mask offsets and histograms.")
    print(f"10 frozen clauses and {sum(r[2] != '[...]' for r in anchors)} sampled exact anchors verified.")


if __name__ == "__main__":
    main()
