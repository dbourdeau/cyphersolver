#!/usr/bin/env python3
"""Replay the proposed 6216 transposition and audit every cell and word."""
import argparse
from collections import Counter
import csv
from fractions import Fraction
from hashlib import sha256
import io
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent


def read(path):
    return (HERE / path).read_text(encoding="utf-8")


def tsv(path):
    with (HERE / path).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def as_tsv(header, rows):
    with io.StringIO(newline="") as result:
        writer = csv.writer(result, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)
        return result.getvalue()


def recorded_fit(path):
    lines = read(path).splitlines()
    first, best = (float(line.split()[1]) for line in lines[:2])
    return first, best, tuple(map(int, lines[2].split())), lines[3].split(), lines[4:]


def replay():
    key = json.loads(read("key.json"))
    width, height = key["width"], key["height"]
    assert (width, height) == (21, 40)
    initial, best, order, edits, original_rows = recorded_fit("evidence/refit/fit-0.log")
    assert sorted(order) == list(range(width))
    assert list(order) == key["received_block_order_zero_based"]
    assert key["gap"] == {"after_group": 73, "cells": 115}
    irregular = {item["group"]: item for item in key["irregular_groups"]}
    received = tsv("transcription.tsv")
    original = read("evidence/first/raw.txt").split()
    corrected = read("evidence/refit/corrected.txt").split()
    assert len(received) == 145
    assert [offset for offset, (a, b) in enumerate(zip(original, corrected)) if a != b] == [20]
    assert original[20] == "KEPAI" and corrected[20] == "KEOAI"
    assert [g["ink"] for g in received] == [token for token in corrected if not token.startswith("/")]
    assert len(corrected) == len(original) == 146
    assert corrected[73].startswith("/")

    position = 0
    wire = []
    excluded = []
    edit_labels = []
    annotation_cut = []
    for group_index, record in enumerate(received, 1):
        assert int(record["group"]) == group_index
        group, letters = int(record["group"]), record["ink"]
        assert re.fullmatch("[A-Z]+", letters)
        assert int(record["first_letter"]) == position + 1
        if record["follows_interference_note"] == "True":
            annotation_cut.append((group, position))
            wire.extend([("?", "interference hypothesis", "")] * key["gap"]["cells"])
        span = [(char, f"group {group}", position + index)
                for index, char in enumerate(letters, 1)]
        position += len(letters)
        assert int(record["last_letter"]) == position
        if len(span) != 5:
            edit = irregular[group]
            edit_index = edit["index_zero_based"]
            edit_labels.append(f"{len(span)}:{edit_index}")
            if len(span) == 4:
                assert edit["operation"] == "insert unknown"
                span.insert(edit_index, ("?", f"group {group} short-group hypothesis", ""))
            elif len(span) == 6:
                assert edit["operation"] == "exclude received"
                glyph, _, ink_position = span.pop(edit_index)
                excluded.append((group, letters, edit_index, ink_position, glyph))
            else:
                raise ValueError(f"Unexpected length for group {group}")
        wire.extend(span)

    assert annotation_cut == [(74, 365)]
    assert len(wire) == height * width == 840 and position == 724
    assert edit_labels == edits and len(edits) == len(irregular)
    assert [x[:2] for x in excluded] == [(121, "RKNVIE"), (131, "OHAEAE")]
    present = [cell[2] for cell in wire if cell[0] != "?"]
    assert set(present).isdisjoint(x[3] for x in excluded)
    assert sorted(present + [x[3] for x in excluded]) == list(range(1, 725))
    gaps = Counter(cell[1] for cell in wire if cell[0] == "?")
    assert gaps == {"interference hypothesis": 115,
                   "group 84 short-group hypothesis": 1, "group 96 short-group hypothesis": 1,
                   "group 104 short-group hypothesis": 1}

    grid = [[wire[block * height + row] for block in order] for row in range(height)]
    rows = ["".join(c[0] for c in line) for line in grid]
    assert rows == original_rows == read("decryption.txt").splitlines()
    assert as_tsv(
        ["row", "column", "received_block", "letter", "source", "ink_position"],
        [(row, col, block, *cell) for row, line in enumerate(grid, 1)
         for col, (block, cell) in enumerate(zip(order, line), 1)],
    ) == read("cells.tsv")
    assert [i for i in range(1, width + 1) if all(line[i - 1] == "?" for line in rows)] == [18, 21]
    return "".join(rows), excluded


