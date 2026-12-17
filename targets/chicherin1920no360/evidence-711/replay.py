"""Reproduce the 711 literal miss, conditional layouts and original shuffled-order controls."""

import argparse
from array import array
from ast import literal_eval
import csv
from functools import partial
from hashlib import sha256
from heapq import nlargest
from itertools import product
import json
from pathlib import Path
import random
import subprocess
import sys


HERE = Path(__file__).resolve().parent
EVIDENCE = HERE / "evidence"
SEARCH = EVIDENCE / "search"
MODEL = HERE / "model"
GLYPHS = {ch: i for i, ch in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ?")}
CHANGED_GROUPS = (11, 14, 22, 25)  # zero-based
INSERT = "?????"


def text(path):
    return path.read_text(encoding="utf-8").strip()


def tsv(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def check_hashes(manifest, root):
    for line in text(manifest).splitlines():
        digest, name = line.split(maxsplit=1)
        actual = sha256((root / name).read_bytes()).hexdigest()
        assert actual == digest, (name, digest, actual)


def wire_order(length, ranks):
    return sorted(range(length), key=lambda i: (ranks[i % len(ranks)], i))


def project(wire, order):
    assert len(wire) == len(order)
    result = [""] * len(order)
    for cell, glyph in zip(order, wire):
        result[cell] = glyph
    projection = "".join(result)
    assert "".join(projection[cell] for cell in order) == wire
    return projection


def score(projection, weights):
    state, total = 19682, 0.0
    for glyph in projection:
        index = state * 27 + GLYPHS[glyph]
        total += weights[index]
        state = index % 19683
    return total / len(projection)


def options(group):
    if len(group) == 5:
        return (group,)
    if len(group) == 6:
        return sorted({group[:j] + group[j + 1:] for j in range(6)})
    assert len(group) == 4
    return tuple(group[:j] + "?" + group[j:] for j in range(5))


def layouts(groups):
    assert len(groups) == 72 and groups[-1] == "UMSI"
    for variants in product(*(options(group) for group in groups[:-1])):
        body = "".join(variants)
        assert len(body) == 355
        edits = tuple(variants[i] for i in CHANGED_GROUPS)
        for gap in range(0, 360, 5):
            yield body[:gap] + INSERT + body[gap:] + groups[-1], gap, edits


def load_evidence():
    first = text(EVIDENCE / "first/rows.txt").split()
    cold = text(EVIDENCE / "cold/711.rows").split()
    first_wire, cold_wire = "".join(first), "".join(cold)
    assert first_wire == text(EVIDENCE / "first/6692.txt") and first_wire.count("?") == 5
    assert cold_wire == text(EVIDENCE / "cold/711.txt") and cold_wire.count("?") == 3
    assert len(first_wire) == len(cold_wire) == 361 and len(first) == len(cold) == 72
    assert set(first_wire) | set(cold_wire) <= set(GLYPHS)
    assert [(i, a, b) for i, (a, b) in enumerate(zip(first_wire, cold_wire), 1) if a != b] == [
        (115, "?", "L"), (253, "?", "A"), (286, "O", "E")]
    assert [r["raw"] for r in tsv(EVIDENCE / "first/groups.tsv")] == first
    assert " ".join(r["literal"] for r in tsv(EVIDENCE / "cold/rows.tsv")).split() == cold
    raw_rows = text(EVIDENCE / "first/rows.txt").splitlines()
    assert [len(row.split()) for row in raw_rows] == [4, 10, 11, 10, 10, 11, 10, 6]
    assert first[67:69] == cold[67:69] == ["SRXRR", "EMSEV"]

    key = json.loads(text(EVIDENCE / "key-360.json"))
    ranks = key["wire_block_for_each_plain_column_zero_based"]
    assert len(ranks) == key["width"] == 24 and sorted(ranks) == list(range(24))
    return first, cold, ranks


def literal_trials(first, ranks, measure):
    """Recreate the earlier direct and unstructured three-position searches."""
    wire = "".join(first)
    order = wire_order(len(wire), ranks)
    plain = project(wire, order)
    reference = text(SEARCH / "next-6692-065525da.log").splitlines()
    assert reference[0] == "6692 361 5"
    _, value, recorded = reference[1].split()
    assert plain == recorded and measure(plain) == float(value)

    rng = random.Random(6692)
    controls = []
    for _ in range(999):
        permuted = ranks[:]
        rng.shuffle(permuted)
        letters = [c for c in wire if c != "?"]
        rng.shuffle(letters)
        shuffled = iter(letters)
        mask_kept = "".join(next(shuffled) if c != "?" else "?" for c in wire)
        controls.append((measure(project(wire, wire_order(len(wire), permuted))),
                         measure(project(mask_kept, order))))
    saved_controls = [tuple(map(float, row.split("\t"))) for row in
                      text(SEARCH / "next-6692-065525da.tsv").splitlines()]
    assert controls == saved_controls
    maxima = list(map(max, zip(*controls)))
    assert maxima == literal_eval(reference[2].removeprefix("null max "))

    def moved():
        for gap in range(len(wire) + 1):
            candidate = project(wire[:gap] + "???" + wire[gap:], wire_order(364, ranks))
            yield measure(candidate), gap, candidate

    single = max(moved())
    assert single == literal_eval(reference[3].removeprefix("fitted "))
    print(f"Literal 361 positions: {float(value):.9f}; 999 + 999 direct controls match.")
    print(f"Single three-mask insertion: {single[0]:.9f} at offset {single[1]}; all 362 offsets tested.")


def layout_trials(first, ranks, measure, work):
    frame = work / "frame711.txt"
    order = wire_order(364, ranks)
    with frame.open("w", encoding="ascii", newline="\n") as output:
        print(364, len(ranks), 43200, *ranks, file=output)

        def evaluated():
            for wire, gap, edits in layouts(first):
                assert len(wire) == len(order)
                print(wire, file=output)
                plain = project(wire, order)
                yield measure(plain), gap, *edits, plain

        top = nlargest(30, evaluated())
    check_hashes(SEARCH / "frame.sha256", work)
    result = "".join("\t".join(map(str, row)) + "\n" for row in top)
    (work / "fit711.tsv").write_bytes(result.encode("ascii"))
    assert (work / "fit711.tsv").read_bytes() == (SEARCH / "fit711.tsv").read_bytes()
    assert {row[1] for row in top} == {340}
    variable = [i for i, letters in enumerate(zip(*(row[-1] for row in top)), 1) if len(set(letters)) > 1]
    assert variable == [192, 194, 221, 243, 245, 269, 291, 293, 315, 317, 339]
    assert [order[i] + 1 for i in range(340, 345)] == [151, 175, 199, 223, 247]
    print(f"43,200 retained layouts reproduce the historical frame and 30 leading rows: {top[0][0]:.9f}.")
    print("Best 30 share gap 340; 11 projection positions vary.")
    return top[0]


def order_controls(work):
    subprocess.run(["clang++", "-O3", "-std=c++17", str(SEARCH / "controls.cpp"),
                    "-o", str(work / "controls")], check=True)
    result = work / "frame711.tsv"
    with result.open("wb") as output:
        subprocess.run([str(work / "controls"), str(work / "marginal.bin"), str(work / "frame711.txt")],
                       check=True, stdout=output)
    assert result.read_bytes() == (SEARCH / "frame711.tsv").read_bytes()
    rows = [(int(index), float(value), int(layout)) for index, value, layout in
            (line.split("\t") for line in text(result).splitlines())]
    assert [row[0] for row in rows] == list(range(100)) and rows[0] == (0, 1.23936, 4604)
    assert all(0 <= row[2] < 43200 for row in rows)
    trial, value, layout = max(rows[1:], key=lambda row: row[1])
    assert (trial, value, layout) == (9, -0.300137, 2587)
    print(f"All 99 shuffled-order maxima and their trial layouts match. Best shuffle {value:.6f}, trial {trial}.")


def variant_trials(first, cold, ranks, measure, winner, work):
    _, saved_gap, *saved_edits, pinned_projection = winner
    edits = dict(zip(CHANGED_GROUPS, saved_edits))
    assert edits == {11: "IN?QN", 14: "VA?TX", 22: "DSSJ?", 25: "TSMOE"}
    assert saved_gap == 340
    cases = [
        ("earlier-ink", first, {}, None),
        ("cold-ink", cold, {}, None),
        ("earlier-recorded", first, edits, saved_gap),
        ("cold-recorded", cold, edits, saved_gap),
        ("cold-delete-INN-strike", cold, {**edits, 11: "INNQN"}, saved_gap),
        ("cold-delete-DSSJ-final-strike", cold, {**edits, 22: "DSSJL"}, saved_gap),
        ("cold-delete-both-strikes", cold, {**edits, 11: "INNQN", 22: "DSSJL"}, saved_gap),
        ("cold-VATX-pad-start", cold, {**edits, 14: "?VATX"}, saved_gap),
        ("cold-VATX-pad-end", cold, {**edits, 14: "VATX?"}, saved_gap),
        ("cold-TSMOEM-delete-T", cold, {**edits, 25: "SMOEM"}, saved_gap),
        ("cold-normalized-no-group-gap", cold, edits, None),
        ("cold-move-gap-one-group-left", cold, edits, 335),
        ("cold-move-gap-one-group-right", cold, edits, 345),
    ]
    tabpath = work / "ink-alternatives.tsv"
    agreements = {}
    cold_reference = ""
    with tabpath.open("w", encoding="ascii", newline="") as output:
        table = csv.writer(output, delimiter="\t", lineterminator="\n")
        table.writerow(["case", "positions", "masks", "score", "gap_after", "projection"])
        for tag, groups, changes, gap in cases:
            wire = "".join(changes.get(i, group) for i, group in enumerate(groups))
            if gap is not None:
                assert len(wire) == 359
                wire = wire[:gap] + INSERT + wire[gap:]
            plain = project(wire, wire_order(len(wire), ranks))
            table.writerow([tag, len(wire), wire.count("?"), f"{measure(plain):.9f}", gap, plain])
            if tag in ("cold-recorded", "cold-delete-DSSJ-final-strike"):
                agreements[tag] = sum(a == b for a, b in zip(pinned_projection, plain))
            if tag == "cold-recorded":
                cold_reference = plain
    assert tabpath.read_bytes() == (SEARCH / "ink-alternatives.tsv").read_bytes()
    assert agreements == {"cold-recorded": 362, "cold-delete-DSSJ-final-strike": 361}
    assert (EVIDENCE / "reading/source-line.frozen.tsv").read_text().rstrip("\n").split("\t") == list(map(str, winner))
    assert text(EVIDENCE / "reading/projection.frozen.txt") == pinned_projection
    spans = tsv(EVIDENCE / "reading/spans.frozen.tsv")
    cursor = 0
    for row in spans:
        start, end = int(row["start"]), int(row["end"])
        assert start == cursor + 1 and row["literal"] == pinned_projection[start - 1:end]
        cursor = end
    assert cursor == len(pinned_projection) == 364
    for row in tsv(EVIDENCE / "cold/phrases.tsv"):
        assert row["projection"] == cold_reference[int(row["start"]) - 1:int(row["end"])]
    print("13 both-ink variants and all 364 bilingual ledger positions reproduce.")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("repo", type=Path, help="local cyphersolver tree with the 19 frozen model inputs")
    cli.add_argument("work", type=Path, help="new output directory outside this supplement")
    args = cli.parse_args()
    repo, work = args.repo.resolve(), args.work.resolve()
    assert HERE not in (work, *work.parents)
    assert sys.byteorder == "little"
    work.mkdir()
    check_hashes(EVIDENCE / "key-360.sha256", EVIDENCE)
    for witness in ("first", "cold"):
        folder = EVIDENCE / witness
        check_hashes(folder / "SHA256SUMS", folder)
    check_hashes(EVIDENCE / "reading/COLD_FREEZE.sha256", EVIDENCE / "reading")
    check_hashes(MODEL / "source-hashes.txt", repo)
    subprocess.run([sys.executable, "-IB", str(MODEL / "model.py"), str(repo), str(work / "marginal.bin")],
                   check=True)
    check_hashes(MODEL / "model-hash.txt", work)
    weights = array("f")
    weights.frombytes((work / "marginal.bin").read_bytes())
    assert len(weights) == 27**4
    measure = partial(score, weights=weights)
    first, cold, ranks = load_evidence()
    literal_trials(first, ranks, measure)
    winner = layout_trials(first, ranks, measure, work)
    order_controls(work)
    variant_trials(first, cold, ranks, measure, winner, work)


if __name__ == "__main__":
    main()
