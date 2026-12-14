"""Replay the literal and fitted 10453 projections and audit the control records."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
import json
from math import isclose
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODEL_SHA256 = "652fda4e9fc7105b1afcfc4b7ab52ef19d8b476171c51a4e52efc3ed791bcb0c"
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ?"
FLOOR = 0.35


def text(name):
    return (ROOT / name).read_text(encoding="utf-8").strip()


def table(name, header=False):
    with (ROOT / "evidence" / name).open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader if header else csv.reader
        return list(reader(handle, delimiter="\t"))


def check_hashes():
    for line in text("SHA256SUMS").splitlines():
        expected, name = line.split(maxsplit=1)
        assert sha256((ROOT / name).read_bytes()).hexdigest() == expected, name


def normalize(groups, offset):
    normalized = []
    for group in groups[:-1]:
        difference = 5 - len(group)
        if difference >= 0:
            normalized.append(group[:offset] + "?" * difference + group[offset:])
        else:
            normalized.append(group[:offset] + group[offset - difference:])
    return normalized + groups[-1:]


def collations():
    records = table("4075-groups.tsv", header=True)
    physical = table("4075-literal.tsv", header=True)
    assert [group["literal"] for group in records] == [
        group for row in physical for group in row["physical_groups"].split()
    ]
    literal = [group["working"] for group in records]
    assert len(literal) == 77 and literal[45] == ""
    assert records[45]["literal"] == "---"
    raw = "".join(literal)
    assert raw == text("ciphertext.txt") and (len(raw), raw.count("?")) == (375, 18)
    earlier = text("evidence/4075-earlier.rows").upper().split()
    assert len(earlier) == 77 and earlier[45] == "---"
    alpha = [(a, b) for a, b in zip(earlier, literal) if a != "---"]
    assert sum(a == b for a, b in alpha) == 20
    known = [(x, y) for a, b in alpha if len(a) == len(b)
             for x, y in zip(a, b) if "?" not in (x, y)]
    assert (sum(x == y for x, y in known), len(known)) == (281, 337)
    tail = text("evidence/5068.rows").upper().split()
    start = literal.index("CTARO")
    assert start == 38 and len(tail) == len(literal) - start
    assert table("witness-alignment.tsv") == [
        [str(i), a, b] for i, (a, b) in enumerate(zip(literal[start:], tail), start + 1)
    ]
    tapes = {
        "parallel0": "".join(normalize(literal[:start] + tail, 0)),
        "cold0": "".join(normalize(literal, 0)),
    }
    reviewed = literal.copy()
    for index, signs in ((6, "IHSSR"), (8, "ZYXDPS"), (21, "OOBRU"), (42, "SM?Z")):
        reviewed[index] = signs
    for offset in (0, 4):
        base = normalize(reviewed, offset)
        alt = normalize(tail, offset)
        joined = ["".join(a if a == b or b == "?" else b if a == "?" else "?"
                          for a, b in zip(left, right))
                  for left, right in zip(base[start:], alt)]
        for name, groups in (("joined", joined), ("5068", alt), ("4075", base[start:])):
            tapes[f"{name}-{offset}"] = "".join(base[:start] + groups)
    assert all(len(wire) == 383 and set(wire) <= set(ALPHABET) for wire in tapes.values())
    assert tapes == json.loads(text("evidence/alignments.json"))
    return raw, tapes


def insert_masks(wire, boundaries, count=5):
    pieces = []
    start = 0
    for end in boundaries:
        assert 0 <= start <= end <= len(wire)
        pieces.extend((wire[start:end], "?" * count))
        start = end
    return "".join(pieces) + wire[start:]


def project(wire, rank):
    assert sorted(rank) == list(range(len(rank)))
    order = sorted(range(len(wire)), key=lambda i: (rank[i % len(rank)], i))
    plain = [""] * len(wire)
    for i, sign in zip(order, wire):
        plain[i] = sign
    assert "".join(plain[i] for i in order) == wire
    return "".join(plain)


def old_nulls(tapes):
    draws = {name: [] for name in tapes}
    for name, trial, rank_null, letter_null in table("10453-fixed-order-nulls.tsv"):
        draws[name].append((int(trial), float(rank_null), float(letter_null)))
    for rows in draws.values():
        assert [row[0] for row in rows] == list(range(1, 1000))
    return draws


def compare_projections():
    raw, tapes = collations()
    spec = json.loads(text("key.json"))
    field = "wire_block_for_each_plain_column_zero_based"
    rank = spec[field]
    rank551 = spec["comparison_551"][field]
    assert len(rank) == len(rank551) == spec["width"] == 22
    rotated = rank551[-3:] + rank551[:-3]
    assert sum(a == b for a, b in zip(rank, rotated)) == 16
    wire = tapes[spec["alignment"]]
    assert wire.count("?") == spec["masked_in_normalized_witness"] == 24
    assert project(raw, rank) == text("evidence/literal-4075-projection.txt")
    assert project(wire, rank) == text("evidence/unexpanded-parallel0-projection.txt")

    fits = {}
    for name, alignment, width, score, end, published in table("10453-fixed-order.tsv"):
        assert name == "6677" and int(width) == len(rank)
        assert project(insert_masks(tapes[alignment], [int(end)] * 11), rank) == published
        fits[alignment] = (float(score), int(end), published)
    score, end, earlier = fits["parallel0"]
    recovered = next(row for row in table("10453-final-search.tsv") if row[:2] == ["6677parallel0", "0"])
    assert recovered[3:] == ["0.373234", ",".join(map(str, rank)), earlier, str(end)]
    assert round(score, 6) == float(recovered[3]) > FLOOR
    assert spec["hypothetical_insertions"]["after_unexpanded_positions"] == [end] * 11
    assert earlier == text("decryption.txt")

    transfer = {}
    nulls = {name: {} for name in tapes}
    for alignment, trial, result, encoded, projection in table("551-gap-search.tsv"):
        trial_id = int(trial)
        positions = [int(n) for n in encoded.strip(",").split(",")]
        assert len(positions) == 11 and all(p % 5 == 0 for p in positions)
        assert (len(projection), projection.count("?")) == (438, tapes[alignment].count("?") + 55)
        assert Counter(projection) == Counter(tapes[alignment] + "?" * 55)
        if trial_id == 0:
            assert alignment not in transfer
            assert project(insert_masks(tapes[alignment], positions), rank551) == projection
            transfer[alignment] = (float(result), positions, projection)
        else:
            assert trial_id not in nulls[alignment]
            nulls[alignment][trial_id] = float(result)
    assert fits.keys() == transfer.keys() == tapes.keys()
    assert all(set(draws) == set(range(1, 100)) for draws in nulls.values())
    score551, positions, borrowed = transfer["parallel0"]
    assert max(row[0] for row in transfer.values()) == score551 == 0.348223 < FLOOR
    assert score551 > max(nulls["parallel0"].values()) == -0.00698029
    assert spec["comparison_551"]["hypothetical_insertions"]["after_unexpanded_positions"] == positions
    assert borrowed == text("evidence/fitted-551-projection.txt")
    assert all((len(p), p.count("?")) == (spec["alignment_positions"], spec["masked_positions"]) == (438, 79)
               for p in (earlier, borrowed))
    for row in table("fragment-spans.tsv", header=True):
        for side, plain in (("10453", earlier), ("551", borrowed)):
            first = int(row[side + "_start"])
            last = int(row[side + "_end"])
            assert plain[first - 1:last] == row[side + "_literal"], row
    controls = old_nulls(tapes)
    best_order = max(row[1] for row in controls["parallel0"])
    best_letters = max(row[2] for row in controls["parallel0"])
    assert round(best_order, 6) == -0.231360 and round(best_letters, 6) == -0.237901
    assert score > max(best_order, best_letters)

    print("4075 cold ink: 375 positions, 18 masks. Two transcriptions agree on 281/337 mutually legible positions in equal-length groups.")
    print("Unexpanded paired alignment: 383 positions, 24 masks. Both fitted projections: 438 positions, 79 masks.")
    print(f"551 transfer: {score551:.6f}, below {FLOOR:.2f}. Highest of 99 paired-alignment shuffled orders: {max(nulls['parallel0'].values()):.8f}.")
    print(f"10453 retrospective fit: {score:.6f}. Fixed-order comparison maxima (999 each): {best_order:.6f} ranks, {best_letters:.6f} letters.")
    print("All four saved projections, eight alignments, ten fragment coordinates and archived control counts reproduced.")
    return tapes, fits, transfer, controls, rank


def check_model(path, tapes, fits, transfer, controls, rank):
    """Recompute fixed-order placement scores, both nulls and the eight 551 projections."""
    import numpy as np

    assert sha256(path.read_bytes()).hexdigest() == MODEL_SHA256
    model = np.fromfile(path, dtype="<f4")

    def lookup(rows):
        run = np.pad(rows, ((0, 0), (3, 0)), constant_values=26)
        indices = (run[:, :-3] * 27 + run[:, 1:-2]) * 27**2 + run[:, 2:-1] * 27 + run[:, 3:]
        return model[indices].sum(axis=1, dtype=np.float64) / rows.shape[1]

    def letters(wire):
        return np.array([ALPHABET.index(sign) for sign in wire], dtype=np.int32)

    def indices(ranks):
        order = np.argsort(ranks, axis=1)
        widths = 19 + (order < 20)
        starts = np.take_along_axis(widths.cumsum(axis=1) - widths, ranks, axis=1)
        pos = np.arange(438)
        return starts[:, pos % 22] + pos // 22

    rng = np.random.default_rng(667710453)
    permuted = rng.permuted(np.tile(np.arange(22), (999, 1)), axis=1)
    rank_indices = indices(np.array([rank]))[0]
    null_indices = indices(permuted)
    for name, wire in tapes.items():
        ink = letters(wire)
        visible = ink != 26
        shuffles = np.tile(ink, (999, 1))
        shuffles[:, visible] = np.random.default_rng(6711313).permuted(shuffles[:, visible], axis=1)
        rank_max = np.full(999, -100.0)
        ink_max = rank_max.copy()
        observed = []
        for end in range(0, 384, 5):
            padded = np.r_[ink[:end], np.full(55, 26, dtype=np.int32), ink[end:]]
            observed.append(lookup(padded[rank_indices][None, :])[0])
            rank_max = np.maximum(rank_max, lookup(padded[null_indices]))
            mask_column = np.full((999, 55), 26, dtype=np.int32)
            padded_shuffles = np.column_stack((shuffles[:, :end], mask_column, shuffles[:, end:]))
            ink_max = np.maximum(ink_max, lookup(padded_shuffles[:, rank_indices]))
        best = int(np.argmax(observed))
        assert best * 5 == fits[name][1]
        assert isclose(observed[best], fits[name][0], abs_tol=1e-10)
        assert np.allclose(np.column_stack((rank_max, ink_max)), np.array(controls[name])[:, 1:],
                           rtol=0, atol=1e-10)
        score, _, selected = transfer[name]
        assert isclose(float(lookup(letters(selected)[None, :])[0]), score, abs_tol=0.00000051)
    print("Original model: eight sets of fixed-order scores and all 15,984 fixed-order null scores regenerated.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, help="original marginal.bin (requires NumPy)")
    args = parser.parse_args()
    check_hashes()
    facts = compare_projections()
    if args.model:
        check_model(args.model, *facts)


if __name__ == "__main__":
    main()
