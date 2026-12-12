"""Check the foot of view 40 separately from the catalogue block on view 41."""
import csv
from collections import defaultdict

from compare_block import HERE, REVISED, normalize
from compare_line2 import read_rows


# Proposed matches by shape, chosen from the two scans. The check below
# compares the resulting letters, not the November Unicode approximations.
CONTROLS = {
    "tall-curl": ["2.22", "4.30"],
    "short-p": ["3.18"],
    "short-curl": ["3.15", "3.30", "5.15", "5.23"],
    "hooked-o": ["2.30", "4.9", "5.27"],
    "cross-return": ["1.18", "4.32"],
}


def main():
    source = (HERE / "slip_fr.txt").read_text(encoding="utf-8")
    start = source.index("Les principaux")
    slip = source[start:source.index("Chose", start)]
    with (HERE / "foot.tsv").open(encoding="utf-8") as f:
        lines = list(csv.DictReader(f, delimiter="\t"))
    assert [row["line"] for row in lines] == ["1", "2", "3"]
    assert normalize("".join(row["slip"] for row in lines)) == normalize(slip)
    seen = defaultdict(set)
    total = matched = 0
    for row in lines:
        line = row["line"]
        labels, values, expected = (row[k].split() for k in ("labels", "values", "slip"))
        missing = []
        for pos, (label, value, token) in enumerate(zip(labels, values, expected, strict=True), 1):
            if value == "?":
                missing.append(pos)
                continue
            seen[label].add(value)
            # The short l occurs before the disputed plural ending. The
            # writer uses the same plus for u and consonantal v in avec.
            if (line, pos) == ("1", 16):
                assert (label, value, token) == ("short-curl", "l", "-")
            else:
                assert value == token.replace("v", "u"), (line, pos, value, token)
        total += len(values)
        matched += len(values) - len(missing)
        print(line, len(values) - len(missing), "/", len(values), "open", missing)
    assert all(len(values) == 1 for values in seen.values())
    print("Foot only", matched, "/", total)
    old = read_rows("november_values.tsv", "values")
    for form, refs in CONTROLS.items():
        values = set(seen[form])
        for ref in refs:
            line, pos = map(int, ref.split("."))
            values.add(REVISED.get(ref, old[line][pos-1]).replace("v", "u"))
        assert len(values) == 1, (form, refs, values)
        print(form, next(iter(values)), "also at", *refs)


if __name__ == "__main__":
    main()
