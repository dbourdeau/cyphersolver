"""Compare the cold inventory to the earlier one and test receiver-view geometry."""

import argparse
import csv
import gzip
import json
from collections import defaultdict
from itertools import product
from pathlib import Path
from random import Random


HERE = Path(__file__).resolve().parent
LEXICON = HERE.parents[1] / "lang/lexicons/en.json.gz"
DIRECTIONS = "N NE E SE S SW W NW".split()
BODY_LENGTHS = (4, 6, 3, 1, 5, 3, 4)


def rows(filename):
    with (HERE / filename).open(encoding="utf-8") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def pair(spokes):
    arms = spokes.split("+")
    if len(arms) == 1:
        arms.append("S")
    return tuple(sorted(DIRECTIONS.index(arm) for arm in arms))


def words(text):
    start = 0
    for length in BODY_LENGTHS:
        yield text[start:start + length]
        start += length


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lexicon", type=Path, default=LEXICON)
    args = parser.parse_args()
    key = {pair(row["spokes"]): row["letter"].lower() for row in rows("frozen/cold-semaphore.tsv")}
    earlier_key = {pair(row["directions"]): row["letter"].lower() for row in rows("semaphore.tsv")}
    assert len(key) == len(earlier_key) == 26 and key == earlier_key
    frozen = defaultdict(list)
    for row in rows("frozen/cold-signs.tsv"):
        frozen[int(row["line"])].append(pair(row["sign"]))
    earlier = [[pair(spec) for spec in row["position_pairs"].split() if spec != "|"]
               for row in rows("frozen/primary-signs.tsv")]
    assert list(frozen.values()) == earlier
    print(f"Independent sign inventories agree on all {sum(map(len, earlier))} positions.")
    for index, sequence in frozen.items():
        print(index, "".join(key[spec] for spec in sequence).upper())

    original = [spec for index in range(1, 5) for spec in frozen[index]]
    assert len(original) == sum(BODY_LENGTHS)
    with gzip.open(args.lexicon, "rt", encoding="utf-8") as source:
        vocabulary = set(json.load(source))

    def score(sequence):
        text = "".join(key.get(spec, "?") for spec in sequence)
        return sum(word in vocabulary for word in words(text)), text

    observed, literal = score(original)
    print("Editorial body:", " ".join(words(literal)))
    print("reflected\trotation_deg\tknown_words\ttext")
    for reflected, rotation in product((False, True), range(8)):
        sign = -1 if reflected else 1
        transformed = [tuple(sorted((sign * offset + rotation) % 8 for offset in spec)) for spec in original]
        count, text = score(transformed)
        print(reflected, rotation * 45, count, text, sep="\t")
        assert (count == len(BODY_LENGTHS)) == (not reflected and rotation == 0)

    random = Random(19091231)
    controls = [score(random.sample(original, len(original)))[0] for _ in range(999)]
    print(f"Original: {observed}/{len(BODY_LENGTHS)}. Shuffled maximum: {max(controls)}/{len(BODY_LENGTHS)}.")
    print("All 999 shuffled scores:", ",".join(map(str, controls)))
    assert max(controls) < observed


if __name__ == "__main__":
    main()
