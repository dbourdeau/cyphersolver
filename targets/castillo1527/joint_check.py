"""Count inconsistent positions across selected spans without the rest of the key."""
from collections import defaultdict
from itertools import product

from capacity_check import normalize
from replay import rows


def align(start, stop, text):
    """All alignments with only the gaps required by length."""
    text = normalize(text.replace(" ", ""))
    positions = list(range(start, stop + 1))
    delta = len(positions) - len(text)
    if delta == 0:
        yield "-", dict(zip(positions, text, strict=True))
    elif delta == 1:
        for i, pos in enumerate(positions):
            yield f"skip sign {pos}", dict(zip(positions[:i] + positions[i+1:], text, strict=True))
    elif delta == -1:
        for i, letter in enumerate(text):
            yield f"omit {letter}{i+1}", dict(zip(positions, text[:i] + text[i+1:], strict=True))
    else:
        raise ValueError(text)


def conflicts(signs, spans):
    uses = defaultdict(lambda: defaultdict(list))
    for span in spans:
        for pos, value in span.items():
            uses[signs[pos-1]][value].append(pos)
    cost = 0
    details = []
    for sign, values in uses.items():
        if len(values) > 1:
            counts = [len(v) for v in values.values()]
            cost += sum(counts) - max(counts)
            details.append((sign, dict(values)))
    return cost, details


def main():
    signs = [g for r in rows("decipherment.tsv") for g in r["reviewed_groups"].split()]
    for price in ("quinientos e veinte", "quinientos treinta", "quinientos e trinta",
                  "quinientos e treinta"):
        scores = [(gap, conflicts(signs, [span])[0]) for gap, span in align(205, 221, price)]
        print(price, "minimum", min(score for _, score in scores), scores)
    for number in ("quinze", "veinte"):
        for start, end, text in ((498, 498, "a"), (145, 150, "fleyte"),
                                 (205, 221, "quinientos e veinte")):
            witness = next(align(start, end, text))[1]
            print(number, "using", start, [gap for gap, span in align(186, 192, number)
                                          if conflicts(signs, [span, witness])[0] == 0])
    fixed = [(145, 150, "fleyte"), (193, 201, "toneladas"), (202, 204, "por"),
             (205, 215, "quinientos e"), (487, 498, "León e Granada"), (533, 539, "pueblos")]
    common = [next(align(*span))[1] for span in fixed]
    for town in (False, True):
        for date, number, tens in product(("cinco de março", "cinco de mayo"),
                                          ("quinze", "veinte"), ("veinte", "treinta")):
            base = common + ([next(align(431, 437, "pueblos"))[1]] if town else [])
            results = []
            for choices in product(align(62, 73, date), align(186, 192, number), align(216, 221, tens)):
                gaps, spans = zip(*choices)
                cost, details = conflicts(signs, base + list(spans))
                results.append((cost, gaps, details))
            best = min(r[0] for r in results)
            ties = [r for r in results if r[0] == best]
            print("both towns" if town else "later town", date, number, tens,
                  "exceptions", best, "ties", len(ties), "of", len(results))
            print("  gaps by span", [sorted({r[1][i] for r in ties}) for i in range(3)])
            print("  first optimum", ties[0][2])


if __name__ == "__main__":
    main()
