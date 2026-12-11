"""Compare repeated pairs with the same numbers shuffled within each manuscript line."""
from collections import Counter
from pathlib import Path
from random import Random


def pairs(lines):
    return Counter(
        (first, second)
        for line in lines
        for first, second in zip(line, line[1:])
        if "?" not in first + second
    )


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
    print(f"Shuffles reaching {count}: any pair {maximum_hits}/{trials}; "
          f"observed pair {pair_hits}/{trials}")


if __name__ == "__main__":
    main()
