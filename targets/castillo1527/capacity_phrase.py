"""Compare the entire proposed vessel capacity with both units in the 1519 fleet account."""
import gzip
import json
from pathlib import Path

from capacity_check import distance, normalize, pattern_at, sign_evidence
from replay import rows


LEXICON = Path(__file__).resolve().parents[2] / "lang/lexicons/es.json.gz"
CONTROLS = ("quince", "quinze", "quienze", "veinte", "veynte")


def compare_unit(pattern, vocabulary, unit):
    # An alignment crosses the start of the unit after some prefix of the cipher.
    # Minimizing over all such splits gives the same distance as joining the words.
    suffix_costs = [distance(pattern[split:], unit) for split in range(len(pattern) + 1)]
    lower = min(suffix_costs)
    print(f"{unit}, best possible unit cost {lower} after",
          [split for split, cost in enumerate(suffix_costs) if cost == lower], "signs")
    best = distance(pattern, "quinze" + unit)
    winners = set()
    for split, suffix_cost in enumerate(suffix_costs):
        if suffix_cost > best:
            continue
        prefix = pattern[:split]
        for word in vocabulary:
            if abs(len(word) - split) + suffix_cost > best:
                continue
            cost = distance(prefix, word) + suffix_cost
            if cost < best:
                best = cost
                winners.clear()
            if cost == best:
                winners.add(word)
    print(f"Lowest whole-phrase cost {best}:", sorted(winners))
    print("Controls:", [(word, distance(pattern, normalize(word) + unit)) for word in CONTROLS])


def main():
    signs = [sign for line in rows("decipherment.tsv") for sign in line["reviewed_groups"].split()]
    omitted = ((142, 158), (179, 204))
    training = [word for word in rows("word_alignment.tsv") if word["status"] == "read" and
                all(int(word["last"]) < first or int(word["first"]) > last for first, last in omitted)]
    with gzip.open(LEXICON, "rt", encoding="utf-8") as handle:
        vocabulary = {normalize(w) for w in json.load(handle) if w.isalpha()}
    vocabulary.update(normalize(w) for w in CONTROLS)
    print("Distinct normalized words:", len(vocabulary))
    without_que = [w for w in training if normalize(w["reading"]) != "que"]
    for label, words in (("All outside words", training), ("All que withheld", without_que)):
        pattern, counts = pattern_at(signs, sign_evidence(signs, words), 186, 201)
        print(label, pattern, counts)
        for unit in ("toneladas", "toneles"):
            compare_unit(pattern, vocabulary, unit)

    for w in training:
        first, last = int(w["first"]), int(w["last"])
        for pos in range(first, last + 1):
            if signs[pos - 1] == signs[185]:  # first sign of the proposed number
                print("Witness for position 186:", pos, w["reading"])
    types = {normalize(w["reading"]) for w in training}
    print("Omitting each training word in turn, ties or reversals for quince/veinte:")
    for omitted_word in sorted(types):
        reduced = [w for w in training if normalize(w["reading"]) != omitted_word]
        pattern, _ = pattern_at(signs, sign_evidence(signs, reduced), 186, 201)
        fifteen = distance(pattern, "quincetoneladas")
        twenty = distance(pattern, normalize("veintetoneladas"))
        if twenty <= fifteen:
            print(omitted_word, pattern, fifteen, twenty)
    print("Word types tested:", len(types))


if __name__ == "__main__":
    main()
