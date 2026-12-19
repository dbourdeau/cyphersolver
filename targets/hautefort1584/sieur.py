"""Compare the sign 17 with spelled passages in the two Hautefort hands."""
import csv
from pathlib import Path
from collections import defaultdict
from itertools import combinations
from code_context import literal, streams


def pages():
    data = defaultdict(list)
    for hand, loc, sign in streams():
        data[hand, loc[0]].append((loc, sign))
    for (hand, _), rows in data.items():
        places, signs = zip(*rows)
        yield places, signs, literal(signs, hand)


def main():
    with (Path(__file__).resolve().parent / "f158r/lines.tsv").open() as f:
        lines = {r["line"]: r["signs"].split() for r in csv.DictReader(f, delimiter="\t")}
    assert lines["23"][17:26] == "D P X 17 B 3 P X O".split()
    assert lines["18"][11:13] == lines["23"][18:20] == lines["23"][23:25]
    texts = list(pages())
    frames = set()
    for places, signs, text in texts:
        for i, sign in enumerate(signs):
            if sign != "17":
                continue
            left, right = text[max(0, i-3):i], text[i+1:i+14]
            print(*places[i], left, "17", right)
            if right.startswith("de"):
                if len(left) >= 2 and "?" not in left[-2:]:
                    frames.add(left[-2:])
    for width in (6, 9, 12):
        fills = defaultdict(set)
        for places, signs, text in texts:
            for i in range(len(text)):
                for left in sorted(frames):
                    if not text.startswith(left, i):
                        continue
                    start = i + len(left)
                    for stop in range(start+1, start+width+1):
                        if text.startswith("de", stop) and "?" not in text[start:stop]:
                            fills[left].add(text[start:stop])
                            if width == 9 and text[start:stop] == "sieur":
                                print(*places[start], left, text[start:stop], text[stop:stop+13])
        for left in sorted(frames):
            print(width, left, len(fills[left]))
        for a, b in combinations(sorted(frames), 2):
            print(width, a, b, sorted(fills[a] & fills[b]))


if __name__ == "__main__":
    main()
