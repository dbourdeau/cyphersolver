"""Minimum inconsistent uses of signs across the proposed Castillo text."""
from collections import Counter, defaultdict
from itertools import product

from joint_check import align, conflicts
from replay import rows


def fit(signs, changes=None, accepted_only=False):
    fixed, variable = [], {}
    for word in rows("word_alignment.tsv"):
        start, end = int(word["first"]), int(word["last"])
        if word["status"] not in ("read", "probable") or start == 28:
            continue
        if accepted_only and word["status"] != "read":
            continue
        text = (changes or {}).get(start, word["reading"])
        choices = list(align(start, end, text))
        if len(choices) == 1:
            fixed.append(choices[0][1])
        else:
            variable[start] = choices
    # Only count the labels touched by a variable alignment in the inner loop.
    touched = {signs[i-1] for options in variable.values()
               for _, span in options for i in span}
    constant = conflicts(signs, [{i: v for i, v in span.items()
                                  if signs[i-1] not in touched} for span in fixed])[0]
    base = defaultdict(Counter)
    for span in fixed:
        for i, v in span.items():
            if signs[i-1] in touched:
                base[signs[i-1]][v] += 1
    scores = {}
    for combination in product(*variable.values()):
        counts = defaultdict(Counter, {s: c.copy() for s, c in base.items()})
        for gap, span in combination:
            for i, v in span.items():
                counts[signs[i-1]][v] += 1
        scores[tuple(g for g, _ in combination)] = constant + sum(
            sum(c.values()) - max(c.values()) for c in counts.values())
    best = min(scores.values())
    winners = [g for g, score in scores.items() if score == best]
    print(changes or ('accepted' if accepted_only else 'draft'), len(scores), best, len(winners))
    if changes:
        for index, start in enumerate(variable):
            if start in changes:
                print(start, sorted({g[index] for g in winners}))
    if not changes:
        for index, start in enumerate(variable):
            costs = defaultdict(set)
            for gaps, score in scores.items():
                costs[score].add(gaps[index])
            print(start, sorted(costs[best]), 'best other',
                  min((s for s in costs if costs[s] - costs[best]), default=None))
        choice = [dict(options)[gap] for options, gap in zip(variable.values(), winners[0])]
        cost, details = conflicts(signs, fixed + choice)
        assert cost == best
        print('conflicting labels', len(details), [s for s, _ in details])


if __name__ == "__main__":
    for column in ("cipher_groups", "reviewed_groups"):
        print(column)
        signs = [g.lstrip("?") for r in rows("decipherment.tsv") for g in r[column].split()]
        fit(signs, accepted_only=True)
        fit(signs)
        for start, text in [(37, "llegamos"), (69, "mayo"), (145, "flete"),
                            (186, "veinte"), (216, "treinta"), (329, "hallemos"),
                            (467, "Hernandos")]:
            fit(signs, {start: text})
        if column == "reviewed_groups":
            assert signs[54] == signs[71] == "dark4"
            split = signs.copy()
            split[71] = "separate72"
            print("hypothetical split at 72")
            fit(split)
            fit(split, {69: "mayo"})
