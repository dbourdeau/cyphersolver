"""Compare the outside contexts of the three proposed Medici pair types."""
from collections import Counter
from last_line import transcription
from successor_bases import pairs
from test_alternation import fit

STARTS = ("squared_loop_with_slant", "bar_two_downstrokes", "crossed_right_terminal_bar")
ENDS = ("right_terminal_bar", "right_arm")


def background(rows, face, column):
    masked = {j for i, a, b in pairs(rows, face) if a[6] in STARTS for j in (i, i+1)}
    return [(a[1], a[column], b[column]) for i, a, b in pairs(rows, face)
            if i not in masked and i+1 not in masked and b[6] != "?"]


def main():
    rows = list(transcription())
    for face, other in (("r", "v"), ("v", "r")):
        edges = background(rows, face, 6)
        lines = sorted({a[1] for a in rows if a[0] == face})
        opposite = []
        for omit in lines:
            side = fit([(x, y) for line, x, y in edges if line != omit])
            if side[ENDS[0]] != side[ENDS[1]]:
                opposite.append(omit)
        print(face, "opposite after dropping one line", len(opposite), "/", len(lines))
        for col in (6, 5):
            edges = background(rows, face, col)
            for distinct in (False, True):
                training = [(x, y) for _, x, y in edges]
                if distinct:
                    training = sorted(set(training))
                side = fit(training)
                if col == 6 and not distinct:
                    for target in (True, False):
                        comparisons = Counter()
                        for i, a, b in pairs(rows, other):
                            left = rows[i-1]
                            if a[6] in STARTS[1:] or (a[6] == STARTS[0]) != target:
                                continue
                            if left[:2] != a[:2] or b[6] != ENDS[0] or left[6] not in side:
                                continue
                            if left[6] != b[6]:
                                comparisons[left[6], side[left[6]] == side[b[6]]] += 1
                        print(other, "loop" if target else "control", "unequal bases",
                              sum(n for (_, hit), n in comparisons.items() if hit),
                              "/", sum(comparisons.values()), "distinct left bases", len(comparisons))
                outcomes = Counter()
                for i, a, b in pairs(rows, other):
                    if a[6] not in STARTS:
                        continue
                    left = rows[i-1]
                    if left[:2] != a[:2] or left[col] not in side or b[col] not in side:
                        outcomes[a[6], "skip"] += 1
                    else:
                        outcomes[a[6], "same" if side[left[col]] == side[b[col]] else "different"] += 1
                print(face, "to", other, "base" if col == 6 else "full",
                      "distinct" if distinct else "all", "same/different/skip",
                      [[outcomes[k, v] for v in ("same", "different", "skip")] for k in STARTS])


if __name__ == "__main__":
    main()
