"""Replay the three SALAMBO 360 grids and optionally verify the numerical controls."""
from argparse import ArgumentParser
from array import array
from collections import Counter
import csv
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE / "evidence"
WIDTH = 24
MODEL_SHA256 = "652fda4e9fc7105b1afcfc4b7ab52ef19d8b476171c51a4e52efc3ed791bcb0c"
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "ink-first.txt", "reading": "evidence/blind-segments.tsv"}


def tsv(path):
    with path.open(encoding="utf-8") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def read_ink():
    first = (HERE / "ink-first.txt").read_text().strip().split("\n\n")
    first_rows = [line.split() for leaf in first for line in leaf.replace("XK. MU", "XK.MU").splitlines()]
    first_rows = [
        ["LVDRN" if token == "L[?]VDRN" else token.replace(".", "?") for token in row if token != "."]
        for row in first_rows
    ]
    cold_rows = tsv(HERE / "ink-cold.tsv")
    assert len(first) == 2 and Counter(row["pdf_page"] for row in cold_rows) == {"55": 12, "56": 2}
    second_rows = [[token.replace(".", "?") for token in row["groups"].split()] for row in cold_rows]
    assert second_rows[12][-1] == "LDVDRN"
    second_rows[12][-1] = "LVDRN"
    assert [len(row) for row in first_rows] == [len(row) for row in second_rows]
    first_groups = [group for row in first_rows for group in row]
    second_groups = [group for row in second_rows for group in row]
    assert all(re.fullmatch("[A-Z?]{5}|OBNACW", group) for group in first_groups + second_groups)
    assert len(first_groups) == 122 and first_groups[105:107] == ["COSDH", "VPXPS"]
    assert [n for n, group in enumerate(first_groups, 1) if group == "NPSNO"] == [21, 64]
    diffs = [
        (i, a, b) for i, (a, b) in enumerate(zip(first_groups, second_groups), 1) if a != b
    ]
    assert diffs == [
        (int(row["group"]), row["prior"], row["stream"]) for row in tsv(EVIDENCE / "ink-differences.tsv")
    ]
    raw = "".join(first_groups)
    assert len(raw) == 611 and raw.count("?") == 9
    assert len("".join(second_groups)) == 611 and "".join(second_groups).count("?") == 6
    return raw


def omit_group_letter(wire, group, letter):
    assert wire.count(group) == 1 and group.count(letter) == 1
    index = wire.index(group) + group.index(letter)
    return wire[:index] + wire[index + 1:], index


def insert_masks(wire, offset, count):
    return wire[:offset] + "?" * count + wire[offset:]


def column_map(length, ranks):
    return sorted(range(length), key=lambda i: (ranks[i % len(ranks)], i))


def project(wire, ranks):
    order = column_map(len(wire), ranks)
    plain = [""] * len(wire)
    for wire_index, plain_index in enumerate(order):
        plain[plain_index] = wire[wire_index]
    assert "".join(plain[index] for index in order) == wire
    return "".join(plain)


def position_rows(raw, shortened, omitted, offset, masks, ranks):
    wire = insert_masks(shortened, offset, masks)
    positions = list(range(1, len(raw) + 1))
    positions.pop(omitted)
    positions[offset:offset] = [None] * masks
    return sorted(
        (plain + 1, letter, position)
        for plain, letter, position in zip(column_map(len(wire), ranks), wire, positions)
    )


@lru_cache(maxsize=1)
def repository_views():
    """Compare only stable exact spans in the repository's alignment."""
    config = json.loads((HERE / "key.json").read_text())
    ranks = config["wire_block_for_each_plain_column_zero_based"]
    layout = config["layout"]
    raw = read_ink()
    short, omitted = omit_group_letter(raw, layout["model_group"], layout["model_omission"])
    offsets = layout["offsets_after_shortened_wire_positions"]
    masks = layout["added_masks"]
    projected = [project(insert_masks(short, off, masks), ranks) for off in offsets]
    chosen = projected[-1]
    assert chosen == (HERE / "decryption.txt").read_text().strip()
    mapped = position_rows(raw, short, omitted, offsets[-1], masks, ranks)
    words = []
    display = []
    start = 0
    for row in tsv(EVIDENCE / "blind-segments.tsv"):
        span = row["projection"]
        end = start + len(span)
        assert projected[0][start:end] == span
        is_exact = row["class"] == "exact" and all(text[start:end] == span for text in projected)
        display.append(span if is_exact else "#" * len(span))
        words.append([(source or f"supplied_{position}", None if glyph == "?" else glyph)
                      for position, glyph, source in mapped[start:end]])
        start = end
    assert start == len(chosen)
    return [("6908", words)], {"6908": " ".join(display)}


