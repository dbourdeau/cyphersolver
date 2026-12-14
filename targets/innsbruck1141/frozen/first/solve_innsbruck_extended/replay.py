from csv import DictReader
from itertools import permutations
from pathlib import Path
import re

BASE = Path(__file__).resolve().parent
lines = [line.split() for line in (BASE / "COD1141_FROZEN.txt").read_text().splitlines()]
with (BASE / "ANCHORS.tsv").open() as source:
    anchors = list(DictReader(source, delimiter="\t"))

vowels = "aeiou"
stams = dict(zip("bf^px", vowels))
with_k = dict(zip("bfkpx", vowels))
tall = dict(zip("12345", vowels))
stroke_token = re.compile(r"p[12345?]|.")

def reading_compatible(word, expected, mapping):
    return len(word) == len(expected) and all(
        actual == plain or mapping.get(actual) == plain
        for actual, plain in zip(word, expected)
    )

def decode_strokes(word, mapping):
    tokens = stroke_token.findall(word)
    return "".join(mapping.get(token[1], "?") if len(token) == 2 else token
                   for token in tokens)

def entries(rule):
    for anchor in anchors:
        if anchor["rule"] == rule:
            yield (lines[int(anchor["line"]) - 1][int(anchor["word"]) - 1],
                   anchor["expected"])

letter = list(entries("letter"))
stroke = list(entries("stroke"))

def score_letter(mapping):
    return sum(reading_compatible(a, b, mapping) for a, b in letter)

def score_stroke(mapping):
    return sum(decode_strokes(a, mapping) == b for a, b in stroke)

def alternate_scores(mapping, scorer):
    return [scorer(dict(zip(mapping, order))) for order in permutations(vowels)
            if order != tuple(vowels)]

letter_alt = alternate_scores(with_k, score_letter)
stroke_alt = alternate_scores(tall, score_stroke)

print("Letter trial")
for word, expected in letter:
    print(word, expected, reading_compatible(word, expected, with_k), sep="\t")
print(f"Stams lookup with k correspondence: {score_letter(with_k)}/{len(letter)}.")
print(f"Old caret label literally unchanged: {score_letter(stams)}/{len(letter)}.")
print(f"Identity: {score_letter({})}/{len(letter)}.")
print(f"Best of {len(letter_alt)} permutations: {max(letter_alt)}/{len(letter)}.")
print(f"Pass: {score_letter(with_k) >= 6 and score_letter(with_k) > max(letter_alt)}")
values_used = {b for word, expected in letter for a, b in zip(word, expected) if a != b}
print("Vowel values exercised:", "".join(v for v in vowels if v in values_used))

print("\nStroked trial")
for word, expected in stroke:
    print(word, decode_strokes(word, tall), expected, sep="\t")
print(f"Stroke-count rule: {score_stroke(tall)}/{len(stroke)}.")
print(f"Best of {len(stroke_alt)} permutations: {max(stroke_alt)}/{len(stroke)}.")
plain_bases = [(re.sub(r"p[1-5]", "p", a), b) for a, b in stroke]
print(f"Literal base alone: {sum(a == b for a, b in plain_bases)}/{len(stroke)}.")
print(f"Letter rule on base shapes: "
      f"{sum(reading_compatible(a, b, with_k) for a, b in plain_bases)}/{len(stroke)}.")
print(f"Pass: {score_stroke(tall) == 4 and score_stroke(tall) > max(stroke_alt)}")
print("Two stroked rows:", " / ".join(" ".join(decode_strokes(w, tall) for w in row)
                                          for row in lines[3:5]))
