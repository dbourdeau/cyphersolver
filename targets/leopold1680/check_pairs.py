"""Compare repeated pairs with the same numbers shuffled within each manuscript line."""
from bisect import bisect_right
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random


def pairs(lines):
    return Counter(
        (first, second)
        for line in lines
        for first, second in zip(line, line[1:])
        if "?" not in first + second
    )


BAND_LIMITS = (30, 72, 108, 155)
BAND_PAIRS = tuple(product(range(len(BAND_LIMITS) + 1), repeat=2))


def band(number):
    return bisect_right(BAND_LIMITS, int(number))


def band_counts(counts):
    totals = Counter()
    for (first, second), count in counts.items():
        totals[band(first), band(second)] += count
    return totals


def expected_bands(lines):
    expected = Counter()
    for line in lines:
        inventory = Counter(band(group) for group in line if "?" not in group)
        size = sum(inventory.values())
        if size < 2:
            continue
        edges = sum("?" not in a + b for a, b in zip(line, line[1:]))
        for a, b in BAND_PAIRS:
            ways = inventory[a] * (inventory[b] - (a == b))
            expected[a, b] += edges * ways / (size * (size - 1))
    return expected


def band_discrepancy(observed, expected):
    return sum((observed[pair] - mean) ** 2 / mean for pair, mean in expected.items() if mean > 0)


def check_pair_alignment(lines, pair):
    starts = []
    offset = 0
    for row, line in enumerate(lines, 1):
        starts.extend((row, index, offset + index)
                      for index, adjacent in enumerate(zip(line, line[1:]), 1)
                      if adjacent == pair)
        offset += len(line)
    print("Pair starts (line, column, folio group):", starts)
    for label, column in (("within each line", 1), ("across the folio", 2)):
        parity = Counter(start[column] % 2 for start in starts)
        print(f"Pair starts {label}: {parity[1]} odd, {parity[0]} even")

    # Retain all written groups and join across physical line endings.
    stream = [group for line in lines for group in line]
    repeated = Counter(tuple(stream[i:i + 3]) for i in range(len(stream) - 2)
                       if all("?" not in group for group in stream[i:i + 3]))
    for triple, count in repeated.items():
        if count > 1:
            starts = [i + 1 for i in range(len(stream) - 2) if tuple(stream[i:i + 3]) == triple]
            following = [stream[start + 2:start + 3] for start in starts]
            print("Repeated triple (positions, following groups):", triple, starts, following)


def main():
    source = Path(__file__).with_name("transcription.txt")
    lines = [line.partition(":")[2].split()
             for line in source.read_text().splitlines() if line[:1].isdigit()]
    observed = pairs(lines)
    pair, count = observed.most_common(1)[0]
    print("Most frequent pairs:", observed.most_common(4))
    print("Reverse count:", observed[pair[::-1]])
    for row, line in enumerate(lines, 1):
        for index in range(len(line) - 1):
            if tuple(line[index:index + 2]) == pair:
                print(row, index + 1, line[index - 1:index], line[index + 2:index + 3])

    check_pair_alignment(lines, pair)

    observed_bands = band_counts(observed)
    expected = expected_bands(lines)
    discrepancy = band_discrepancy(observed_bands, expected)
    band_hits = 0
    rng = Random(1599)
    trials = 10000
    maximum_hits = 0
    pair_hits = 0
    certain = [[group for group in line if "?" not in group] for line in lines]
    for _ in range(trials):
        shuffled = []
        for line, groups in zip(lines, certain, strict=True):
            rng.shuffle(groups)
            replacements = iter(groups)
            shuffled.append([group if "?" in group else next(replacements) for group in line])
        counts = pairs(shuffled)
        maximum_hits += max(counts.values()) >= count
        pair_hits += counts[pair] >= count
        band_hits += band_discrepancy(band_counts(counts), expected) >= discrepancy
    print(f"Shuffles reaching {count}: any pair {maximum_hits}/{trials}; "
          f"observed pair {pair_hits}/{trials}")
    print("Band transitions, observed rows:")
    for a in range(len(BAND_LIMITS) + 1):
        print([observed_bands[a, b] for b in range(len(BAND_LIMITS) + 1)])
    print(f"Band discrepancy {discrepancy:.3f}; shuffles meeting or exceeding it: "
          f"{band_hits}/{trials}")


if __name__ == "__main__":
    main()
