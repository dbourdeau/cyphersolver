"""Find pairs of complete windows with the same base forms in any order."""
import argparse
from collections import defaultdict
from itertools import combinations

from last_line import transcription
from sign_stream import components, stream


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=12)
    parser.add_argument("--coordinate-export", action="store_true",
                        help="use the revised export from last_line.py")
    parser.add_argument("--ordered", action="store_true",
                        help="require the base shapes to match in order")
    args = parser.parse_args()
    width = args.width
    if width < 1:
        parser.error("the window width must be positive")

    sections = defaultdict(list)
    parts = components(latest=True)
    if args.coordinate_export:
        for face, line, ref, _, _, family, base, mark, *_ in transcription():
            sections[face, face == "v" and int(line) >= 12].append((ref, family))
            parts[family] = (base, mark)
    else:
        for (face, line), entries in stream(latest=True).items():
            # The long Italian passage between v11 and v12 interrupts the cipher.
            sections[face, face == "v" and int(line) >= 12].extend(entries)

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
            signature = bases if args.ordered else tuple(sorted(bases))
            by_inventory[signature].append((section, start, signs, bases))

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
                if args.ordered:
                    for offset, (left, right) in enumerate(zip(first, second, strict=True)):
                        if left != right:
                            print(f"  {sections[a][i + offset][0]} {parts[left][1]} / "
                                  f"{sections[b][j + offset][0]} {parts[right][1]}")
                continue
            for old in range(width):
                rest = bases[:old] + bases[old + 1:]
                signs = first[:old] + first[old + 1:]
                for new in range(width):
                    if rest[:new] + (bases[old],) + rest[new:] == target:
                        moved = signs[:new] + (first[old],) + signs[new:]
                        same = sum(x == y for x, y in zip(moved, second))
                        print(f"  move {old + 1} to {new + 1}: {same}/{width} full forms agree")
    description = "ordered bases" if args.ordered else "base inventory"
    print(f"{collisions} pairs with the same {description}")


if __name__ == "__main__":
    main()