def mechanical():
    return repository_views()[0]


def reading():
    return repository_views()[1]


def score(plain, table):
    value = 0.0
    context = 19682
    for char in plain:
        context = context * 27 + (26 if char == "?" else ord(char) - 65)
        value += table[context]
        context %= 19683
    return value / len(plain)


def check_model(model, raw, short, count, order, end_order, group):
    model_bytes = model.read_bytes()
    assert sha256(model_bytes).hexdigest() == MODEL_SHA256
    table = array("f")
    table.frombytes(model_bytes)
    if sys.byteorder != "little":
        table.byteswap()
    assert len(table) == 27 ** 4

    def fit(literal, key):
        return score(project(literal, key), table)

    layouts = {
        "raw": raw, "short": short, "join": insert_masks(short, 530, count),
        "end": insert_masks(short, len(short), count),
    }
    for offset in (12, 47, 50, 51):
        layouts[str(offset)] = insert_masks(short, offset, count)
    for record in tsv(EVIDENCE / "layout-scores.tsv"):
        wire = layouts[record["layout"]]
        assert len(wire) == int(record["slots"])
        assert f'{fit(wire, end_order):.9f}' == record["end_order"]
        assert f'{fit(wire, order):.9f}' == record["refit_order"]

    def rank(key):
        return sorted(
            ((fit(insert_masks(short, offset, count), key), offset) for offset in range(len(short) + 1)),
            reverse=True,
        )

    end_rank, refit_rank = rank(end_order), rank(order)
    assert end_rank[0][1] == 12
    assert [item[1] for item in refit_rank[:2]] == [51, 47]
    assert next(offset for _, offset in refit_rank if offset % 5 == 0) == 50
    print("Rank sweep: 611 offsets each; end rank first 12; refit first 51, second 47, best group boundary 50")
    for offset, keep, remove_n, remove_w in [
        (50, "0.059936790", "0.980028853", "0.975081382"),
        (51, "0.070938855", "0.990466303", "0.985518832"),
    ]:
        intact_score = fit(insert_masks(raw, offset, count), order)
        trials = {
            letter: fit(insert_masks(omit_group_letter(raw, group, letter)[0], offset, count), order)
            for letter in group
        }
        assert f"{intact_score:.9f}" == keep
        assert max(trials, key=trials.get) == "N"
        assert f'{trials["N"]:.9f}' == remove_n and f'{trials["W"]:.9f}' == remove_w
        assert trials["N"] - trials["W"] < 0.005
        print(f"Offset {offset}, terminal diagnostic fails: intact {keep}; remove N {remove_n}; remove W {remove_w}")


