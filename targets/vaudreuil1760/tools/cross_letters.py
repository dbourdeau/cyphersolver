"""Predict one group from intact groups on both sides in OTHER letters."""
from collections import Counter, defaultdict
from campagne import ROOT, groups


def windows(rows, width):
    # Each possible split uses at least one neighbor on each side.
    for i, (ref, value) in enumerate(rows):
        for left in range(1, width):
            start = i - left
            if start < 0 or start + width >= len(rows):
                continue
            flank = tuple(v for _, v in rows[start:i] + rows[i+1:start+width+1])
            if all(v.isdigit() for v in flank):
                yield (left, flank), ref, value


def test(letters, width):
    counts = Counter()
    for cat, rows in letters.items():
        lookup = defaultdict(list)
        for other, data in letters.items():
            if other == cat:
                continue
            for context, ref, value in windows(data, width):
                if value.isdigit():
                    lookup[context].append((ref, value))
        # Pool all splits before scoring each position once.
        hits = defaultdict(dict)
        for context, ref, value in windows(rows, width):
            if context in lookup:
                hits[ref, value].update(lookup[context])
        counts["unmatched"] += sum(v.isdigit() and (r, v) not in hits for r, v in rows)
        for (ref, value), sources in hits.items():
            options = set(sources.values())
            if value.isdigit():
                result = 'ambiguous' if len(options) > 1 else (
                    'correct' if value in options else 'wrong')
                counts[result] += 1
                if result == 'wrong' and width >= 5:
                    print('counterexample', ref, value, sources)
            elif value.endswith('~') and len(value) < 4:
                compatible = sorted(n for n in options if n.startswith(value[:-1]))
                print('gap', ref, value, sources, 'prefix-compatible', compatible)
    print('neighbors', width, dict(counts))


if __name__ == '__main__':
    letters = {}
    for cat in range(1388, 1392):
        folder = ROOT if cat == 1391 else ROOT / f'cat{cat}'
        letters[cat] = list(groups(folder / 'transcription.txt'))
    for width in (7, 6, 5, 4, 3):
        test(letters, width)
