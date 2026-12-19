"""Rebuild Broński's recorded layouts, projections, and cipher position map."""
from argparse import ArgumentParser
from array import array
from collections import Counter
import csv
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "evidence"
RECOVERY = ROOT / "recovery"
DIVIDED = False
SOURCES = {
    "key": "key.json",
    "transcription": "ciphertext.txt (438-position fitted layout projected from 437 source cells)",
    "reading": "evidence/frozen-spans.tsv",
}


def records(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def fit_rows(name):
    with (RECOVERY / f"{name}.tsv").open(encoding="ascii", newline="") as handle:
        return list(csv.reader(handle, delimiter="\t"))


def tape(path):
    return path.read_text(encoding="ascii").strip()


def edit(wire, settings):
    """Return the fitted tape and its offsets in either diplomatic transcription."""
    oriu_site, kror_site, drop = settings
    changes = {80 + oriu_site: "insert", 370 + kror_site: "insert", 174 + drop: "drop"}
    assert wire[80:84] == "ORIU" and wire[370:374] == "KROR"
    assert wire[174:180] in ("ADW?OT", "ADWAOT")
    fitted, trace = [], []
    for i, char in enumerate(wire):
        if changes.get(i) == "insert":
            fitted.append("?")
            trace.append(None)
        if changes.get(i) != "drop":
            fitted.append(char)
            trace.append(i + 1)
    assert len(fitted) == 438 and len(trace) == 438
    return "".join(fitted), trace


def projection(wire, rank, offsets=None):
    """Split the wire into ragged columns and read it in plaintext row order."""
    order = sorted(range(len(wire)), key=lambda i: rank[i % len(rank)])
    plain = [""] * len(wire)
    trace = [None] * len(wire)
    if offsets is None:
        offsets = list(range(1, len(wire) + 1))
    for i, position in enumerate(order):
        plain[position] = wire[i]
        trace[position] = offsets[i]
    assert "".join(plain[i] for i in order) == wire
    return "".join(plain), trace


@lru_cache(maxsize=1)
def inputs():
    key = json.loads((ROOT / "key.json").read_text(encoding="ascii"))
    assert key["width"] == 21
    rank = key["wire_block_for_each_plain_column_zero_based"]
    assert sorted(rank) == list(range(21))
    settings = key["preferred_edit"]
    edits = (settings["ORIU_insertion_offset_zero_based"],
             settings["KROR_insertion_offset_zero_based"],
             settings["ADW_deletion_offset_zero_based"])
    assert edits == (4, 4, 3)
    first, cold = (tape(ROOT / f) for f in ("ciphertext.txt", "cold-ciphertext.txt"))
    assert (len(first), first.count("?"), len(cold), cold.count("?")) == (437, 10, 437, 9)
    first_rows = (EVIDENCE / "first-rows.txt").read_text(encoding="ascii").splitlines()
    cold_rows = (EVIDENCE / "cold-rows.txt").read_text(encoding="ascii").splitlines()
    assert [len(row.split()) for row in first_rows] == [11, 12, 11, 11, 12, 12, 12, 8]
    assert [list(map(len, row.split())) for row in first_rows] == [
        list(map(len, row.split())) for row in cold_rows
    ]
    assert "".join("".join(row.split()) for row in first_rows) == first
    assert "".join("".join(row.split()) for row in cold_rows) == cold
    assert "".join(r["letters"] for r in records(EVIDENCE / "cold-groups.tsv")) == cold
    differences = [(i, a, b) for i, (a, b) in enumerate(zip(first, cold), 1) if a != b]
    assert differences == [(114, "?", "I"), (178, "?", "A"), (208, "N", "M"),
                           (248, "P", "W"), (340, "E", "?"), (358, "C", "E")]
    assert differences == [(int(r["position"]), r["earlier"], r["cold"])
                           for r in records(EVIDENCE / "ink-differences.tsv")]
    streams = {
        "6694raw": (first, list(range(1, len(first) + 1))),
        **{f"6694adj{i}": edit(first, (i, i, 3)) for i in (0, 2, 4)},
    }
    assert streams["6694adj4"][0] == tape(ROOT / "fitted-input.txt")
    return rank, edits, first, cold, streams


@lru_cache(maxsize=1)
def verified():
    rank, edits, first, cold, streams = inputs()
    wire, offsets = streams["6694adj4"]
    best, pos = projection(wire, rank, offsets)
    assert best == tape(ROOT / "decryption.txt")
    assert best.count("?") == 11 and [i for i, p in enumerate(pos, 1) if p is None] == [8, 424]
    assert set(range(1, 438)) - set(pos) == {178}
    primary_rows = records(EVIDENCE / "source-map.tsv")
    assert [(int(r["projection"]), r["letter"], int(r["raw_position"]) if r["raw_position"] else None)
            for r in primary_rows] == [(i, letter, source) for i, (letter, source) in enumerate(zip(best, pos), 1)]
    for file, n in (("reval", 184), ("revaldeep", 60)):
        rows = fit_rows(file)
        assert len(rows) == n
        for label, trial, width, _, ranks, saved in rows:
            if trial == "0" and width == "21":
                text, _ = projection(streams[label][0], list(map(int, ranks.split(","))))
                assert text == saved
                if label == "6694adj4":
                    assert ranks == ",".join(map(str, rank)) and text == best
    cold_wire, cold_offsets = edit(cold, edits)
    cold_plain, cold_pos = projection(cold_wire, rank, cold_offsets)
    assert pos == cold_pos
    assert sum(a != b for a, b in zip(best, cold_plain)) == 5
    correction = first[:247] + "W" + first[248:]
    fix, fix_pos = edit(correction, edits)
    corrected, _ = projection(fix, rank, fix_pos)
    assert corrected == tape(EVIDENCE / "UPWPR-only.projection.txt")
    raw_same_rank = projection(first, rank)[0]
    cold_raw_same_rank = projection(cold, rank)[0]
    cold_omit_w = edit(cold, (4, 4, 2))[0]
    return {
        "recorded_preferred": (wire, best, pos),
        "cold_same_edit": (cold_wire, cold_plain, cold_pos),
        "first_raw_same_rank": (first, raw_same_rank, None),
        "cold_raw_same_rank": (cold, cold_raw_same_rank, None),
        "cold_omit_w": (cold_omit_w, projection(cold_omit_w, rank)[0], None),
        "first_W_only": (fix, corrected, None),
    }


def spans():
    _, best, trace = verified()["recorded_preferred"]
    previous = 0
    for row in records(EVIDENCE / "frozen-spans.tsv"):
        start, end = int(row["start"]), int(row["end"])
        assert start == previous + 1 and row["literal"] == best[previous:end]
        yield str(start), row, trace[previous:end]
        previous = end
    assert previous == len(best)


def mechanical():
    for label, row, trace in spans():
        units = [(str(source) if source is not None else f"supplied-at-{int(label) + i}",
                  None if c == "?" else c) for i, (source, c) in enumerate(zip(trace, row["literal"]))]
        yield label, [units]


def reading():
    result = {}
    for label, row, _ in spans():
        status = row["assessment"]
        if status in {"exact", "exact_transmitted_spelling"}:
            assert row["editorial_latin"] == row["literal"]
            result[label] = row["literal"]
        elif status == "restored":
            result[label] = f"[{row['editorial_latin']}]"
        else:
            assert status in {"separator", "unresolved"}
            result[label] = "#" * len(row["literal"])
    return result


def print_transfer():
    best = verified()["recorded_preferred"][1]
    cold, positions = verified()["cold_same_edit"][1:]
    print("plain_offset\tprinted_offset\tfirst\tcold")
    for i, (a, b, source) in enumerate(zip(best, cold, positions), 1):
        if a != b:
            print(i, source, a, b, sep="\t")


def score(text, table):
    state, value = 27 ** 3 - 1, 0.0
    for char in text:
        i = state * 27 + (26 if char == "?" else ord(char) - 65)
        value += table[i]
        state = i % (27 ** 3)
    return value / len(text)


def verify_model(path):
    table = array("f", path.read_bytes())
    assert len(table) == 27 ** 4 and sys.byteorder == "little"
    rank, _, first, _, streams = inputs()
    alternatives = []
    for a, b, c in product(range(5), range(5), range(6)):
        candidate, ids = edit(first, (a, b, c))
        plain, _ = projection(candidate, rank, ids)
        alternatives.append((score(plain, table), a, b, c, plain))
    alternatives.sort(reverse=True)
    archived = [(float(s), int(a), int(b), int(c), p)
                for s, a, b, c, p in fit_rows("edit-layouts")]
    assert alternatives == archived and len(alternatives) == 150
    stable = sum(len(set(col)) == 1 for col in zip(*(row[-1] for row in archived)))
    assert stable == 423
    print(f"150 fixed-rank alternatives, {stable}/438 invariant projected positions.")
    for file in ("reval", "revaldeep"):
        for name, trial, width, saved_score, saved_rank, plain in fit_rows(file):
            ranks = list(map(int, saved_rank.split(",")))
            assert sorted(ranks) == list(range(int(width)))
            inverse = "".join(plain[i::len(ranks)] for i in sorted(range(len(ranks)), key=ranks.__getitem__))
            tape0, _ = streams[name]
            assert Counter(inverse) == Counter(tape0)
            assert all((a == "?") == (b == "?") for a, b in zip(inverse, tape0))
            assert abs(score(plain, table) - float(saved_score)) < 7e-6
            if trial == "0":
                assert inverse == tape0
    print("All 244 recorded scores, letter inventories and mask positions checked.")
    print("variant\tcells\tmasks\tfixed_rank_score\tprojection")
    for label, (wire, text, _) in verified().items():
        print(label, len(wire), wire.count("?"), f"{score(text, table):.9f}", text, sep="\t")


def main():
    parser = ArgumentParser(description=__doc__)
    opts = parser.add_mutually_exclusive_group()
    opts.add_argument("--streams", type=Path)
    opts.add_argument("--model", type=Path)
    opts.add_argument("--transfer", action="store_true")
    opts.add_argument("--projections", action="store_true")
    args = parser.parse_args()
    data = verified()
    if args.streams:
        args.streams.mkdir()
        for name, (wire, _) in inputs()[-1].items():
            (args.streams / f"{name}.txt").write_bytes((wire + "\n").encode("ascii"))
    elif args.model:
        verify_model(args.model)
    elif args.transfer:
        print_transfer()
    elif args.projections:
        for label, (_, text, _) in data.items():
            print(label, text, sep="\t")
    else:
        print("Two 437-position transcriptions. Six differing cells, including three mask differences.")
        print("438-position preferred reconstruction. Two supplied masks and one omitted observed position.")
        print("The unchanged transfer to the cold transcript changes five projected cells.")
        print("Frozen spans:", dict(Counter(r["assessment"] for _, r, _ in spans())))


if __name__ == "__main__":
    main()
