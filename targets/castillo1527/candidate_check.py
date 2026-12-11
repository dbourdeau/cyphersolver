"""Replay the fare, capacity and town candidate comparisons in PR 1847."""
from collections import Counter
from itertools import permutations, product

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


def sign_conflicts(signs, evidence, spans):
    values = {}
    for positions, phrase in spans:
        for position, letter in zip(positions, normalize(phrase), strict=True):
            sign = signs[position - 1]
            values.setdefault(sign, set(evidence[sign])).add(letter)
    return sorted(sign for sign, letters in values.items() if len(letters) > 1)


def vessel_and_capacity(signs, words):
    evidence = sign_evidence(signs, words)
    for vessel, number in product(("barco", "barca", "batel", "navio"), ("quinze", "veynte")):
        phrase = f"un{vessel}de{number}toneladas"
        results = []
        for omitted in range(186, 193):
            positions = [position for position in range(177, 202) if position != omitted]
            clashes = sign_conflicts(signs, evidence, [(positions, phrase)])
            results.append((len(clashes), omitted, clashes))
        best = min(count for count, _, _ in results)
        print(f"  Joint vessel and capacity, {vessel} {number}: "
              f"{[result for result in results if result[0] == best]}")


def joint_freight(signs, words):
    held_out = ((142, 158), (179, 231))
    outside = [
        word for word in words
        if all(int(word["last"]) < start or int(word["first"]) > end
               for start, end in held_out)
    ]
    for face in ("179r", "179v"):
        evidence = sign_evidence(signs, [
            word for word in outside
            if word["from"].startswith(face) and word["to"].startswith(face)
        ])
        for freight, number in product(("flete", "fleite"), ("quinze", "veynte")):
            results = []
            for omitted in range(186, 193):
                spans = (
                    ([p for p in range(145, 151) if (freight, p) != ("flete", 148)], freight),
                    ([p for p in range(186, 202) if p != omitted], number + "toneladas"),
                    (range(205, 232), "quinientoseveyntepesosdeoro"),
                )
                clashes = sign_conflicts(signs, evidence, spans)
                results.append((len(clashes), omitted, clashes))
            best = min(count for count, _, _ in results)
            print(f"  {face} {freight} {number}: {[r for r in results if r[0] == best]}")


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

    vessels = (
        "barco", "barca", "batel", "navio", "nao", "caravela",
        "bergantin", "patache", "galeon", "fusta", "urca",
    )
    vessel_phrases = {vessel: f"un {vessel} de" for vessel in vessels}
    for face, face_words in by_face.items():
        outside = [word for word in face_words
                   if int(word["last"]) < 177 or int(word["first"]) > 231]
        print(f"Vessel, {face}")
        fixed_span(signs, outside, (177, 185), vessel_phrases)
        vessel_and_capacity(signs, outside)

        evidence = sign_evidence(signs, outside)
        # Scan both a window around the vessel clause and the complete recto.
        for start, end in ((169, 204), (1, 365)):
            mask, _ = pattern_at(signs, evidence, start, end)
            hits = []
            for vessel, phrase in vessel_phrases.items():
                cost, spans = find_phrase(mask, normalize(phrase.replace(" ", "")))
                if cost <= 1:
                    hits.append((vessel, cost,
                                 [(left + start - 1, right + start - 1)
                                  for left, right in spans]))
            print(f"  One-edit or exact matches in {start}–{end}: {hits}")

    print("Capacity")
    capacities = {
        f"{value:02d} {unit}": f"{number} {unit}"
        for value, number in number_spellings("una").items()
        for unit in ("toneladas", "toneles")
    }
    fixed_span(signs, by_face["179v"], (186, 201), capacities)

    print("Joint freight, capacity and fare (conflict count, omitted position, signs)")
    joint_freight(signs, words)

    print("Towns")
    towns(signs, by_face["179r"])


if __name__ == "__main__":
    main()
