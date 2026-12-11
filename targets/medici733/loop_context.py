"""Look for both flanks of a sign together on the opposite face of 741."""
from collections import Counter, defaultdict
from itertools import groupby

from sign_stream import stream

# Exclude all three passages used to identify the change of order.
EXCLUDED = {
    (face, str(line), position)
    for face, line, first, last in (
        ("r", 1, 13, 21), ("r", 2, 1, 3), ("v", 5, 6, 17), ("r", 10, 25, 29)
    )
    for position in range(first, last + 1)
}


def runs():
    sections = defaultdict(list)
    for (face, line), entries in stream(latest=True).items():
        section = face, face == "v" and int(line) >= 12
        for ref, sign in entries:
            if (face, line, int(ref.split(".")[1])) in EXCLUDED:
                sign = "?"
            sections[section].append((ref, sign))
    for (face, _), entries in sections.items():
        for known, group in groupby(entries, lambda entry: entry[1] != "?"):
            if known:
                refs, signs = zip(*group)
                yield face, refs, signs


def check(radius):
    samples = list(runs())
    width = 2 * radius
    contiguous = defaultdict(lambda: defaultdict(list))
    for face, refs, signs in samples:
        for i in range(len(signs) - width + 1):
            contiguous[face][signs[i:i + width]].append(refs[i])

    trials, hits = Counter(), Counter()
    loop = "r10.28"  # Full form of the loop with two high strokes.
    for face, refs, signs in samples:
        other = "v" if face == "r" else "r"
        for i in range(radius, len(signs) - radius):
            middle = signs[i]
            trials[middle] += 1
            flanks = signs[i - radius:i] + signs[i + 1:i + 1 + radius]
            partners = contiguous[other].get(flanks)
            if partners:
                hits[middle] += 1
                if middle == loop:
                    print(f"  {refs[i]} matches continuous flanks starting at {', '.join(partners)}")
    print(f"{radius} sign(s) on each side: loop {hits[loop]}/{trials[loop]}")
    print(f"  All other full forms pooled: {sum(hits.values()) - hits[loop]}/{sum(trials.values()) - trials[loop]}")


if __name__ == "__main__":
    for size in (1, 2, 3):
        check(size)
