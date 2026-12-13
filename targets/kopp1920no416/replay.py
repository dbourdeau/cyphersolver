"""Reconstruct and check the selected SALAMBO 416 grid using the frozen ink."""
from argparse import ArgumentParser
from collections import Counter
import csv
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
EVIDENCE = HERE / "evidence"
DIVIDED = False
SOURCES = {
    "key": "key.json",
    "transcription": "ink-first.txt",
    "reading": "evidence/segmentation.tsv (provisional fitted-grid spans)",
}
LAYOUT_VARIANTS = {
    "6899later0": {"initial_pad": "G?CU?"},
    "6899later2": {"initial_pad": "?G?CU"},
    "6899early": {"omitted": (21, 26), "initial_pad": "G?CU?"},
}


def tsv(path):
    with path.open(encoding="utf-8") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def replace_group(group, positions, replacement):
    if group == "G?CU":
        source_indices = {
            "G??CU": [0, 1, None, 2, 3],
            "G?CU?": [0, 1, 2, 3, None],
            "?G?CU": [None, 0, 1, 2, 3],
        }[replacement]
    else:
        source_indices = list(range(len(group))) + [None] * (len(replacement) - len(group))
    source_letters = "".join(group[i] for i in source_indices if i is not None)
    assert source_letters == group
    assert all(
        letter == (group[i] if i is not None else "?")
        for letter, i in zip(replacement, source_indices)
    )
    return [positions[i] if i is not None else None for i in source_indices]


def reshape(groups, layout, *, omitted=None, initial_pad=None):
    first, last = omitted or layout["discarded_group_interval_one_based"]
    pad = {int(i): value for i, value in layout["padding_one_based"].items()}
    if initial_pad:
        group_index, = (i for i, group in enumerate(groups, 1) if group == "G?CU")
        pad[group_index] = initial_pad
    trim = set(layout["truncated_body_groups_one_based"]) | ({16, 20} if first == 21 else set())
    source_pos = 0
    wire, trace = [], []
    for n, group in enumerate(groups, 1):
        positions = list(range(source_pos + 1, source_pos + len(group) + 1))
        source_pos += len(group)
        if first <= n <= last:
            continue
        if n in trim:
            group, positions = group[:5], positions[:5]
        if n in pad:
            replacement = pad[n]
            positions = replace_group(group, positions, replacement)
            group = replacement
        wire.extend(group)
        trace.extend(positions)
    return "".join(wire), trace


def column_map(length, order):
    return sorted(range(length), key=lambda i: (order[i % len(order)], i))


def project(wire, source_positions, order):
    mapping = column_map(len(wire), order)
    plaintext = [""] * len(mapping)
    plain_positions = [None] * len(mapping)
    for index, letter, original in zip(mapping, wire, source_positions):
        plaintext[index] = letter
        plain_positions[index] = original
    assert "".join(plaintext[index] for index in mapping) == wire
    return "".join(plaintext), plain_positions


def normalized_without(order, index):
    remaining = order[:index] + order[index + 1:]
    ranks = {value: rank for rank, value in enumerate(sorted(remaining))}
    return [ranks[value] for value in remaining]


def compare_refits(original, new_file):
    with new_file.open(encoding="utf-8") as source:
        new = sorted(csv.reader(source, delimiter="\t"), key=lambda row: int(row[1]))
    header = ["layout", "trial", "width", "score_per_cell", "wire_blocks"]
    assert len(original) == len(new) and all(len(row) == 6 for row in new)
    assert [list(row.values()) for row in original] == [row[:len(header)] for row in new]
    assert new[0][5] == (HERE / "decryption.txt").read_text().strip()


