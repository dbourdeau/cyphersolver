"""Replay the provisional width-23 order and preserve witness provenance."""
from argparse import ArgumentParser
from collections import Counter
import csv
from functools import lru_cache
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE / "evidence"
RECOVERY = HERE / "recovery"
DIVIDED = False
SOURCES = {
    "key": "key.json",
    "transcription": "ink.txt",
    "reading": "evidence/primary-spans.tsv (provisional fitted-grid spans)",
}


def rows(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def wire(filename):
    return (HERE / filename).read_text(encoding="ascii").strip()


def omitted(witness, start, literal):
    first = start - 1
    last = first + len(literal)
    assert witness[first:last] == literal
    return witness[:first] + witness[last:], tuple(range(1, start)) + tuple(range(last + 1, len(witness) + 1))


def project(tape, rank, identifiers=None):
    size = len(tape)
    order = sorted(range(size), key=lambda cell: rank[cell % len(rank)])
    decoded = [""] * size
    positions = [0] * size
    labels = identifiers if identifiers is not None else range(1, size + 1)
    for cell, char, label in zip(order, tape, labels):
        decoded[cell] = char
        positions[cell] = label
    assert "".join(decoded[cell] for cell in order) == tape
    return "".join(decoded), positions


def trial_file(name):
    with (RECOVERY / f"{name}.tsv").open(newline="") as handle:
        return list(csv.reader(handle, delimiter="\t"))


def trial_zero(name, width=23):
    result, = (row for row in trial_file(name) if int(row[1]) == 0 and int(row[2]) == width)
    return result


@lru_cache(maxsize=1)
def inputs():
    key = json.loads((HERE / "key.json").read_text())
    rank = key["wire_block_for_each_plain_column_zero_based"]
    assert sorted(rank) == list(range(key["width"])) and key["width"] == 23
    hand, typed = wire("ink.txt"), wire("typescript.txt")
    assert (len(hand), len(typed), typed.count("?")) == (254, 252, 8)
    assert "".join(r["literal"] for r in rows(EVIDENCE / "manuscript-groups.tsv")) == hand
    assert "".join(r["written_unit"] for r in rows(EVIDENCE / "typescript-groups.tsv")) == typed
    layouts = {}
    for name, config in key["layouts"].items():
        layouts[name] = omitted(wire(config["file"]), config["omit_start"], config["omit_text"])
    return key, rank, hand, typed, layouts


def write_streams(directory):
    _, _, hand, _, layouts = inputs()
    directory.mkdir()
    for name, text in {
        "6911ink6911": hand,
        "6911omit": layouts["manuscript_primary"][0],
        "6911alt": layouts["manuscript_alternate"][0],
    }.items():
        (directory / f"{name}.txt").write_bytes((text + "\n").encode("ascii"))


def match(left, right):
    assert len(left) == len(right)
    return sum(a == b for a, b in zip(left, right))


@lru_cache(maxsize=1)
def verified():
    key, rank, hand, typed, layouts = inputs()
    outputs = {name: project(tape, rank, pos) for name, (tape, pos) in layouts.items()}
    primary, alternative, typescript = (outputs[name][0] for name in
                                         ("manuscript_primary", "manuscript_alternate", "typescript"))
    assert primary == wire("decryption.txt") == trial_zero("oct")[5] == trial_zero("octfull")[5]
    assert alternative == trial_zero("alt6911")[5]
    assert match(primary, alternative) == 232 and match(alternative, typescript) == 214
    assert match(primary, typescript) == 230 and typescript.count("?") == 7
    assert match(primary, trial_zero("deep6911")[5]) == 165
    assert sum(x == y and x != z for x, y, z in zip(primary, typescript, alternative)) == 16
    for offset in key["layouts"]["manuscript_alternate"]["equivalent_starts"]:
        assert (hand[:offset - 1] + hand[offset + 4:]) == layouts["manuscript_alternate"][0]
    assert len({hand[:i] + hand[i + 5:] for i in range(len(hand) - 4)}) == 236
    for name, expected in (("oct", (1.14893, 0.213032, 2)),
                           ("octfull", (1.14893, 0.269646, 19)),
                           ("deep6911", (0.898601, 0.293623, 39)),
                           ("alt6911", (1.54889, 0.260673, 39))):
        saved = trial_file(name)
        real = trial_zero(name)
        refits = [float(r[3]) for r in saved if r[1] != "0" and r[2] == "23"]
        assert (float(real[3]), max(refits), len(refits)) == expected, name
    for filename, literal, first, last in (("primary-spans.tsv", primary, "start", "stop"),
                                           ("alternate-spans.tsv", alternative, "start", "end")):
        end = 0
        for row in rows(EVIDENCE / filename):
            assert int(row[first]) == end + 1, row
            start, end = end, int(row[last])
            assert literal[start:end] == row.get("literal", row.get("projection")), row
        assert end == len(literal)
    hand_positions = outputs["manuscript_primary"][1]
    typed_positions = outputs["typescript"][1]
    exact_words = paired_exact_words = 0
    primary_spans = rows(EVIDENCE / "primary-spans.tsv")
    source_spans = rows(EVIDENCE / "source-comparison.tsv")
    assert len(primary_spans) == len(source_spans)
    for primary_row, source_row in zip(primary_spans, source_spans):
        assert (primary_row["start"], primary_row["stop"], primary_row["class"]) == (
            source_row["start"], source_row["stop"], source_row["frozen_class"])
        start, stop = int(source_row["start"]) - 1, int(source_row["stop"])
        assert source_row["original_projection"] == primary[start:stop]
        assert source_row["typed_projection"] == typescript[start:stop]
        assert source_row["grid_alternative"] == alternative[start:stop]
        assert [int(n) for n in source_row["grid_source_offsets"].split()] == hand_positions[start:stop]
        assert [int(n) for n in source_row["typed_source_offsets"].split()] == typed_positions[start:stop]
        if primary_row["class"] == "exact" and primary_row["projection"] != "RASPREDELITELQ":
            exact_words += 1
            paired_exact_words += primary[start:stop] == typescript[start:stop]
    assert (exact_words, paired_exact_words) == (13, 11)
    return outputs, project(hand, rank)[0], project(typed, rank)[0]


def editorial_spans():
    outputs, _, _ = verified()
    projection, positions = outputs["manuscript_primary"]
    for row in rows(EVIDENCE / "primary-spans.tsv"):
        start, end = int(row["start"]), int(row["stop"])
        yield str(start), row, projection[start - 1:end], positions[start - 1:end]


def mechanical():
    for label, _, literal, positions in editorial_spans():
        yield label, [[(str(pos), char) for pos, char in zip(positions, literal)]]


def reading():
    result = {}
    for label, row, literal, _ in editorial_spans():
        status = row["class"]
        if status == "exact":
            result[label] = literal
        elif status == "restored":
            result[label] = f"[{row['proposed_transliteration']}]"
        else:
            result[label] = "#" * len(literal)
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--streams", type=Path)
    options.add_argument("--positions", action="store_true")
    options.add_argument("--projections", action="store_true")
    args = parser.parse_args()
    if args.streams:
        write_streams(args.streams)
        return
    outputs, full_hand, full_typed = verified()
    if args.positions:
        print("layout\tprojection_pos\tletter\twitness_pos")
        for name, (projection, positions) in outputs.items():
            for projected, (char, original) in enumerate(zip(projection, positions), 1):
                print(name, projected, char, original, sep="\t")
    elif args.projections:
        for name, (projection, _) in outputs.items():
            print(name, projection, sep="\t")
        print("manuscript_full", full_hand, sep="\t")
        print("typescript_full", full_typed, sep="\t")
        print("weaker_refit", trial_zero("deep6911")[5], sep="\t")
    else:
        print("254 handwritten cells, 252 typed cells including 8 image masks")
        print("Three 249-position layouts, 7 typed masks after edge omission")
        print("Hand versus typed: 230 agreements, 12 differences, 7 masks")
        print("Alternate versus primary: 232/249; alternate versus typed: 214/249")
        print("Weaker refit versus primary: 165/249")
        print("250 possible 5-cell deletions give 236 distinct tapes at the fixed order")
        print("Primary editorial span classes:", dict(Counter(row["class"] for _, row, _, _ in editorial_spans())))


if __name__ == "__main__":
    main()
