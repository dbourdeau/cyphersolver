"""Check whether signs could be alternate spellings used once each in a fixed rotation."""
import argparse
from collections import defaultdict
from itertools import combinations, groupby
from pathlib import Path
from random import Random
import csv

from last_line import transcription
from sign_stream import read, stream
from test_alternation import control


def target_rows(join_lines=False, high_only=False, omit=(), coordinate_export=False):
    grades = {
        f"{r['face']}{r['line']}.{r['position']}": r["certainty"]
        for r in read("signs.tsv")
    }
    rows = []
    source = stream(latest=True)
    if coordinate_export:
        source = defaultdict(list)
        for face, line, ref, _, _, family, *_ in transcription():
            source[face, line].append((ref, family))
    for (face, line), entries in source.items():
        if not join_lines or line == "1" or (face, line) == ("v", "12"):
            rows.append([])
        for ref, form in entries:
            known = ref not in omit and form != "?" and (not high_only or grades[ref] == "H")
            rows[-1].append((ref, form if known else None))
    return rows


def find_conflicts(rows):
    forms = {form for row in rows for _, form in row if form is not None}
    conflicts = {form: set() for form in forms}
    intervals = defaultdict(list)
    for row in rows:
        last = {}
        for i, (end, form) in enumerate(row):
            if form is None:
                last.clear()
                continue
            if form in last:
                j = last[form]
                middle = {value for _, value in row[j + 1:i]}
                intervals[form].append((row[j][0], end, middle))
                for other in forms - middle - {form}:
                    conflicts[form].add(other)
                    conflicts[other].add(form)
            last[form] = i
    return conflicts, intervals


def certificate(conflicts):
    # A mutually incompatible set proves a lower bound, whatever the maximum may be.
    result = []
    for form in sorted(conflicts, key=lambda x: (-len(conflicts[x]), x)):
        if all(previous in conflicts[form] for previous in result):
            result.append(form)
    return result


def report(label, rows):
    conflicts, intervals = find_conflicts(rows)
    pairs = sum(map(len, conflicts.values())) // 2
    forced = sorted(x for x, others in conflicts.items() if len(others) == len(conflicts) - 1)
    witness = certificate(conflicts)
    assert all(y in conflicts[x] for x, y in combinations(witness, 2))
    print(f"{label}: {len(conflicts)} forms, {sum(map(len, intervals.values()))} complete intervals, "
          f"{pairs} incompatible pairs")
    print("  No possible partner:", " ".join(forced))
    print(f"  At least {len(witness)} cycles:", " ".join(witness))


def triple_conflicts(rows, conflicts):
    # For each directed pair, record the forms between its occurrences.
    # If a third form is absent from any such interval, the pair can be
    # successive when the passage is projected onto just those three.
    between = defaultdict(list)
    for row in rows:
        for known, group in groupby(row, key=lambda entry: entry[1] is not None):
            if not known:
                continue
            forms = [form for _, form in group]
            for index, first in enumerate(forms):
                middle = set()
                for second in forms[index + 1:]:
                    if second == first:
                        break
                    if second not in middle:
                        between[first, second].append(frozenset(middle))
                    middle.add(second)
    allowed = {
        pair: set.intersection(*(set(middle) for middle in middles))
        for pair, middles in between.items()
    }
    triples_tested = conflicting_triples = 0
    for a, b, c in combinations(sorted(conflicts), 3):
        triple = (a, b, c)
        if any(right in conflicts[left] for left, right in combinations(triple, 2)):
            continue
        triples_tested += 1
        # A triple has just two possible directed cyclic orders.
        choices = set()
        for first, second, third in ((a, b, c), (b, c, a), (c, a, b)):
            if (first, second) in allowed and third not in allowed[first, second]:
                choices.add(0)
            if (second, first) in allowed and third not in allowed[second, first]:
                choices.add(1)
        conflicting_triples += len(choices) == 2
    return triples_tested, conflicting_triples


def generated_control():
    groups = ("ABC", "DE", "F", "GHIK")
    rng = Random(733)
    cursors = [0] * len(groups)
    rows = []
    for i in range(4):
        row = []
        for j in range(80):
            k = rng.randrange(len(groups))
            group = groups[k]
            row.append((f"{i + 1}.{j + 1}", group[cursors[k] % len(group)]))
            cursors[k] += 1
        rows.append(row)
    conflicts, _ = find_conflicts(rows)
    for first in groups:
        for second in groups:
            for a in first:
                for b in second:
                    assert (b in conflicts[a]) == (first != second)
    assert triple_conflicts(rows, conflicts) == (5, 0)
    print("Generated four-cycle control: all 10 within-cycle pairs allowed, all 35 others excluded.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--triples", action="store_true", help="count contradictory triples")
    parser.add_argument("--coordinate-export", action="store_true",
                        help="use the revised export from last_line.py")
    args = parser.parse_args()
    options = {"coordinate_export": args.coordinate_export}
    report("733, each line separate", target_rows(**options))
    report("733, lines joined within each cipher section", target_rows(join_lines=True, **options))
    report("733, original H ratings only, each line separate", target_rows(high_only=True, **options))
    report("733, original H ratings only, lines joined",
           target_rows(join_lines=True, high_only=True, **options))
    report("733, omit r12.28 and v5.19", target_rows(omit=("r12.28", "v5.19"), **options))
    if args.triples:
        for label, settings in (("same line", {}), ("joined", {"join_lines": True}),
                                ("same line, H only", {"high_only": True})):
            rows = target_rows(**settings, **options)
            conflicts, _ = find_conflicts(rows)
            tested, excluded = triple_conflicts(rows, conflicts)
            print(f"733 {label}: {excluded} of {tested} pairwise-compatible triples contradict rotation")
    generated_control()
    # Use the neighboring letter's published transcription, including its null signs.
    first, last = control()
    rows = [[(f"{i}.{j}", s) for j, s in enumerate(row, 1)] for i, row in enumerate(first + last, 1)]
    conflicts, intervals = find_conflicts(rows)
    by_letter = defaultdict(list)
    key = Path(__file__).resolve().parent.parent / "medici1521" / "KEY.tsv"
    with key.open(encoding="utf-8") as source:
        for entry in csv.DictReader(source, delimiter="\t"):
            if entry["sign_id"] in conflicts and entry["value"] != "<NULL>":
                by_letter[entry["value"]].append(entry["sign_id"])
    pairs = [pair for family in by_letter.values() for pair in combinations(family, 2)]
    print("734, published same-letter pairs ruled out by strict rotation:",
          sum(b in conflicts[a] for a, b in pairs), "of", len(pairs))
    print("734, published c homophones C and R incompatible:", "R" in conflicts["C"])
    for start, end, middle in intervals["C"]:
        if "R" not in middle:
            print(f"  C at {start} and {end}, intervening forms:", " ".join(sorted(middle)))


if __name__ == "__main__":
    main()