def displacement_control(directory, log_prefix):
    first, best, _, _, _ = recorded_fit(f"evidence/{directory}/{log_prefix}-0.log")
    shuffles = [recorded_fit(f"evidence/{directory}/{log_prefix}-{i}.log")[1]
                for i in range(1, 20)]
    return first, best, max(shuffles)


def make_edition(grid, alignment="evidence/reading/ALIGNMENT.tsv"):
    def index(coordinate):
        row, col = map(int, coordinate.split(":"))
        assert 1 <= row <= 40 and 1 <= col <= 21
        return (row - 1) * 21 + col - 1

    def coordinate(offset):
        return f"{offset // 21 + 1}:{offset % 21 + 1}"

    downgrades = {r["start"]: r for r in tsv("count-adjudication.tsv")}
    spans = []
    recovered, cursor = [], 0
    for row in tsv(alignment):
        start, stop = index(row["start"]), index(row["end"]) + 1
        observed, candidate = row["visible_fit"], row["proposal"]
        assert start == cursor and grid[start:stop] == observed
        assert observed.count("?") == int(row["missing"])
        level = row["level"]
        if row["start"] in downgrades:
            level = downgrades.pop(row["start"])["level"]
        if level in {"unaligned", "conjecture"}:
            if spans and spans[-1][2] == "unread":
                prev_start, prev_stop, _, _ = spans.pop()
                assert prev_stop == start
                start = prev_start
            spans.append((start, stop, "unread", "[…]"))
        else:
            assert len(observed) == len(candidate)
            rendition = "".join(c if a == c else f"[{c}]" for a, c in zip(observed, candidate))
            if level == "strict":
                assert observed == candidate and "?" not in candidate
                recovered.append(stop - start)
            elif level == "supported":
                assert "[" in rendition
            else:
                assert level == "mark"
            spans.append((start, stop, level, rendition))
        cursor = stop
    assert cursor == len(grid) and not downgrades
    mean = Fraction(sum(recovered), len(recovered))
    records = []
    totals = Counter()
    for start, stop, level, rendition in spans:
        span_length = stop - start
        if level == "mark":
            cost = 0
        elif level == "unread":
            cost = max(1, round(span_length / mean))
        else:
            cost = 1
        totals[level] += cost
        records.append((coordinate(start), coordinate(stop - 1), grid[start:stop],
                        rendition, level, span_length, cost))
    return mean, totals, as_tsv(
        ["start", "end", "literal_fit", "edition", "level", "cell_count", "word_count"], records
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--edition", action="store_true", help="print the generated edition table")
    args = parser.parse_args()
    grid, excluded = replay()
    mean, totals, edition = make_edition(grid)
    if args.edition:
        print(edition, end="")
        return
    assert edition == read("reading.tsv")
    profile = json.loads(read("original-profile.json"))
    outcome = profile["outcome"]
    entry, = outcome["texts"]
    assert profile["documents"][0]["length"]["tokens"] == 724
    total = sum(totals.values())
    assert entry["cipher_words"] == total
    assert entry["holes"] == total - totals["strict"]
    assert outcome["fraction_read"] == entry["read_share"] == round(totals["strict"] / total, 6)
    assert sha256((HERE / "evidence/refit/fit-0.log").read_bytes()).hexdigest() == (
        "f117a8b1555a1182285ef6313fe03dd2c6a8fe5ca507c36e25d11252c7d8369c"
    )
    print("145 groups, 724 photographed letters. Model has 840 cells, 722 letters and 118 unknowns.")
    print("115 cells belong to the interference hypothesis. Three belong to short-group hypotheses.")
    print("Off-grid ink:", ", ".join(f"group {g} {ch}@{i}" for g, _, _, i, ch in excluded))
    print(f"{totals['strict']}/{total} words exact with {totals['supported']} aligned holes "
          f"and {totals['unread']} estimated unread words (mean exact word length {float(mean):.6f})")
    for folder, prefix in (("first", "try"), ("refit", "fit")):
        first, best, control = displacement_control(folder, prefix)
        print(f"{folder}: initial={first:g}, final={best:g}, strongest of 19 shuffles={control:g}")


if __name__ == "__main__":
    main()
