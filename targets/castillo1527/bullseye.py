"""Predict one repeated sign from passages on either side of clear writing."""
from pathlib import Path
import string
import sys

from capacity_check import pattern_at, sign_evidence
from replay import rows
from word_pairs import model, paired, vocabulary


def contexts(omit):
    signs = [s for r in rows("decipherment.tsv") for s in r["reviewed_groups"].split()]
    train, stops = [], [0]
    for row in rows("word_alignment.tsv"):
        first, last = int(row["first"]), int(row["last"])
        if row["status"].startswith("clear") or row["status"] == "mark":
            stops.extend(range(first, last+1))
        if omit.isdisjoint(signs[first-1:last]):
            train.append(row)
    stops.append(len(signs)+1)
    evidence = sign_evidence(signs, train)
    assert not evidence["bullseye"]
    blocks = {}
    for a, b in zip(stops, stops[1:]):
        if "bullseye" in signs[a:b-1]:
            assert signs[a:b-1].count("bullseye") == 1
            pos = signs.index("bullseye", a, b-1)+1
            blocks[pos] = (a+1, pattern_at(signs, evidence, a+1, b-1)[0])
    assert list(blocks) == [282, 434, 502]
    return blocks


def scores(block, pos, root, penalty, data):
    first, mask = block
    assert mask[pos-first] == "?"
    best = {}
    for i, word, value in paired(mask, root, penalty, data):
        j = pos-first-i
        if 0 <= j < len(word):
            c = word[j]
            best[c] = max(best.get(c, (-float("inf"),)), (value, word, first+i))
    # A one-character unknown gives the same fallback to every substitution.
    return {c: max(best.get(c, (-float("inf"),)), best["?"]) for c in string.ascii_lowercase}


def report(blocks, root, penalty, data):
    table = {p: scores(block, p, root, penalty, data) for p, block in blocks.items()}
    for leave in [*blocks, None]:
        train = [p for p in blocks if p != leave]
        ranks = sorted((sum(table[p][c][0] for p in train), c) for c in string.ascii_lowercase)
        (runner, alt), (top, c) = ranks[-2:]
        out = "tie" if top-runner < 1e-8 else c
        print("omit", leave, out, "margin", round(top-runner, 3), "next", alt,
              "supports", *(table[p][c][1] for p in train),
              "town b/r/s", *(f"{table[434][x][1]}:{table[434][x][0]:.3f}" for x in "brs"))


if __name__ == "__main__":
    files = [Path(p) for p in sys.argv[1:]]
    for weight in (.25, .50, .75):
        data = model(files, weight)
        for minimum in (1, 2):
            root, penalty = vocabulary(files, minimum)
            for omit in ({"24", "V"}, {"24", "bullseye"}, {"bullseye"}):
                print("weight", weight, "minimum", minimum, "hidden", *sorted(omit))
                report(contexts(omit), root, penalty, data)
