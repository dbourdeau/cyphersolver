from collections import Counter
from csv import DictReader
from pathlib import Path

BASE = Path(__file__).resolve().parent

def read_tsv(name):
    with (BASE / name).open(encoding="utf-8") as table:
        return list(DictReader(table, delimiter="\t"))

key = {row["glyph"]: row["letter"] for row in read_tsv("PENN57R_KEY.tsv")}
strips = [row["glyphs"].split(" / ") for row in read_tsv("PENN57R_GLYPHS.tsv")]

def translate(words, mapping):
    return ["".join(mapping[sign] for sign in word.split()) for word in words]

decoded = [translate(words, key) for words in strips]
raster = Counter(g for row in strips for word in row for g in word.split())
print(f"f57r: {sum(raster.values())} transcribed sign calls across {len(strips)} strips")
for i, words in enumerate(decoded, 1):
    print(i, "/".join(words))
print(f"Unmapped sign calls: {sum(raster[g] for g in raster if key[g] == '?')}")

# Descriptive cross-checks chosen during collation. Input is the glyph record above.
checks = {(0, 1): "ET", (0, 2): "CLARVM", (0, 3): "NON", (1, 0): "NIMIS",
          (1, 2): "NEC", (1, 3): "NIMIS", (2, 1): "ET", (3, 1): "PER",
          (3, 3): "MARIE", (4, 1): "CLAVDAS", (6, 0): "VINI",
          (6, 1): "DISTILLATI"}
def score(mapping):
    return sum(translate([strips[r][w]], mapping)[0] == word
               for (r, w), word in checks.items())

latin = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
control_scores = []
for shift in range(1, 26):
    rotated = {g: latin[(latin.index(letter) + shift) % len(latin)]
               if letter != "?" else letter for g, letter in key.items()}
    control_scores.append(score(rotated))
print(f"Descriptive lexical checks: {score(key)}/{len(checks)}")
print(f"Fixed nonzero alphabet relabellings: {len(control_scores)}; max {max(control_scores)}/{len(checks)}")
assert score(key) == len(checks), "collected words changed"
assert max(control_scores) == 0