def check_refits(records, path, expected):
    with path.open(encoding="utf-8") as source:
        rows = sorted(csv.reader(source, delimiter="\t"), key=lambda row: int(row[1]))
    assert all(len(row) == 6 for row in rows)
    assert [list(row.values()) for row in records] == [row[:5] for row in rows]
    assert rows[0][5] == expected


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, help="held masked four-gram table")
    parser.add_argument("--gap-refits", type=Path, help="fresh 40-trial gap refit log")
    parser.add_argument("--end-refits", type=Path, help="fresh 20-trial end refit log")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--wire", choices=("raw", "12", "50", "51", "end"), help="print one fitter input")
    output.add_argument("--positions", type=int, choices=(12, 50, 51), help="print alignment to the 611 ink positions")
    args = parser.parse_args()
    assert not ((args.wire or args.positions) and args.model)

    config = json.loads((HERE / "key.json").read_text())
    order = config["wire_block_for_each_plain_column_zero_based"]
    end_order = config["end_fit_wire_block_for_each_plain_column_zero_based"]
    assert sorted(order) == sorted(end_order) == list(range(WIDTH)) and config["width"] == WIDTH
    layout = config["layout"]
    group, letter, count = layout["model_group"], layout["model_omission"], layout["added_masks"]
    offsets = layout["offsets_after_shortened_wire_positions"]
    assert offsets == [12, 50, 51] and count == 10 and letter == "W"
    raw = read_ink()
    assert len(raw) == layout["retained_ink_positions"]
    short, omitted = omit_group_letter(raw, group, letter)
    assert len(short) == 610
    files = {12: "decryption-offset12.txt", 50: "decryption-offset50.txt", 51: "decryption.txt"}
    projections = {}
    for offset in offsets:
        padded = insert_masks(short, offset, count)
        assert len(padded) == 620 and padded.count("?") == 19
        projections[offset] = project(padded, order)
        assert projections[offset] == (HERE / files[offset]).read_text().strip()
    changed = {
        (a, b): sum(x != y for x, y in zip(projections[a], projections[b]))
        for a, b in ((12, 50), (12, 51), (50, 51))
    }
    assert changed[(12, 51)] == 47 and changed[(50, 51)] == 2

    segments = tsv(EVIDENCE / "blind-segments.tsv")
    assert "".join(row["projection"] for row in segments) == projections[12]
    assert Counter(row["class"] for row in segments) == {"exact": 35, "repair": 53, "gap": 6, "control": 4}
    position, shared, unstable = 0, 0, []
    for row in segments:
        span = row["projection"]
        end = position + len(span)
        if row["class"] == "exact":
            alternatives = [projections[offset][position:end] for offset in (50, 51)]
            if all(span == alternative for alternative in alternatives):
                shared += 1
            else:
                unstable.append((span, *alternatives))
        position = end
    assert shared == 33 and unstable == [("LI", "LE", "LE"), ("IBO", "IBG", "IBG")]

    fits = tsv(EVIDENCE / "refits.tsv")
    groups = {label: [r for r in fits if r["layout"] == label] for label in ("6908gap", "6908end")}
    for label, number, rank, peak, control in [
        ("6908gap", 40, order, 0.768996, -0.101648),
        ("6908end", 20, end_order, 0.231366, -0.0833386),
    ]:
        rows = groups[label]
        assert [int(row["trial"]) for row in rows] == list(range(number))
        assert {row["width"] for row in rows} == {"24"}
        assert [int(value) for value in rows[0]["wire_blocks"].split(",")] == rank
        assert float(rows[0]["score_per_cell"]) == peak
        assert max(float(row["score_per_cell"]) for row in rows[1:]) == control

    if args.gap_refits:
        check_refits(groups["6908gap"], args.gap_refits, projections[12])
    if args.end_refits:
        check_refits(groups["6908end"], args.end_refits, project(insert_masks(short, 610, count), end_order))
    if args.model:
        check_model(args.model, raw, short, count, order, end_order, group)

    if args.wire:
        if args.wire == "raw":
            print(raw)
        else:
            print(insert_masks(short, len(short) if args.wire == "end" else int(args.wire), count))
    elif args.positions:
        print("projection_position\tglyph\tink_position")
        rows = position_rows(raw, short, omitted, args.positions, count, order)
        assert "".join(letter for _, letter, _ in rows) == projections[args.positions]
        for index, letter, source in rows:
            print(index, letter, source or "", sep="\t")
    else:
        print("Two ink readings, each 611 working positions; 13 group differences")
        print("Modeled wire: 611 - 1 selected glyph + 10 unwritten slots = 620")
        print("Changed projected positions at offsets", changed)
        print("33 exact lexical spans shared across offsets 12, 50 and 51")
        print("Offset 12: 0.768996 vs best of 39 shuffles -0.101648")
        print("End baseline: 0.231366 vs best of 19 shuffles -0.0833386")


if __name__ == "__main__":
    main()
