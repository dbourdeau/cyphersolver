"""Predict the next base from recto rules, preserving line breaks and gaps."""
from collections import Counter, defaultdict
from random import Random
from itertools import combinations
from math import comb

from last_line import transcription


def pairs(rows, face):
    for i, (a, b) in enumerate(zip(rows, rows[1:])):
        if a[0] == face and a[:2] == b[:2] and a[6] != "?":
            yield i, a, b


def main():
    rows = list(transcription())
    train = defaultdict(Counter)
    seen = set()
    for _, a, b in pairs(rows, "r"):
        if b[6] != "?":
            train[a[6]][b[6]] += 1
            seen.add((a[5], b[5]))
    rules = {key: next(iter(hist)) for key, hist in train.items()
             if len(hist) == 1 and sum(hist.values()) >= 3}
    for key, value in rules.items():
        print(key, train[key][value], "->", value)

    # None of the three trigger bases carries a detached mark.
    # Hold their positions fixed and permute other bases within mark.
    pools = defaultdict(list)
    for i, row in enumerate(rows):
        if row[0] == "v" and row[6] != "?" and row[6] not in rules:
            pools[row[7]].append(i)
    tests = {}
    novel = {}
    distinct = {}
    for i, a, b in pairs(rows, "v"):
        if a[6] not in rules:
            continue
        key = a[5], b[5]
        if b[6] == "?":
            print(b[2], "unscored", rules[a[6]], b[9])
            continue
        tests[i+1] = rules[a[6]]
        distinct.setdefault(key, i+1)
        if key not in seen:
            novel[i+1] = rules[a[6]]
        print(b[2], b[6], b[7], "new" if key not in seen else "repeat",
              "hit" if b[6] == rules[a[6]] else "miss")
        seen.add(key)

    def score(labels, sample):
        return sum(labels[i] == value for i, value in sample.items())

    labels = [row[6] for row in rows]
    observed = score(labels, tests)
    print("All", observed, "/", len(tests))
    print("First occurrences of new full pairs", score(labels, novel), "/", len(novel))
    # Given the actual targets, permute just the two predicted classes.
    # Repeat with one representative per distinct verso full pair.
    assert set(tests.values()) == {"right_arm", "right_terminal_bar"}
    for indices in (list(tests), list(distinct.values())):
        n = sum(tests[i] == "right_arm" for i in indices)
        correct = sum(labels[i] == tests[i] for i in indices)
        tail = 0
        for arms in combinations(indices, n):
            hits = sum(labels[i] == ("right_arm" if i in arms else "right_terminal_bar")
                       for i in indices)
            tail += hits >= correct
        print("Conditional", correct, "/", len(indices), "tail", tail, "/", comb(len(indices), n))
    # Novelty depends on the observed pair, so only score the full set in shuffles.
    rng = Random(733)
    histogram = Counter()
    for _ in range(10000):
        for indices in pools.values():
            values = [labels[i] for i in indices]
            rng.shuffle(values)
            for i, value in zip(indices, values):
                labels[i] = value
        histogram[score(labels, tests)] += 1
    print("Shuffle scores", sorted(histogram.items()))
    print("At least observed", sum(n for k, n in histogram.items() if k >= observed))


if __name__ == "__main__":
    main()
