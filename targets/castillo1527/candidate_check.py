"""Replay the fare, capacity and town candidate comparisons in PR 1847."""
from collections import Counter
from itertools import permutations

from capacity_check import distance, find_phrase, normalize, pattern_at, sign_evidence
from replay import rows


def number_spellings(one):
    """Return the spellings tested for numbers 1–99."""
    units = [one, *"dos tres quatro cinco seys siete ocho nueve".split()]
    numbers = dict(enumerate(units, 1))
    numbers.update(enumerate("diez onze doze treze catorze quinze".split(), 10))
    numbers.update({16 + i: f"diez e {unit}" for i, unit in enumerate(units[5:])})
    decades = "veynte treynta quarenta cinquenta sesenta setenta ochenta noventa".split()
    for index, decade in enumerate(decades, 2):
        numbers[10 * index] = decade
        numbers.update({10 * index + i: f"{decade} e {unit}" for i, unit in enumerate(units, 1)})
    return numbers


def evidence_trials(signs, words):
    yield "all", sign_evidence(signs, words)
    for spelling in sorted({normalize(word["reading"]) for word in words}):
        remaining = [word for word in words if normalize(word["reading"]) != spelling]
        yield spelling, sign_evidence(signs, remaining)


def fixed_span(signs, words, span, candidates):
    normalized = {label: normalize(phrase.replace(" ", "")) for label, phrase in candidates.items()}
    results = Counter()
    for omitted, evidence in evidence_trials(signs, words):
        mask, _ = pattern_at(signs, evidence, *span)
        ranking = sorted((distance(mask, phrase), label) for label, phrase in normalized.items())
        best = tuple(label for score, label in ranking if score == ranking[0][0])
        if omitted == "all":
            print(f"  {mask} — nearest candidates: {ranking[:6]}")
        else:
            results[best] += 1
            if len(best) > 1:
                print(f"  Omitting {omitted}: {mask}, tied {best}")
    print(f"  Best candidates across omissions: {dict(results)}")


def towns(signs, recto):
    names = ("leon", "granada", "bruxelas")
    phrases = [first + "e" + second for first, second in permutations(names, 2)]
    results = Counter()
    for omitted, evidence in evidence_trials(signs, recto):
        mask, _ = pattern_at(signs, evidence, 1, len(signs))
        ranking = sorted((*find_phrase(mask, phrase), phrase) for phrase in phrases)
        best_cost = ranking[0][0]
        best = tuple((phrase, tuple(spans)) for cost, spans, phrase in ranking if cost == best_cost)
        if omitted == "all":
            print(f"  Whole folio: {best_cost} edits, {best}; next costs {ranking[1][0]}")
        else:
            results[best] += 1
    print(f"  Best candidates across omissions: {dict(results)}")
    fixed_span(signs, recto, (487, 498), {phrase: phrase for phrase in phrases})


def main():
    signs = [sign for line in rows("decipherment.tsv") for sign in line["reviewed_groups"].split()]
    words = rows("word_alignment.tsv")
    by_face = {
        face: [word for word in words if word["status"] == "read"
               and word["from"].startswith(face) and word["to"].startswith(face)]
        for face in ("179r", "179v")
    }
    price_types = {normalize(word["reading"]) for word in words if 205 <= int(word["first"]) <= 231}
    price_evidence = [word for word in by_face["179v"] if normalize(word["reading"]) not in price_types]
    prices = {"500": "quinientos pesos de oro"}
    prices.update({
        str(500 + value): f"quinientos e {number} pesos de oro"
        for value, number in number_spellings("un").items()
    })

    print("Fare")
    fixed_span(signs, price_evidence, (205, 231), prices)

    print("Capacity")
    capacities = {
        f"{value:02d} {unit}": f"{number} {unit}"
        for value, number in number_spellings("una").items()
        for unit in ("toneladas", "toneles")
    }
    fixed_span(signs, by_face["179v"], (186, 201), capacities)

    print("Towns")
    towns(signs, by_face["179r"])


if __name__ == "__main__":
    main()
