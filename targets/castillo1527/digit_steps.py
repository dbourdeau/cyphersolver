"""Compare same-length digit labels differing at exactly one digit (stdlib)."""
from itertools import combinations, permutations
from random import Random

from capacity_check import sign_evidence
from replay import rows


def step(a, b):
    if len(a) != len(b):
        return 0
    differences = [abs(int(x) - int(y)) for x, y in zip(a, b) if x != y]
    return differences[0] if len(differences) == 1 else 0


def sample(column, minimum=1, omit=()):
    signs = " ".join(r[column] for r in rows("decipherment.tsv")).replace("?", "").split()
    words = [w for w in rows("word_alignment.tsv")
             if not any(int(w["first"]) <= b and a <= int(w["last"]) for a, b in omit)]
    data = sign_evidence(signs, words)
    return {k: next(iter(data[k])) for k in sorted(filter(str.isdigit, data), key=int)
            if len(data[k]) == 1 and sum(data[k].values()) >= minimum}


def edges(labels):
    pairs = [[] for _ in range(10)]
    for i, j in combinations(range(len(labels)), 2):
        pairs[step(labels[i], labels[j])].append((i, j))
    return pairs[1:]


def counts(pairs, values):
    return [sum(values[i] == values[j] for i, j in group) for group in pairs]


def report(data):
    labels, values = list(data), list(data.values())
    pairs = edges(labels)
    print(len(labels), "labels", list(zip(counts(pairs, values), map(len, pairs))))
    print("step 5:", " ".join(f"{labels[i]}/{labels[j]}={values[i]}{values[j]}"
                               for i, j in pairs[4]))


def main():
    data = sample("reviewed_groups")
    report(data)
    print("omit both Honduras spans and the freight, capacity and price")
    report(sample("reviewed_groups", omit=((52, 59), (137, 231), (321, 328))))
    print("original, unanimous only")
    report(sample("cipher_groups"))
    print("reviewed, two or more witnesses")
    report(sample("reviewed_groups", 2))
    for label in ("3", "24", "68"):
        print(label, "neighbors", [(k, v) for k, v in data.items() if step(label, k) == 5])

    labels = list(data)
    singles = [v for k, v in data.items() if len(k) == 1]
    doubles = [v for k, v in data.items() if len(k) == 2]
    assert singles + doubles == list(data.values())
    for part, values in (("single", singles), ("double", doubles)):
        subset = labels[:len(singles)] if part == "single" else labels[len(singles):]
        print(part, counts(edges(subset), values)[4], "/", len(edges(subset)[4]))

    pairs = edges(labels[:len(singles)])
    observed = counts(pairs, singles)[4]
    outcomes = [counts(pairs, p) for p in sorted(set(permutations(singles)))]
    print("single permutations", len(outcomes), "at least observed at step 5 / any step",
          sum(c[4] >= observed for c in outcomes), sum(max(c) >= observed for c in outcomes))

    pairs = edges(labels)
    observed = counts(pairs, singles + doubles)[4]
    rng = Random(1527)
    fixed = any_step = 0
    for _ in range(50000):
        rng.shuffle(singles)
        rng.shuffle(doubles)
        c = counts(pairs, singles + doubles)
        fixed += c[4] >= observed
        any_step += max(c) >= observed
    print("joint shuffles 50000 at least observed at step 5 / any step", fixed, any_step)


if __name__ == "__main__":
    main()
