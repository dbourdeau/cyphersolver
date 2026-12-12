"""Check both new groups and every possible single disagreement in the lexicon."""

import gzip
import json

from replay_frame04 import DIRECTORY, read_tsv

grid = {r["shape"]: r for r in read_tsv("lower-grid.tsv")}
with gzip.open(DIRECTORY / "../../lang/lexicons/de.json.gz", "rt") as f:
    words = json.load(f)


def allowed(token, dots):
    shape, count = token
    values = [grid[shape][k] for k in ("zero", "one", "two")]
    return (
        "".join(values).replace("-", "")
        if not dots or count == "?"
        else values[int(count)]
    )


def differences(word, signs, dots):
    assert len(word) == len(signs)
    return [
        i
        for i, (letter, sign) in enumerate(zip(word, signs), 1)
        if letter.replace("u", "v") not in allowed(sign, dots)
    ]


def check(row, word):
    signs = row["signs"].split()
    print(row["run"], word, "mismatches", differences(word, signs, True))
    for dots in (True, False):
        near = {}
        for w in words:
            if len(w) == len(signs):
                bad = differences(w, signs, dots)
                if len(bad) <= 1:
                    near[w] = bad
        print("retaining dots" if dots else "shapes alone", near)


if __name__ == "__main__":
    rows = {row["run"]: row for row in read_tsv("frame04-samples.tsv")}
    # Known five-cell journey word. A bracket substitution should fail at 1.
    control = rows["second word"]["signs"].split()
    assert differences("reise", control, True) == []
    assert differences("beise", control, True) == [1]
    check(rows["seven cells after the heart and clear aber"], "rhatsam")
    check(rows["nine cells after the four-bar upright at the right edge"], "gebrvdere")
