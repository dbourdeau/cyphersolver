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


def outside_reading(signs, words, start, end):
    evidence = defaultdict(Counter)
    for word in words:
        left, right = int(word["first"]), int(word["last"])
        if word["status"] != "read" or (left <= end and right >= start):
            continue
        letters = normalize(word["reading"])
        for sign, letter in zip(signs[left - 1:right], letters, strict=True):
            evidence[sign][letter] += 1
    pattern = []
    counts = []
    for sign in signs[start - 1:end]:
        values = evidence[sign]
        pattern.append(next(iter(values)) if len(values) == 1 else "?")
        counts.append(sum(values.values()))
    print(f"{start}-{end}: {''.join(pattern)}; other read positions per sign: {counts}")
    return "".join(pattern)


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
    price = outside_reading(signs, words, 205, 231)
    for phrase in ("quinientos e veinte pesos de oro", "quinientos e treinta pesos de oro"):
        print(phrase, distance(price, normalize(phrase.replace(" ", ""))))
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
