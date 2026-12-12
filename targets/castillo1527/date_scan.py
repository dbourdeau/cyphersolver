"""Find minimal sets of read word occurrences locating the proposed date."""

from calendar import monthrange
from collections import defaultdict
from itertools import combinations

from calendar_check import DAYS, MONTHS
from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows

TARGET = (60, 5, 3)
EXAMPLES = ((46, 245, 406, 500), (22, 115, 297, 427), (13, 222, 270, 321))


def dates():
    # primero is already in DAYS[0].
    other = [(x, (x,)) for x in ("fin", "fines", "principio", "mediados", "postrero")]
    for m, months in enumerate(MONTHS, 1):
        numbered = enumerate(DAYS[: monthrange(1527, m)[1]], 1)
        for d, days in [*numbered, *other]:
            for phrase in sorted(
                {
                    normalize(f"en{x}de{y}".replace(" ", ""))
                    for x in days
                    for y in months
                }
            ):
                yield d, m, phrase


def conflicts(signs, training):
    # One bit per occurrence. Since the training assignments agree, removing
    # any subset can only turn known letters into wildcards.
    evidence = sign_evidence(signs, training)
    assert all(len(values) == 1 for values in evidence.values())
    sources = defaultdict(int)
    for i, w in enumerate(training):
        for s in signs[int(w["first"]) - 1 : int(w["last"])]:
            sources[s] |= 1 << i
    masks = [sources[s] for s in signs]
    values, _ = pattern_at(signs, evidence, 1, len(signs))
    for d, m, phrase in dates():
        for start in range(len(signs) - len(phrase) + 1):
            cut = 0
            for i, c in enumerate(phrase, start):
                if values[i] != c:
                    cut |= masks[i]
            yield (start + 1, d, m), phrase, cut


def main():
    signs = [
        s for line in rows("decipherment.tsv") for s in line["reviewed_groups"].split()
    ]
    training = [
        w
        for w in rows("word_alignment.tsv")
        if w["status"] == "read"
        and (int(w["last"]) < 60 or int(w["first"]) > 73)
        # Preserve the 12 December sample before con, toneladas and pobló were counted.
        and int(w["first"]) not in (74, 193, 460, 575)
    ]
    starts = [int(w["first"]) for w in training]
    rivals = {}
    matches = set()
    for loc, phrase, cut in conflicts(signs, training):
        if not cut:
            matches.add(loc)
        if loc != TARGET:
            rivals.setdefault(cut, (loc, phrase))
    assert matches == {TARGET}
    cuts = sorted(rivals, key=int.bit_count)
    print(len(training), "occurrences;", len(list(dates())), "normalized phrases")
    for c in cuts[:3]:
        print(rivals[c], "excluded by", [a for i, a in enumerate(starts) if c >> i & 1])

    # Every sufficient subset must hit even the smallest conflict set.
    # Generate it once by fixing the first selected member of that set.
    anchors = [a for i, a in enumerate(starts) if cuts[0] >> i & 1]
    for k in range(1, 5):
        solutions = set()
        for j, a in enumerate(anchors):
            pool = [b for b in starts if b not in anchors[: j + 1]]
            for others in combinations(pool, k - 1):
                group = (a, *others)
                bits = sum(1 << starts.index(b) for b in group)
                if all(bits & c for c in cuts):
                    solutions.add(tuple(sorted(group)))
        print(k, "words:", len(solutions), "sufficient subsets")
        if solutions:
            break
    for group in EXAMPLES:
        assert group in solutions
        words = [training[starts.index(a)] for a in group]
        print(
            group,
            [w["reading"] for w in words],
            pattern_at(signs, sign_evidence(signs, words), 60, 73)[0],
        )


if __name__ == "__main__":
    main()
