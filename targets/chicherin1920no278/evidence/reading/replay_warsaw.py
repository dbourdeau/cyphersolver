"""Replay the frozen word alignment and test simple changes to the fitted matrix."""
import csv
import random
from bisect import bisect_left
from collections import Counter
from itertools import combinations
from io import StringIO
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WIDTH = 21
HEIGHT = 40
SOURCE = ROOT.parent / "refit/fit-0.log"


def coordinate(offset):
    return f"{offset // WIDTH + 1}:{offset % WIDTH + 1}"


def alignment(grid):
    rows = []
    with (ROOT / "ADJUDICATED.tsv").open(encoding="utf-8", newline="") as stream:
        for record in csv.DictReader(stream, delimiter="\t"):
            row, column = map(int, record["start"].split(":"))
            start = (row - 1) * WIDTH + column - 1
            word = record["word"]
            end = start + len(word)
            observed = grid[start:end]
            missing = observed.count("?")
            differences = sum(a != "?" and a != b for a, b in zip(observed, word))
            level = record["level"]
            assert all(level != "strict" or value == 0 for value in (missing, differences))
            if level == "supported":
                seen = len(word) - missing
                assert differences <= 1 and seen >= max(2, (len(word) + 1) // 2), record
            rows.append((start, end, word, level, observed, missing, differences, record["reason"]))
    assert all(a[1] <= b[0] for a, b in zip(rows, rows[1:]))
    return rows


def verify_alignment(words, grid):
    expected = (ROOT / "ALIGNMENT.tsv").read_text(encoding="utf-8")
    counts = Counter()
    with StringIO() as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("start", "end", "visible_fit", "proposal", "level", "missing", "different", "note"))
        cursor = 0
        for start, end, word, level, observed, missing, diff, reason in words:
            if cursor < start:
                gap = grid[cursor:start]
                writer.writerow((coordinate(cursor), coordinate(start - 1), gap, "", "unaligned", gap.count("?"), "", ""))
            writer.writerow((coordinate(start), coordinate(end - 1), observed, word, level, missing, diff, reason))
            cursor = end
            counts[level] += 1
        if cursor < len(grid):
            gap = grid[cursor:]
            writer.writerow((coordinate(cursor), coordinate(len(grid) - 1), gap, "", "unaligned", gap.count("?"), "", ""))
        assert stream.getvalue() == expected
    print(f"Cells {len(grid)}. Present {len(grid) - grid.count('?')}. Missing {grid.count('?')}.")
    print("Alignment proposals:", dict(sorted(counts.items())))
    for low, high in [(1, 11), (12, 22), (23, 29), (30, 36), (37, 40)]:
        section = Counter(
            level for start, _, _, level, *_ in words
            if low <= start // WIDTH + 1 <= high
        )
        print(f"Rows {low}–{high}. Strict {section['strict']}. Supported {section['supported']}.")


def masks(words):
    return {
        i: ch
        for start, _, word, level, *_ in words
        if level in {"strict", "supported"} and len(word) >= 4
        for i, ch in enumerate(word, start=start)
    }


def permutables(grid, anchor_mask):
    cols = sorted({i % WIDTH for i, ch in enumerate(grid) if ch != "?"})
    identity = tuple(anchor_mask)
    ops = {"global-row-shift": {"identity": identity},
           "one-column-pair-swap": {"identity": identity},
           "one-column-row-phase": {"identity": identity}}
    for d in range(1, WIDTH):
        ops["global-row-shift"][f"{d:+}"] = tuple(
            i - i % WIDTH + (i % WIDTH + d) % WIDTH for i in identity
        )
    for left, right in combinations(cols, 2):
        ops["one-column-pair-swap"][f"{left + 1}<->{right + 1}"] = tuple(
            i + (right - left) if i % WIDTH == left else
            i + (left - right) if i % WIDTH == right else i
            for i in identity
        )
    for col in cols:
        for d in (-2, -1, 1, 2):
            ops["one-column-row-phase"][f"column {col + 1} source row {d:+}"] = tuple(
                (((i // WIDTH) + d) % HEIGHT) * WIDTH + col if i % WIDTH == col else i
                for i in identity
            )
    return ops


def trials(grid, words):
    anchor_mask = masks(words)
    patterns = permutables(grid, anchor_mask)
    letters = tuple(anchor_mask.values())
    split = bisect_left(tuple(anchor_mask), 20 * WIDTH)
    for family, options in patterns.items():
        candidates = list(options.items())
        def scores(variant):
            result = []
            for _, locations in candidates:
                first = sum(variant[locations[i]] == letters[i] for i in range(split))
                second = sum(variant[locations[i]] == letters[i] for i in range(split, len(letters)))
                result.append((first, second))
            return result

        def gains(counts, training):
            held = 1 - training
            selected = max(range(len(counts)), key=lambda n: counts[n][training])
            return (selected,
                    counts[selected][training] - counts[0][training],
                    counts[selected][held] - counts[0][held])

        observed = scores(grid)
        null = [[], []]
        rng = random.Random(1277)
        for _ in range(1000):
            shuffled = list(grid)
            for start in range(0, len(grid), WIDTH):
                present = [i for i in range(start, start + WIDTH) if grid[i] != "?"]
                samples = [grid[i] for i in present]
                rng.shuffle(samples)
                for i, letter in zip(present, samples):
                    shuffled[i] = letter
            score = scores(shuffled)
            for direction in (0, 1):
                null[direction].append(gains(score, direction)[2])
        print(f"{family}. {len(candidates)} options. Base exact {observed[0][0]}/{split} and "
              f"{observed[0][1]}/{len(letters)-split}.")
        for direction in (0, 1):
            selected, delta_train, delta_test = gains(observed, direction)
            percentile = sorted(null[direction])[989]
            passed = delta_train > 0 and delta_test >= 10 and delta_test > percentile
            print(f"  train half {direction + 1}. {candidates[selected][0]}. "
                  f"train {delta_train:+}. test {delta_test:+}. null99 {percentile:+}. "
                  f"{'PASS' if passed else 'MISS'}.")
    print("Missing by column:", ", ".join(
        f"{i+1}={grid[i::WIDTH].count('?')}" for i in range(WIDTH) if "?" in grid[i::WIDTH]
    ))


def main():
    row_list = SOURCE.read_text().splitlines()[4:]
    assert len(row_list) == HEIGHT and all(len(row) == WIDTH for row in row_list)
    grid = "".join(row_list)
    words = alignment(grid)
    verify_alignment(words, grid)
    trials(grid, words)


if __name__ == "__main__":
    main()
