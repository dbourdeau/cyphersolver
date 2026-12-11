"""Check the vessel and quantities against sign values witnessed elsewhere in the letter."""
import argparse
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

from replay import rows


def normalize(text):
    letters = (c for c in unicodedata.normalize("NFD", text.lower()) if not unicodedata.combining(c))
    return "".join(letters).replace("v", "u").replace("y", "i")


def sign_evidence(signs, words):
    evidence = defaultdict(Counter)
    for word in words:
        left, right = int(word["first"]), int(word["last"])
        if word["status"] != "read":
            continue
        letters = normalize(word["reading"])
        for sign, letter in zip(signs[left - 1:right], letters, strict=True):
            evidence[sign][letter] += 1
    return evidence


def pattern_at(signs, evidence, start, end):
    pattern = []
    counts = []
    for sign in signs[start - 1:end]:
        values = evidence[sign]
        pattern.append(next(iter(values)) if len(values) == 1 else "?")
        counts.append(sum(values.values()))
    return "".join(pattern), counts


def outside_reading(signs, words, start, end):
    other_words = [w for w in words if int(w["last"]) < start or int(w["first"]) > end]
    pattern, counts = pattern_at(signs, sign_evidence(signs, other_words), start, end)
    print(f"{start}-{end}: {pattern}; other read positions per sign: {counts}")
    return pattern


def distance(pattern, word):
    # One unknown can match any one letter. Any insertion, deletion or substitution costs one.
    previous = list(range(len(word) + 1))
    for i, symbol in enumerate(pattern, 1):
        current = [i]
        for j, letter in enumerate(word, 1):
            mismatch = symbol != "?" and symbol != letter
            current.append(min(previous[j] + 1, current[-1] + 1, previous[j - 1] + mismatch))
        previous = current
    return previous[-1]


def find_phrase(mask, candidate):
    """Return the least edit cost and all tied one-based spans anywhere in the mask."""
    # A zero in every starting column lets the match begin after any prefix.
    previous = [0] * (len(mask) + 1)
    for i, letter in enumerate(candidate, 1):
        current = [i]
        for j, sign in enumerate(mask, 1):
            mismatch = sign != "?" and sign != letter
            current.append(min(previous[j] + 1, current[-1] + 1, previous[j - 1] + mismatch))
        previous = current
    cost = min(previous)
    spans = []
    for end, score in enumerate(previous):
        if score != cost:
            continue
        # Back-check tied ends. Length differences alone cost one per letter.
        for size in range(max(1, len(candidate) - cost), min(end, len(candidate) + cost) + 1):
            if distance(mask[end - size:end], candidate) == cost:
                spans.append((end - size + 1, end))
    return cost, spans


def compare_freight_spellings(signs, words):
    # Keep the whole price out of the evidence, even where its words recur on the verso.
    price_types = {normalize(w["reading"]) for w in words if 205 <= int(w["first"]) <= 231}
    source = [
        w for w in words
        if w["from"].startswith("179v") and w["status"] == "read"
        and normalize(w["reading"]) not in price_types
    ]
    evidence = sign_evidence(signs, source)
    tens, counts = pattern_at(signs, evidence, 216, 221)
    print("Tens from other verso word types:", tens, counts)

    # The 20 May letter supplies these spellings. Allow one omission anywhere
    # in the longer phrase so its length alone cannot decide the comparison.
    pattern, _ = pattern_at(signs, evidence, 205, 231)
    twenty = normalize("quinientos e veynte pesos de oro".replace(" ", ""))
    thirty = normalize("quinientos e treynta pesos de oro".replace(" ", ""))

    def conflicts(candidate):
        return sum(p != "?" and p != c for p, c in zip(pattern, candidate, strict=True))

    omissions = [conflicts(thirty[:i] + thirty[i + 1:]) for i in range(len(thirty))]
    print("Whole price from the verso:", pattern)
    print("Known-letter conflicts, veynte / treynta (one omission allowed for treynta):",
          conflicts(twenty), min(omissions))

    recto_size = sum(len(row["reviewed_groups"].split()) for row in rows("decipherment.tsv")
                     if row["folio_line"].startswith("179r"))
    recto, _ = pattern_at(signs, evidence, 1, recto_size)
    for candidate in (twenty, thirty, normalize("veynte"), normalize("treynta")):
        cost, spans = find_phrase(recto, candidate)
        print(candidate, "minimum cost", cost, "at", len(spans), "span(s):", spans)
        if candidate in (twenty, thirty):
            elsewhere = min(find_phrase(region, candidate)[0] for region in (recto[:204], recto[231:]))
            print("Minimum wholly outside positions 205–231:", elsewhere)

    # A repeated word can support several key values. Omit all its examples together.
    source_types = sorted({normalize(w["reading"]) for w in source})
    outcomes = Counter()
    for omitted in source_types:
        remaining = [w for w in source if normalize(w["reading"]) != omitted]
        mask, _ = pattern_at(signs, sign_evidence(signs, remaining), 1, recto_size)
        trial = []
        for candidate in (twenty, thirty):
            cost, spans = find_phrase(mask, candidate)
            trial.append((cost, tuple(spans)))
        outcomes[tuple(trial)] += 1
    for result, count in outcomes.items():
        print("Verso word types omitted one at a time:", count, "with result", result)