@lru_cache(maxsize=1)
def verified():
    config = json.loads((HERE / "key.json").read_text())
    order = config["wire_block_for_each_plain_column_zero_based"]
    layout = config["layout"]
    assert sorted(order) == list(range(26)) and config["width"] == 26

    ink_rows = [row.split() for row in (HERE / "ink-first.txt").read_text().splitlines()]
    final_rows = [row.split() for row in (HERE / "ink.txt").read_text().splitlines()]
    assert [len(row) for row in ink_rows] == [len(row) for row in final_rows]
    differences = {
        (int(row["row"]), int(row["group"])): (row["prior_ink"], row["adjudicated"])
        for row in tsv(EVIDENCE / "ink-collation.tsv")
    }
    for row, (ink_line, final_line) in enumerate(zip(ink_rows, final_rows), 1):
        for group, (first, final) in enumerate(zip(ink_line, final_line), 1):
            if (row, group) in differences:
                assert differences.pop((row, group)) == (first, final)
            else:
                assert first == final
    assert not differences

    groups = [group for line in ink_rows for group in line]
    assert len(ink_rows) == 12 and len(groups) == 84
    assert sum(map(len, groups)) == 417 and groups[-1] == "SOK"
    source = "".join(groups)
    wire, original = reshape(groups, layout)
    assert len(wire) == 388 and original.count(None) == 4
    assert len({position for position in original if position is not None}) == 384
    assert "".join(letter for letter, position in zip(wire, original) if position is not None) == "".join(
        source[position - 1] for position in original if position is not None
    )

    projection, positions = project(wire, original, order)
    assert projection == (HERE / "decryption.txt").read_text().strip()
    types = Counter(
        "layout mask" if position is None else "image mask" if letter == "?" else "ink"
        for letter, position in zip(projection, positions)
    )
    assert types == {"ink": 372, "image mask": 12, "layout mask": 4}
    spans = tsv(EVIDENCE / "segmentation.tsv")
    assert "".join(row["literal"] for row in spans) == projection
    counts = Counter(row["status"] for row in spans)
    assert counts == {"exact": 18, "restored": 27, "open": 3, "separator": 13}

    streams = {"6899raw": source, "6899later1": wire}
    for (name, settings), expected in zip(LAYOUT_VARIANTS.items(), (3, 2, 8)):
        alternate, trace = reshape(groups, layout, **settings)
        streams[name] = alternate
        alternate_projection, _ = project(alternate, trace, order)
        assert len(alternate) == 388
        assert sum(a != b for a, b in zip(projection, alternate_projection)) == expected

    masks = tsv(EVIDENCE / "mask-review.tsv")
    assert [int(row["projected_position"]) for row in masks] == [
        i for i, symbol in enumerate(projection, 1) if symbol == "?"
    ]
    for row in masks:
        ink_position = positions[int(row["projected_position"]) - 1]
        assert row["ink_position"] == (str(ink_position) if ink_position is not None else "")
        assert row["input_kind"] == ("image_mask" if ink_position is not None else "grid_padding")
    compatible = [int(row["projected_position"]) for row in masks if row["status"].startswith("compatible")]
    unsupported = [int(row["projected_position"]) for row in masks if "do not supply" in row["status"]]
    assert compatible == [9, 19, 100, 180, 242, 358]
    assert unsupported == [179, 275, 370]

    sibling_key = json.loads((EVIDENCE / "no671-key.json").read_text())
    sibling = sibling_key["wire_block_for_each_plain_column_zero_based"]
    assert sibling_key["width"] == 26
    assert sibling == config["comparison_no671_wire_block_for_each_plain_column_zero_based"]
    assert sorted(sibling) == list(range(26)) and sibling != order
    assert [
        i + 1 for i in range(26) if normalized_without(sibling, i) == normalized_without(order, i)
    ] == [19]

    refits = tsv(EVIDENCE / "refit.tsv")
    assert [int(row["trial"]) for row in refits] == list(range(40))
    assert {row["width"] for row in refits} == {"26"}
    assert [int(a) for a in refits[0]["wire_blocks"].split(",")] == order
    scores = [float(row["score_per_cell"]) for row in refits]
    assert scores[0] == 1.0321 and max(scores[1:]) == 0.218625
    return projection, positions, spans, streams, refits


def body_spans():
    projection, positions, spans, _, _ = verified()
    start = 0
    for row in spans:
        end = start + len(row["literal"])
        if row["status"] != "separator":
            yield str(start + 1), row, projection[start:end], positions[start:end]
        start = end


def mechanical():
    for label, _, literal, positions in body_spans():
        cells = [
            (str(position) if position is not None else f"pad-{int(label) + offset}",
             None if letter == "?" else letter)
            for offset, (letter, position) in enumerate(zip(literal, positions))
        ]
        yield label, [cells]


def reading():
    text = {}
    for label, row, literal, _ in body_spans():
        if row["status"] == "exact":
            text[label] = literal
        elif row["status"] == "restored":
            text[label] = f"[{row['proposed_transliteration']}]"
        else:
            text[label] = "#" * len(literal)
    return text


def main():
    parser = ArgumentParser(description=__doc__)
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--wire", action="store_true", help="print the selected raw grid stream")
    output.add_argument("--positions", action="store_true", help="print its plaintext-to-ink map")
    output.add_argument("--streams", type=Path, help="write the original five screen inputs to a directory")
    parser.add_argument("--sibling-key", type=Path, help="compare the frozen 671 key with the sibling package")
    parser.add_argument("--refit", type=Path, help="check a rerun of the original fitter")
    args = parser.parse_args()

    projection, positions, _, streams, refits = verified()
    if args.sibling_key:
        assert args.sibling_key.read_bytes() == (EVIDENCE / "no671-key.json").read_bytes()
    if args.refit:
        compare_refits(refits, args.refit)

    if args.wire:
        print(streams["6899later1"])
    elif args.positions:
        print("position\tprojection\tink_position")
        for i, (letter, position) in enumerate(zip(projection, positions), 1):
            print(i, letter, position or "", sep="\t")
    elif args.streams:
        args.streams.mkdir(parents=True, exist_ok=True)
        for name, stream in streams.items():
            (args.streams / f"{name}.txt").write_bytes((stream + "\n").encode("ascii"))
    else:
        print("84 groups, 417 ink positions; 384 retained ink positions and 4 layout masks")
        print("388-cell projection with 372 letters, 12 image masks and 4 layout masks")
        print("Projection SHA-256", sha256(projection.encode("ascii")).hexdigest())
        print("Bounded spans: 18 exact, 27 restored, 3 open; 13 separators")
        print("Fixed-order layout variants change 3, 2 and 8 cells")
        print("Manuscript masks: 6 image-compatible proposals, 3 unsupported, 3 open")
        print("Dispatch 671 relation: removing plain column 19 gives the same relative order")
        print("Saved score 1.0321; best of 39 conditional shuffled refits 0.218625")


if __name__ == "__main__":
    main()
