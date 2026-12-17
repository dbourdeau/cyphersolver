"""Compare two passes over BNE RES/261/58, scan 5, with the existing files."""
import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def groups(filename):
    """Read the numbered lines, retaining physical line and group numbers."""
    result = {}
    for line in (HERE / filename).read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        number, cells = line.split(":", 1)
        for i, cell in enumerate(cells.split(), 1):
            addr = (int(number), i)
            if addr in result:
                raise ValueError(f"{filename} repeats line {number}")
            result[addr] = cell
    return result


def main():
    digits = groups("transcription.txt")
    old = groups("strokes.txt")
    if old.keys() - digits.keys() or set(old.values()) - {"x", ".", "?"}:
        raise ValueError("Unexpected address or mark in strokes.txt")

    marks = {}
    changes = Counter()
    agree = 0
    print("Line.group  Position  Project  A  B  (flagged or differing digits)")
    with (HERE / "full_page.tsv").open(encoding="utf-8", newline="") as stream:
        rows = csv.reader(stream, delimiter="\t")
        if next(rows) != ["line", "group", "digits_a", "digits_b", "stroke_a", "stroke_b"]:
            raise ValueError("Unexpected header in full_page.tsv")
        for pos, (addr, row) in enumerate(zip(digits, rows, strict=True), 1):
            line, group, a, b, sa, sb = row
            if (int(line), int(group)) != addr or not (a.isdecimal() and b.isdecimal()):
                raise ValueError(f"Check address and digits at position {pos}")
            label = f"{line}.{group}"
            if sa != sb or sa not in {"x", ".", "?"}:
                raise ValueError(f"Check stroke entries at {label}: {sa!r}, {sb!r}")
            marks[addr] = sa
            changes[old.get(addr), sa] += 1
            agree += a == b
            if not (digits[addr] == a == b):
                print(f"{label:10}  {pos:8}  {digits[addr]:7}  {a}  {b}")

    print(f"Digit agreement {agree}/{len(digits)}")
    counts = Counter(marks.values())
    print("Crossed, uncrossed, uncertain:", *(counts[m] for m in "x.?"))
    print("Uncrossed:", " ".join(f"{l}.{g}" for (l, g), m in marks.items() if m == "."))
    for source in [None, "?", "x", "."]:
        print(f"From {source or 'absent'} to x . ?:", *(changes[source, m] for m in "x.?"))

    # Test the pair already reported in NOTES.md, without joining line ends.
    pairs = []
    for (line, group), value in digits.items():
        nxt = (line, group + 1)
        if value == "62" and digits.get(nxt) == "39":
            pairs.append(f"{line}.{group}={marks[line, group]}{marks[nxt]}")
    print("62 39 starts and marks:", " ".join(pairs))


if __name__ == "__main__":
    main()
