"""Verify archived fits and rescore all three manuscript strips with a regenerated model."""
import argparse
from array import array
from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path
import random
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from replay import FIT, OFFSET, STRIP_LENGTH, check, inject, load, slots, strips, tsv


def glyph_index(glyph):
    return 26 if glyph == "?" else ord(glyph) - 65


def score(plain, weights):
    tail = 27**3 - 1
    value = 0
    for glyph in plain:
        index = 27 * tail + glyph_index(glyph)
        value += weights[index]
        tail = index % 27**3
    return value / len(plain)


def verify_trials(weights, plain, fixed_rank):
    summary = [("job_set", "input", "width", "raw_score_per_cell", "shuffle_max_at_width",
                "shuffles_at_width", "working_gap_after", "frame_slots")]
    for name in ("wires", "wiresv", "pair395"):
        by_label = {}
        jobs = [line.split() for line in (HERE / f"{name}.jobs").read_text().splitlines()]
        add_by_label = {parts[0]: int(parts[6]) if len(parts) == 7 else 0 for parts in jobs}
        with (HERE / f"{name}.tsv").open() as source:
            for label, trial, width, reported, ranks, projection, *extra in csv.reader(source, delimiter="\t"):
                n = int(width)
                trial_rank = [int(i) for i in ranks.split(",")]
                assert sorted(trial_rank) == list(range(n))
                tape = load(HERE / f"streams/{label}.txt")
                gap = int(extra[0]) if extra else 0
                expected = inject(tape, gap, "?" * add_by_label[label])
                unprojected = "".join(projection[i] for i in slots(len(projection), trial_rank))
                exact_score = score(projection, weights)
                assert abs(float(reported) - exact_score) < 6e-6
                assert Counter(unprojected) == Counter(expected)
                assert [i for i, c in enumerate(unprojected) if c == "?"] == [
                    i for i, c in enumerate(expected) if c == "?"]
                if trial == "0":
                    assert unprojected == expected
                    if name == "pair395":
                        assert n == 31 and trial_rank == fixed_rank and projection == plain and gap == OFFSET
                    elif name == "wiresv" and label != "395raw" and n == 31:
                        assert trial_rank == fixed_rank and gap == OFFSET
                by_label.setdefault(label, []).append((int(trial), n, exact_score, gap, len(expected)))
        for label, trials in sorted(by_label.items()):
            _, n, raw_score, gap, size = max((row for row in trials if row[0] == 0), key=lambda row: row[2])
            shuffles = [row[2] for row in trials if row[0] and row[1] == n]
            summary.append((name, label, n, f"{raw_score:.8f}", f"{max(shuffles):.8f}", len(shuffles),
                            gap if name != "wires" else "", size))
    return tsv(summary)


def test_strip(plain, strip, positions, weights):
    base = [glyph_index(glyph) for glyph in plain]

    def transfer(candidate):
        codes = base.copy()
        for p, glyph in zip(positions, candidate):
            codes[p] = glyph
        return codes

    def points(codes):
        total = 0
        for p in positions:
            for j in range(p, p + 4):
                a, b, c, d = codes[j - 3:j + 1]
                total += weights[((a * 27 + b) * 27 + c) * 27 + d]
        return total

    original = [glyph_index(glyph) for glyph in strip]
    actual = transfer(original)
    observed = points(actual)
    rng = random.Random(19201028)
    pool = [c for c in original if c != 26]
    perms = []
    for _ in range(9999):
        rng.shuffle(pool)
        shuffled = iter(pool)
        perms.append(points(transfer([next(shuffled) if c != 26 else 26 for c in original])))
    shifts = [points(transfer(original[i:] + original[:i])) for i in range(1, STRIP_LENGTH)]
    records = tsv((name, i, f"{value:.8f}") for name, entries in (("permutation", perms), ("shift", shifts))
                  for i, value in enumerate(entries, 1))
    transferred = "".join(chr(65 + c) if c != 26 else "?" for c in actual)
    stats = (len(pool), f"{points(base):.8f}", f"{observed:.8f}", f"{sorted(perms)[9899]:.8f}",
             f"{max(perms):.8f}", sum(c >= observed for c in perms), f"{max(shifts):.8f}",
             sum(c >= observed for c in shifts), f"{score(transferred, weights):.8f}")
    return stats, records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--write-summary", action="store_true")
    args = parser.parse_args()
    data = args.model.read_bytes()
    assert sha256(data).hexdigest() == load(HERE / "model-hash.txt").split()[0]
    weights = array("f")
    weights.frombytes(data)
    if sys.byteorder == "big":
        weights.byteswap()
    assert len(weights) == 27**4
    _, hand, _, rank, _, plain = check()
    results = {"fit-summary.tsv": verify_trials(weights, plain, rank)}
    positions = slots(len(plain), rank)[OFFSET:OFFSET + STRIP_LENGTH]
    assert min(positions) > 3 and max(positions) + 3 < len(plain)
    summary = [("mode", "letters", "baseline_local", "observed_local", "permutation99",
                "permutation_max", "permutations_at_least_observed", "shift_max",
                "shifts_at_least_observed", "full_score_per_cell")]
    for mode, strip in strips(hand).items():
        stats, scores = test_strip(plain, strip, positions, weights)
        summary.append((mode, *stats))
        if mode == "tentative22":
            assert scores.encode() == (FIT / "strip-controls.tsv").read_bytes()
        elif mode == "unmasked25":
            assert scores.encode() == (FIT / "full-controls.tsv").read_bytes()
        else:
            results["conservative23-controls.tsv"] = scores
    results["transfer-summary.tsv"] = tsv(summary)
    for file, text in results.items():
        path = HERE.parent / "evidence/transfer" / file
        if args.write_summary:
            path.write_bytes(text.encode())
        assert path.read_bytes() == text.encode(), file
    print(results["fit-summary.tsv"] + results["transfer-summary.tsv"], end="")


if __name__ == "__main__":
    main()
