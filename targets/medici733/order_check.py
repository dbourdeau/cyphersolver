"""Find pairs of complete windows with the same base forms in any order."""
import argparse
from collections import defaultdict
from itertools import combinations

from sign_stream import components, stream


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=12)
    width = parser.parse_args().width
    if width < 1:
        parser.error("the window width must be positive")

    sections = defaultdict(list)
    for (face, line), entries in stream(latest=True).items():
        # The long Italian passage between v11 and v12 interrupts the cipher.
        section = face, face == "v" and int(line) >= 12
        sections[section].extend(entries)

    parts = components(latest=True)
    by_inventory = defaultdict(list)
    windows = []
    for section, entries in sections.items():
        for start in range(len(entries) - width + 1):
            window = entries[start:start + width]
            signs = tuple(exemplar for _, exemplar in window)
            if "?" in signs:
                continue
            bases = tuple(parts[sign][0] for sign in signs)
            windows.append((section, start))
            by_inventory[tuple(sorted(bases))].append((section, start, signs, bases))

    eligible = sum(a != b or abs(i - j) >= width for (a, i), (b, j) in combinations(windows, 2))
    print(f"{len(windows)} complete windows, {eligible} nonoverlapping pairs")
    collisions = 0
    for matches in by_inventory.values():
        for (a, i, first, bases), (b, j, second, target) in combinations(matches, 2):
            if a == b and abs(i - j) < width:
                continue
            collisions += 1
            print(sections[a][i][0], sections[b][j][0])
            if bases == target:
                print("  bases already in the same order")
                continue
            for old in range(width):
                rest = bases[:old] + bases[old + 1:]
                signs = first[:old] + first[old + 1:]
                for new in range(width):
                    if rest[:new] + (bases[old],) + rest[new:] == target:
                        moved = signs[:new] + (first[old],) + signs[new:]
                        same = sum(x == y for x, y in zip(moved, second))
                        print(f"  move {old + 1} to {new + 1}: {same}/{width} full forms agree")
    print(f"{collisions} pairs with the same base inventory")


if __name__ == "__main__":
    main()
