"""Join two disjoint trial exports and audit exact repeats and image matches."""
import argparse
import csv
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from last_line import transcription


def combine(rows, paths):
    combined = rows.copy()
    changes = {}
    for path in paths:
        with path.open(encoding="utf8") as f:
            for i, (row, fields) in enumerate(zip(rows, csv.reader(f, delimiter="\t"), strict=True)):
                other = tuple(fields)
                if row == other:
                    continue
                assert len(other) == len(row) and other[:5] == row[:5] and other[8:10] == row[8:10]
                assert row[5] == "?" and other[5] != "?" and row[2] not in changes
                changes[row[2]] = other[5]
                combined[i] = other
    assert changes == {"r4.13": "r10.19", "r6.7": "r17.5", "r13.18": "r17.5", "r23.2": "r10.25"}
    return combined, changes


def repeats(rows, col):
    # Do not cross the leaf turn or the clear passage before v12.
    sections = defaultdict(list)
    for row in rows:
        sections[row[0], row[0] == "v" and int(row[1]) >= 12].append(row)
    n = 2
    pairs = set()
    while True:
        groups = defaultdict(list)
        for line in sections.values():
            for i in range(len(line)-n+1):
                window = line[i:i+n]
                key = tuple(r[col] for r in window)
                if "?" not in key:
                    groups[key].append(tuple(r[2] for r in window))
        found = {(a, b) for group in groups.values() for a, b in combinations(group, 2)
                 if set(a).isdisjoint(b)}
        if not found:
            return pairs
        pairs.update(found)
        n += 1


def audit(rows, combined, changes):
    exclude = defaultdict(set)
    for col in (5, 6):
        old = repeats(rows, col)
        new = repeats(combined, col)
        assert old <= new
        print("column", col, "new pairs by length", Counter(len(a) for a, b in new-old))
        for ref in changes:
            without = [a if a[2] == ref else b for a, b in zip(rows, combined, strict=True)]
            lost = new - repeats(without, col)
            print(ref, "lost", len(lost), "longest", max((len(a) for a, b in lost), default=0))
            for a, b in sorted(lost):
                if ref in b:
                    a, b = b, a
                assert ref in a
                if col == 5:
                    exclude[ref].add(b[a.index(ref)])
                if len(a) >= 3:
                    print(a[0], a[-1], "matches", b[0], b[-1])
    return exclude


def triple_candidates(rows):
    sections = defaultdict(list)
    for r in rows:
        sections[r[0], r[0] == "v" and int(r[1]) >= 12].append(r)
    known = defaultdict(list)
    holes = []
    for line in sections.values():
        for i in range(len(line)-2):
            positions = tuple(r[2] for r in line[i:i+3])
            key = tuple(r[5] for r in line[i:i+3])
            if "?" not in key:
                known[key].append(positions)
            elif key.count("?") == 1:
                holes.append((positions, key))
    print("one-hole triples", len(holes), "distinct gaps",
          len({p[k.index("?")] for p, k in holes}))
    for positions, key in holes:
        index = key.index("?")
        for candidate, witnesses in known.items():
            if len(witnesses) < 2 or any(a != "?" and a != b for a, b in zip(key, candidate)):
                continue
            assert all(set(a).isdisjoint(b)
                       for a, b in combinations([positions] + witnesses, 2))
            yield positions[index], candidate[index], {w[index] for w in witnesses}


def image_check(rows, changes, exclude, scans):
    from crossing_controls import compare, registered
    pages = dict(registered(scans))
    jobs = [(ref, label, exclude[ref]) for ref, label in changes.items()]
    jobs.extend(triple_candidates(rows))
    refs = [r[2] for r in rows]
    votes = defaultdict(Counter)
    for height in (52, 64, 76):
        for weight in (0, .4, .62, .8):
            scores = compare(rows, pages, weight, height)
            for job, (ref, label, omit) in enumerate(jobs):
                i = refs.index(ref)
                for face in "rv":
                    eligible = [j for j, other in enumerate(rows) if other[0] == face
                                and other[5] != "?" and other[2] not in omit]
                    winner = max(eligible, key=lambda j: scores[i, j])
                    votes[job, face][rows[winner][5]] += 1
    for job, (ref, label, omit) in enumerate(jobs):
        if job == len(changes):
            print("all triple candidates")
        print(ref, "excluded", sorted(omit), "votes", label,
              [votes[job, face][label] for face in "rv"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trials", type=Path, nargs=2)
    parser.add_argument("--scans", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rows = list(transcription())
    combined, changes = combine(rows, args.trials)
    print(sum(r[5] != "?" for r in combined), "of", len(combined))
    exclude = audit(rows, combined, changes)
    if args.scans:
        image_check(rows, changes, exclude, args.scans)
    if args.output:
        with args.output.open("x", encoding="utf8", newline="") as f:
            csv.writer(f, delimiter="\t", lineterminator="\n").writerows(combined)
