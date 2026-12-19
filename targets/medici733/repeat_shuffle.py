"""Compare exact family repeats with fixed-gap, block-shuffled streams."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path
from random import Random

from last_line import transcription


def has_repeat(sections, width):
    seen = {}
    for section, signs in sections.items():
        for i in range(len(signs) - width + 1):
            key = tuple(signs[i:i + width])
            if "?" in key:
                continue
            other, start = seen.setdefault(key, (section, i))
            if other != section or i - start >= width:
                return True
    return False


def permute(signs, rng, size):
    """Shuffle intact blocks within one section, leaving holes in place."""
    result = signs.copy()
    blocks = []
    i = 0
    while i < len(signs):
        if signs[i] == "?":
            i += 1
            continue
        stop = i
        while stop < len(signs) and signs[stop] != "?":
            stop += 1
        # Vary the partition offset so a fixed boundary cannot drive the result.
        start = i + rng.randrange(size)
        blocks.extend(range(start, stop - size + 1, size))
        i = stop
    values = [signs[j:j + size] for j in blocks]
    rng.shuffle(values)
    for j, block in zip(blocks, values, strict=True):
        result[j:j + size] = block
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control-734", action="store_true", help="use the active signs of document 734")
    args = parser.parse_args()

    sections = defaultdict(list)
    if args.control_734:
        tokens = Path(__file__).resolve().parents[1] / "medici1521/decryption-tokens.tsv"
        with tokens.open(encoding="utf-8") as handle:
            sections["734"] = [row["sign"] for row in csv.DictReader(handle, delimiter="\t")]
    else:
        for face, line, _, _, _, family, *_ in transcription():
            sections[face, face == "v" and int(line) >= 12].append(family)

    widths = (5, 6, 7)
    trials = 2000
    print("Observed", {width: has_repeat(sections, width) for width in widths})
    for size in (1, 2, 3):
        rng = Random(733)
        hits = dict.fromkeys(widths, 0)
        for _ in range(trials):
            shuffled = {section: permute(signs, rng, size)
                        for section, signs in sections.items()}
            for width in widths:
                if not has_repeat(shuffled, width):
                    break
                hits[width] += 1
        print(f"Block size {size}, {trials} trials: {hits}")


if __name__ == "__main__":
    main()