def compare_capacity_initial(signs, words):
    # Exclude all instances of both repeated words, the price numerator, and
    # the two passages containing the proposed freight and tonnage readings.
    outside = [
        w for w in words
        if normalize(w["reading"]) not in {"que", "nos", "quinientos"}
        and all(int(w["last"]) < a or int(w["first"]) > b for a, b in ((142, 158), (179, 204)))
    ]
    evidence = sign_evidence(signs, outside)
    for start, end in ((123, 128), (232, 237), (186, 201)):
        print(f"Capacity comparison at {start}-{end}:", *pattern_at(signs, evidence, start, end))

    offset = 0
    for face in ("179r", "179v"):
        face_size = sum(len(line["reviewed_groups"].split()) for line in rows("decipherment.tsv")
                        if line["folio_line"].startswith(face))
        masked, _ = pattern_at(signs, evidence, offset + 1, offset + face_size)
        for match in re.finditer(r"(?=(.uenos))", masked):
            print(face, offset + match.start() + 1, match.group(1))
        offset += face_size

    stringent = sign_evidence(signs, [w for w in outside if normalize(w["reading"]) != "quisiese"])
    print("Also omitting quisiese at 232-237:", *pattern_at(signs, stringent, 232, 237))
    if signs[122] != signs[185]:
        raise ValueError("The opening signs at 123 and 186 have different transcriptions")
    capacity, _ = pattern_at(signs, evidence, 186, 201)
    for initial in ("?", "q"):
        phrase = initial + capacity[1:]
        print(phrase, "edits for quinze / veynte toneladas:",
              *(distance(phrase, normalize(n + "toneladas")) for n in ("quinze", "veynte")))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("texts", nargs="*", type=Path, help="optional UTF-8 text layers to search for whole words")
    args = parser.parse_args()
    signs = [sign for row in rows("decipherment.tsv") for sign in row["reviewed_groups"].split()]
    words = rows("word_alignment.tsv")
    vessel = outside_reading(signs, words, 179, 183)
    for spelling in ("barco", "barca", "batel", "navío", "caravela"):
        print(spelling, distance(vessel, normalize(spelling)))
    number = outside_reading(signs, words, 186, 192)
    unit = outside_reading(signs, words, 193, 201)
    outside_reading(signs, words, 202, 204)  # Preposition before the price.
    price = outside_reading(signs, words, 205, 231)
    for phrase in ("quinientos e veinte pesos de oro", "quinientos e treinta pesos de oro"):
        print(phrase, distance(price, normalize(phrase.replace(" ", ""))))
    compare_freight_spellings(signs, words)
    compare_capacity_initial(signs, words)
    for spelling in ("quinze", "quince", "quienze"):
        print(spelling, distance(number, spelling))
    if args.texts:
        vocabulary = set()
        for path in args.texts:
            vocabulary.update(normalize(w) for w in re.findall(r"[^\W\d_]+", path.read_text(encoding="utf-8")))
        for pattern in (number, unit):
            nearby = {w: distance(pattern, w) for w in vocabulary if abs(len(w) - len(pattern)) <= 1}
            for edits in (0, 1):
                print(f"{pattern}, {edits} edits:", sorted(w for w, d in nearby.items() if d == edits))


if __name__ == "__main__":
    main()
