"""Rescore the archived trials and recompute the fixed-key collation grid for dispatch 468."""
import argparse
from array import array
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from refit import RUNS
from replay import COLL, SPECS, check, fixed_data, frame, project, records, slots, text


def score(value, weights):
    prefix = 27**3 - 1
    total = 0.0
    for glyph in value:
        prefix = 27 * prefix + code(glyph)
        total += weights[prefix]
        prefix %= 27**3
    return total / len(value)


def code(glyph):
    return 26 if glyph == "?" else ord(glyph) - ord("A")


def archive_trials(weights):
    for name, _, row_count in RUNS:
        trials = records(f"recovery/{name}.tsv")
        jobs = {}
        for row in text(f"recovery/{name}.jobs").splitlines():
            tag, low, high, size, _, _, *change = row.split()
            for width in range(int(low), int(high) + 1):
                for trial in range(int(size) + 1):
                    jobs[(tag, trial, width)] = int(change[0]) if change else 0
        seen = set()
        for tag, trial, width, recorded, order, projection, *offsets in trials:
            trial, width = int(trial), int(width)
            triad = (tag, trial, width)
            assert triad not in seen
            seen.add(triad)
            delta = jobs[triad]
            rank = [int(i) for i in order.split(",")]
            assert len(rank) == width
            wire = "".join(projection[i] for i in slots(len(projection), rank))
            raw = text(f"recovery/streams/{tag}.txt")
            if offsets:
                offset, = map(int, offsets)
                assert offset % 5 == 0
                normalized = raw[:offset] + "?" * max(0, delta) + raw[offset + max(0, -delta):]
            else:
                normalized = raw
            assert len(normalized) == len(wire) == len(raw) + delta
            assert [i for i, c in enumerate(wire) if c == "?"] == [i for i, c in enumerate(normalized) if c == "?"]
            if delta >= 0:
                assert Counter(wire) == Counter(normalized)
            else:
                assert not Counter(wire) - Counter(raw)
            if trial == 0:
                assert wire == normalized
            assert abs(score(projection, weights) - float(recorded)) < 6e-6, triad
        assert len(trials) == row_count and seen == set(jobs)
        print(f"{name}: reversed and rescored {row_count} archived trials.")
    for name, wire in (("deep", "468"),):
        _, stem, job, _, width, _ = SPECS[wire]
        relevant = [r for r in records(f"recovery/{name}.tsv") if r[0] == job]
        assert sorted(int(r[1]) for r in relevant) == list(range(40))
        winner, = (r for r in relevant if r[1] == "0")
        rank, _, _, projection, *_ = fixed_data(wire)
        assert winner[2] == str(width) and winner[4] == ",".join(map(str, rank)) and winner[5] == projection
        if wire == "467":
            assert stem == "6695.revised" and winner[6] == "295"
        null = max(score(r[5], weights) for r in relevant if r[1] != "0")
        print(f"{wire}: preferred fit {score(projection, weights):.8f}; maximum of 39 refits {null:.8f}.")


def collation(wire, weights, table, hash_for, output):
    rank, _, archival_wire, _, options, _, _ = fixed_data(wire)
    order = slots(len(archival_wire), rank)
    offsets = []
    inverse = {}
    cursor = 0
    for group, branches in enumerate(options):
        size = len(branches[0])
        assert {len(branch) for branch in branches} == {size}
        if len(branches) > 1:
            key = len(offsets)
            offsets.append(group)
            for h in range(size):
                inverse[order[cursor + h]] = (key, h)
        cursor += size
    assert cursor == len(archival_wire)
    grid = tuple(len(options[group]) for group in offsets)
    values = np.zeros(grid, dtype=np.float64)
    baseline = "".join(o[0 if wire == "467" else -1] for o in options)
    plain = project(baseline, rank)
    assert plain == text(f"{COLL}/{wire}.compared.txt")
    for end in range(len(plain)):
        indices = range(end - 3, end + 1)
        if not any(i in inverse for i in indices):
            continue
        patched = 0
        original = 0
        for i in indices:
            old = code(plain[i]) if i >= 0 else 26
            original = original * 27 + old
            if i in inverse:
                axis, index = inverse[i]
                values_at_index = np.asarray([code(branch[index]) for branch in options[offsets[axis]]], dtype=np.int32)
                shape = [1] * len(grid)
                shape[axis] = len(values_at_index)
                patched = patched * 27 + values_at_index.reshape(shape)
            else:
                patched = patched * 27 + old
        values += table[patched].astype(np.float64) - float(table[original])
    values /= len(plain)
    values += score(plain, weights)
    flattened = values.flatten()
    binary = flattened.astype("<f8").tobytes()
    assert sha256(binary).hexdigest() == hash_for[f"{wire}.scores.bin"], wire
    if output is not None:
        (output / f"{wire}.scores.bin").write_bytes(binary)
    top = np.argsort(-flattened, kind="stable")[:60]
    expected = records(f"{COLL}/{wire}.variants.tsv")
    projected = []
    for i, (index, row) in enumerate(zip(top, expected), 1):
        choice = tuple(int(n) for n in np.unravel_index(index, grid))
        assert choice == tuple(int(n) for n in re.findall(r"np.int64\((\d+)\)", row[2]))
        candidate = project("".join(frame(options, choice)), rank)
        assert row[0] == str(i) and row[1] == f"{flattened[index]:.8f}" and row[3] == candidate
        assert abs(score(candidate, weights) - flattened[index]) < 1e-7
        projected.append(candidate)
    assert len(projected) == len(expected) == 60 and projected[0] == text(f"{COLL}/{wire}.best.txt")
    stable = sum(len(set(letters)) == 1 for letters in zip(*projected))
    print(f"{wire}: all {len(flattened)} fixed-rank layouts agree with the archived grid digest. "
          f"Top 60 ranks, scores and outputs match; {stable}/{len(plain)} projected cells are common.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--grid-output", type=Path)
    args = parser.parse_args()
    if args.grid_output:
        args.grid_output.mkdir()
    binary = args.model.read_bytes()
    assert sha256(binary).hexdigest() == text("recovery/model-hash.txt").split()[0]
    weights = array("f")
    weights.frombytes(binary)
    if sys.byteorder != "little":
        weights.byteswap()
    table = np.frombuffer(binary, dtype="<f4")
    check()
    archive_trials(weights)
    expected = dict(line.split(maxsplit=1)[::-1] for line in text(f"{COLL}/grid-hashes.txt").splitlines())
    for wire in SPECS:
        collation(wire, weights, table, expected, args.grid_output)


if __name__ == "__main__":
    main()
