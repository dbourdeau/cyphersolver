"""Compare immediate and interrupted repetitions within manuscript lines of 733 and 734."""
import csv
from collections import Counter
from pathlib import Path

from sign_stream import stream
from test_alternation import control


def repeats(name, rows):
    adjacent = equal = 0
    shuffled_mean = 0.0
    windows = []
    for row in rows:
        counts = Counter(sign for _, sign in row if sign is not None)
        size = sum(counts.values())
        observed = [(a, b) for (_, a), (_, b) in zip(row, row[1:])
                    if a is not None and b is not None]
        adjacent += len(observed)
        equal += sum(a == b for a, b in observed)
        if size > 1:
            # Expected equal endpoints if classified signs trade places only within this row.
            shuffled_mean += len(observed) * sum(k * (k - 1) for k in counts.values()) / (size * (size - 1))
        for (ref, a), (_, middle), (_, b) in zip(row, row[1:], row[2:]):
            if a is not None and a == b:
                windows.append((ref, a, middle))
    print(f"{name}: {equal}/{adjacent} same adjacent signs, within-row shuffle mean {shuffled_mean:.2f}")
    for ref, sign, middle in windows:
        print(f"  {ref}: {sign} {middle or '?'} {sign}")
    return windows


def main():
    target = [[(ref, None if sign == "?" else sign) for ref, sign in row]
              for row in stream(latest=True).values()]
    target_windows = repeats("733", target)
    print(f"733: {len(target_windows)} windows, {len({s for _, s, _ in target_windows})} distinct outer forms")

    print("733 complete four-sign windows with matching outer forms:")
    for row in target:
        for i in range(len(row) - 3):
            window = row[i:i + 4]
            signs = [sign for _, sign in window]
            if None not in signs and signs[0] == signs[-1]:
                print(f"  {window[0][0]}–{window[-1][0]}: {' '.join(signs)}")

    first, last = control()
    control_rows = [[(f"{n:02}.{p}", sign) for p, sign in enumerate(row, 1)]
                    for n, row in enumerate(first + last, 1)]
    with (Path(__file__).resolve().parent.parent / "medici1521" / "KEY.tsv").open() as source:
        key = {row["sign_id"]: row["value"] for row in csv.DictReader(source, delimiter="\t")}
    windows = repeats("734", control_rows)
    interrupted = sum(key[sign] != "<NULL>" and key[middle] == "<NULL>"
                      for _, sign, middle in windows)
    print(f"734: {interrupted}/{len(windows)} equal-outer windows enclose one null between letters")

    gaps = Counter()
    for row in control_rows:
        letters = [i for i, (_, sign) in enumerate(row) if key[sign] != "<NULL>"]
        for i, j in zip(letters, letters[1:]):
            start, a = row[i]
            end, b = row[j]
            doubled = key[a] == key[b]
            gaps[doubled, j - i - 1] += 1
            if doubled:
                signs = " ".join(sign for _, sign in row[i:j + 1])
                print(f"  {start}–{end}: {key[a] * 2} ({signs})")
    for doubled in (True, False):
        subgroup = {gap: count for (same, gap), count in sorted(gaps.items()) if same == doubled}
        print(f"734 {'equal' if doubled else 'unequal'} letter pairs by intervening nulls: {subgroup}")


if __name__ == "__main__":
    main()
