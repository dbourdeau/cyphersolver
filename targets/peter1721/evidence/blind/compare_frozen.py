#!/usr/bin/env python3
"""Compare the unchanged blind fit with the other researcher's image collation."""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parents[1]
SHAPE_EQUIVALENCE = str.maketrans({"o": "0", "S": "s", "1": "l"})


def tsv(path):
    with path.open(encoding="utf-8") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def split_raised(groups):
    baseline = []
    raised = []
    superscript = False
    for char in groups.replace(" ", ""):
        if char == "^":
            superscript = True
        elif superscript:
            raised.append((len(baseline), char))
            superscript = False
        else:
            baseline.append(char)
    assert not superscript
    return "".join(baseline), raised


def main():
    blind = (HERE / "cipher-frozen.txt").read_text().splitlines()
    fit = (HERE / "BLIND_FIT.txt").read_text().splitlines()[5:]
    comparison = tsv(PRIOR / "transcription.tsv")
    key = {row["sign"]: row["reading"] for row in tsv(PRIOR / "key.tsv")}
    assert len(blind) == len(fit) == len(comparison)

    print("line", "baseline_slots", "raised_slots", "shape_matches",
          "plain_matches", "plain_disagreements", "detail", sep="\t")
    slots = raised_count = shape_matches = plain_matches = plain_different = obscured = 0
    simple_prior = {k: v for k, v in key.items()}
    for line, (record, solution, prior) in enumerate(zip(blind, fit, comparison), 1):
        original = record.replace(" ", "")
        actual = solution.replace(" ", "")
        expected, raised = split_raised(prior["cipher"])
        assert len(original) == len(actual) == len(expected)
        assert int(prior["line"]) == line

        shape_equal = equal = different = 0
        edits = []
        for idx, (shape, plain, other) in enumerate(zip(original, actual, expected), 1):
            equiv = shape.translate(SHAPE_EQUIVALENCE)
            shape_equal += equiv == other
            if other == "?":
                obscured += 1
                assert shape == "?"
                continue
            other_plain = simple_prior[other]
            equal += plain == other_plain
            different += plain != other_plain
            if equiv != other or plain != other_plain:
                edits.append(f"{idx}: {shape}/{other} -> {plain}/{other_plain}")
        if raised:
            edits.extend(f"after {i}: raised {sign} omitted from blind fit"
                         for i, sign in raised)
        print(line, len(original), len(raised), shape_equal, equal, different, " | ".join(edits), sep="\t")
        slots += len(original)
        raised_count += len(raised)
        shape_matches += shape_equal
        plain_matches += equal
        plain_different += different

    print("Total", slots, raised_count, shape_matches, plain_matches, plain_different,
          f"{obscured} blocked baseline slot", sep="\t")


if __name__ == "__main__":
    main()
