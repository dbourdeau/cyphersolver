"""Compare consecutive encipherments of a letter within uninterrupted read text."""
from collections import Counter, defaultdict
from math import log2
from random import Random
from statistics import mean

from capacity_check import normalize
from replay import decode, rows


def read_occurrences():
    signs = [(line[:4], sign) for line, _, _, labels, _ in decode() for sign in labels.split()]
    occurrences = []
    for word in rows("word_alignment.tsv"):
        if word["status"] != "read":
            continue
        offset = int(word["first"]) - 1
        spelling = normalize(word["reading"])
        assert len(spelling) == int(word["last"]) - offset
        for j, letter in enumerate(spelling):
            face, sign = signs[offset + j]
            occurrences.append((offset + j + 1, face, spelling, j, letter, sign))
    return occurrences


def consecutive_pairs(occurrences):
    previous = {}
    pairs = []
    for i, (pos, face, _, _, letter, _) in enumerate(occurrences):
        if i == 0 or occurrences[i - 1][:2] != (pos - 1, face):
            previous.clear()
        if letter in previous:
            pairs.append((previous[letter], i))
        previous[letter] = i
    return pairs


def transfer(occurrences, pairs):
    """Predict reuse on the opposite face, testing only word types unseen in training."""
    faces = sorted({row[1] for row in occurrences})
    vocabulary = defaultdict(set)
    for _, _, _, _, letter, sign in occurrences:
        vocabulary[letter].add(sign)
    for face in faces:
        counts = Counter((r[4], r[5]) for r in occurrences if r[1] == face)
        totals = Counter(r[4] for r in occurrences if r[1] == face)
        words = {r[2] for r in occurrences if r[1] == face}
        training, test = [], []
        for i, j in pairs:
            start, end = occurrences[i], occurrences[j]
            letter, prior_sign = start[-2:]
            # Add-half smoothing uses the edition's sign inventory on both faces.
            prob = (counts[letter, prior_sign] + 0.5) / (totals[letter] + 0.5 * len(vocabulary[letter]))
            example = (prob, prior_sign == end[-1])
            if end[1] == face:
                training.append(example)
            elif end[2] not in words:
                test.append(example)

        def gain(examples, factor):
            return sum(repeat * log2(factor) - log2(1 + prob * (factor - 1))
                       for prob, repeat in examples)

        factors = [2 ** (-3 + k / 20) for k in range(101)]
        factor = max(factors, key=lambda f: gain(training, f))
        print(f"  train {face}: factor {factor:.3f}, {len(test)} other-face pairs, "
              f"gain {gain(test, factor) / len(test):+.3f} bits/pair")


def check_e(occurrences, title):
    pairs = consecutive_pairs(occurrences)
    short = [(i, j) for i, j in pairs if occurrences[j][-2] == "e"
             and occurrences[j][0] - occurrences[i][0] <= 6]
    repeats = [(occurrences[i][0], occurrences[j][0]) for i, j in short
               if occurrences[i][-1] == occurrences[j][-1]]
    print(f"{title}: e repeats on {len(repeats)}/{len(short)} short pairs: {repeats}")


def report():
    occ = read_occurrences()
    pairs = consecutive_pairs(occ)
    near = [(i, j) for i, j in pairs if occ[j][0] - occ[i][0] <= 6]
    far = [(i, j) for i, j in pairs if occ[j][0] - occ[i][0] > 6]
    signs = [row[-1] for row in occ]
    groups = defaultdict(list)
    for i, (_, face, word, offset, letter, _) in enumerate(occ):
        groups[face, letter, word, offset].append(i)
    # Exchange vectors between word positions of equal multiplicity. Each vector
    # retains the order and identity of sign repetitions at that lexical position.
    blocks = defaultdict(list)
    for (face, letter, _, _), indices in groups.items():
        blocks[face, letter, len(indices)].append(indices)

    def count(labels, subset):
        return sum(labels[i] == labels[j] for i, j in subset)

    rng = Random(4375)
    subsets = [pairs, near, far]
    trials = [[] for _ in subsets]
    for _ in range(9999):
        shuffled = signs.copy()
        for vectors in blocks.values():
            if len(vectors) < 2:
                continue
            sources = vectors.copy()
            rng.shuffle(sources)
            for destination, source in zip(vectors, sources):
                for j, i in zip(destination, source):
                    shuffled[j] = signs[i]
        for results, subset in zip(trials, subsets):
            results.append(count(shuffled, subset))

    for title, subset, results in zip(("all", "gap <= 6", "gap > 6"), subsets, trials):
        observed = count(signs, subset)
        p = (1 + sum(x <= observed for x in results)) / (len(results) + 1)
        print(f"{title}: {observed}/{len(subset)}, permutation mean {mean(results):.2f}, "
              f"one-sided p={p:.4f}")
    check_e(occ, "Accepted words")
    # Replay values attested in accepted words onto the uncertain spans as well.
    # Unknown labels interrupt the run, just like a gap between accepted words.
    key = {sign: letter for _, _, _, _, letter, sign in occ}
    inferred = []
    pos = 0
    for line, _, _, labels, _ in decode():
        for sign in labels.split():
            pos += 1
            if sign in key:
                inferred.append((pos, line[:4], "", 0, key[sign], sign))
    check_e(inferred, "All positions with locally witnessed labels")
    print("Single repeat-odds multiplier fitted on all pairs of the training face:")
    transfer(occ, pairs)


if __name__ == "__main__":
    report()
