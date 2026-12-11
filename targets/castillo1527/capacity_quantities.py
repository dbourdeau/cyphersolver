"""Look for quantity expressions within two edits of the entire disputed capacity."""
from collections import defaultdict
from itertools import product

from calendar_check import DAYS
from capacity_check import distance, normalize, pattern_at, sign_evidence
from replay import rows

MAX_EDITS = 2
UNITS = ("toneladas", "toneles", "toneles machos")


def letters(text):
    return normalize("".join(text.split()))


def cardinals():
    forms = {i: set(words) for i, words in enumerate(DAYS, 1)}
    forms[1] = {"uno", "un", "una"}
    forms[5].add("cinque")
    forms[15].add("quinse")
    forms[20].update(("vint", "vynte", "veint", "veyente", "uent"))
    tens = {20: ("veinte", "veynte", "veint"), 30: ("treinta", "treynta"),
            40: ("cuarenta", "quarenta"), 50: ("cincuenta", "cinquenta"),
            60: ("sesenta",), 70: ("setenta",), 80: ("ochenta",), 90: ("noventa",)}
    for ten, spellings in tens.items():
        forms.setdefault(ten, set()).update(spellings)
        for digit in range(1, 10):
            forms.setdefault(ten + digit, set()).update(
                f"{t} {join} {d}" for t, join, d in product(spellings, ("e", "y"), forms[digit]))
    for digit in range(6, 10):
        forms[10 + digit].update("diez y " + d for d in forms[digit])
    forms[100] = {"cien", "ciento", "çien", "çiento"}
    # Keep all the round forms explicit, including feminine agreement with toneladas.
    hundreds = ("doscientos", "trescientos", "cuatrocientos", "quinientos",
                "seiscientos", "setecientos", "ochocientos", "novecientos")
    for h, word in enumerate(hundreds, 2):
        forms[100 * h] = {word, word[:-2] + "as"}
    forms[1000] = {"mil", "mill"}
    return forms


def phrases(limit):
    forms = cardinals()
    # Normalize before applying the exact length bound. Separators carry no signs.
    numbers = {(n, letters(w), "compound cardinal" if " " in w else "single cardinal")
               for n, words in forms.items() for w in words if len(letters(w)) <= limit}
    for n, value, kind in numbers:
        yield kind, value
        if len(value) + 1 <= limit:
            yield "distributive", "a" + value
        for prefix in ("hasta", "fasta", "unas", "unos", "casi", "quasi", "cerca de", "mas de", "obra de"):
            approx = letters(prefix) + value
            if len(approx) <= limit:
                yield "approximation", approx
        if n < 100 and len("ciento") + len(value) <= limit:
            yield "compound cardinal", "ciento" + value
        for m, other, _ in numbers:
            if m <= n or len(value) + 1 + len(other) > limit:
                continue
            for first, connector in (("", "a"), ("", "o"), ("", "u"), ("", "hasta"), ("entre", "e"), ("entre", "y")):
                if connector == "u" and not other.startswith("o"):
                    continue
                phrase = letters(first + value + connector + other)
                if len(phrase) <= limit:
                    yield "range", phrase


def near_matches(pattern):
    matches = defaultdict(set)
    for unit in UNITS:
        unit_letters = letters(unit)
        # A split incurs the sum of its independent prefix and suffix edit costs.
        splits = [(pattern[:i], distance(pattern[i:], unit_letters)) for i in range(len(pattern) + 1)]
        splits = [(prefix, cost) for prefix, cost in splits if cost <= MAX_EDITS]
        if not splits:
            continue
        limit = max(len(prefix) + MAX_EDITS - cost for prefix, cost in splits)
        for kind, number in set(phrases(limit)):
            costs = [cost + distance(prefix, number) for prefix, cost in splits
                     if abs(len(number) - len(prefix)) + cost <= MAX_EDITS]
            if costs and min(costs) <= MAX_EDITS:
                matches[min(costs), kind, unit].add(number)
    return matches


def main():
    signs = [t for l in rows("decipherment.tsv") for t in l["reviewed_groups"].split()]
    training = [w for w in rows("word_alignment.tsv") if w["status"] == "read" and
                all(int(w["last"]) < a or int(w["first"]) > b for a, b in ((142, 158), (179, 204)))]
    for label, words in (("outside", training), ("without que", [w for w in training if normalize(w["reading"]) != "que"])):
        pattern, _ = pattern_at(signs, sign_evidence(signs, words), 186, 201)
        print(label, pattern)
        for example in ("quinze a veinte toneladas", "dos o tres toneladas",
                        "veynte e çinco toneladas", "siete toneladas u ocho",
                        "quinze toneladas e media"):
            print(example, distance(pattern, letters(example)))
        for group, matches in sorted(near_matches(pattern).items()):
            print(*group, *sorted(matches))


if __name__ == "__main__":
    main()
