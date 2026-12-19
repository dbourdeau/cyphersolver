"""Compare the arrival verb and province at the same offsets in regional prose."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows


def contexts():
    signs = [s for r in rows("decipherment.tsv") for s in r["reviewed_groups"].split()]
    words = rows("word_alignment.tsv")
    omit = {"uprightTwoEyes", "loopSlash"}
    train = [w for w in words if omit.isdisjoint(signs[int(w["first"])-1:int(w["last"])])]
    text = pattern_at(signs, sign_evidence(signs, train), 1, len(signs))[0]
    truth = {}
    for w in train:
        if w["status"] == "read":
            truth.update(enumerate(normalize(w["reading"]), int(w["first"])))
    for i, sign in enumerate(signs, 1):
        if sign in omit:
            print(i, text[i-4:i+5])
    for after in (3, 4, 5):
        for i in range(4, len(text)-after+1):
            left, right = text[i-4:i-1], text[i:i+after]
            if i in (40, 423, 510):
                assert "?" not in left+right
                yield i, left, right, None
            elif all(j in truth for j in range(i-3, i+after+1)):
                yield i, "".join(truth[j] for j in range(i-3, i)), "".join(
                    truth[j] for j in range(i+1, i+after+1)), truth[i]


def main(paths):
    tests = list(contexts())
    index = defaultdict(set)
    counts = defaultdict(Counter)
    for _, a, b, _ in tests:
        index[a].add(b)
    for path in paths:
        for page, raw in enumerate(path.read_text(encoding="utf8").split("\f"), 1):
            text = re.sub("[^a-z]", "", normalize(raw))
            for j in range(3, len(text)-3):
                a = text[j-3:j]
                if a not in index:
                    continue
                for b in index[a]:
                    if text.startswith(b, j+1):
                        counts[a, b][text[j]] += 1
                        if (a, b) in (("ale", "amosa"), ("ara", "uaaun")):
                            print(path.name, page, text[max(0, j-18):j+25])
    for size in (3, 4, 5):
        stats = Counter()
        controls = []
        target = {}
        for i, a, b, expected in tests:
            if len(b) != size:
                continue
            answers = counts[a, b]
            if expected is not None:
                controls.append((i, a, b, expected))
            if expected is None:
                target[i] = set(answers)
                print(i, a+"?"+b, answers.most_common())
            elif len(answers) == 1:
                stats["correct" if expected in answers else "wrong"] += 1
                if expected not in answers:
                    print("wrong", i, a+expected+b, answers)
            else:
                stats["multiple" if answers else "empty"] += 1
        print(size, stats)
        print("shared", sorted(target[40] & target[423]), "with 510",
              sorted(target[40] & target[423] & target[510]))
        paired = defaultdict(Counter)
        for (i, a, b, x), (j, c, d, y) in combinations(controls, 2):
            if j-i < size+4 or (a, b) == (c, d):
                continue
            options = counts[a, b].keys() & counts[c, d].keys()
            bucket = paired["same" if x == y else "different"]
            if len(options) == 1:
                bucket["correct" if x == y and x in options else "false"] += 1
            else:
                bucket["multiple" if options else "empty"] += 1
        print(dict(paired))


if __name__ == "__main__":
    main(map(Path, sys.argv[1:]))
