"""Check Castillo's town list and the two surnames without using either passage for the key."""
from itertools import permutations

from capacity_check import distance, normalize, outside_reading, pattern_at, sign_evidence
from replay import rows


def main():
    signs = [sign for line in rows("decipherment.tsv") for sign in line["reviewed_groups"].split()]
    # Exclude the first mention from the province name through both towns,
    # and the second appearance of the abbreviated name and surname.
    omitted = ((417, 498), (592, 601))
    alignment = rows("word_alignment.tsv")
    words = [
        word for word in alignment
        if all(int(word["last"]) < start or int(word["first"]) > end for start, end in omitted)
    ]
    for start, end in ((417, 425), (460, 464), (467, 475), (593, 601)):
        outside_reading(signs, words, start, end)
    towns = outside_reading(signs, words, 487, 498)
    for first, second in permutations(("León", "Granada", "Bruxelas"), 2):
        phrase = f"{first} e {second}"
        print(phrase, distance(towns, normalize(phrase.replace(" ", ""))))

    # Withhold the whole report about the towns, including its attribution.
    other_words = [w for w in alignment if int(w["last"]) < 500 or int(w["first"]) > 573]
    evidence = sign_evidence(signs, other_words)
    print("Report about the towns, positions 500–573:")
    for word in alignment:
        start, end = int(word["first"]), int(word["last"])
        if 500 <= start and end <= 573:
            pattern, counts = pattern_at(signs, evidence, start, end)
            print(f"{start}-{end}: {pattern}; other read positions per sign: {counts}")


if __name__ == "__main__":
    main()
