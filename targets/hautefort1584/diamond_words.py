"""Compare i and g at every second-hand diamond without using the edited prose."""
from collections import Counter
import json
from pathlib import Path
import re
import sys
import unicodedata

from code_context import BASE, literal, streams


def windows(radius, b=False):
    for folio in ("f207r", "f207v", "f208r", "f208v", "f209r", "f209v"):
        rows = [(loc, s) for h, loc, s in streams() if h and loc[0] == folio]
        text = literal([s for _, s in rows], 1)
        if b:
            text = "".join("b" if sign == "1" else c
                           for (_, sign), c in zip(rows, text, strict=True))
        for i, (loc, s) in enumerate(rows):
            if s not in ("^", "^!"):
                continue
            left = text[max(0, i-radius):i].rjust(radius, "?")
            right = text[i+1:i+1+radius].ljust(radius, "?")
            yield loc, s, left + "_" + right


def corpus(folder):
    sources = json.loads((BASE.parents[1] / "lang/sources.json").read_text())
    for name in sources["fr-henri4"]["ia"]:
        raw = (folder / (name + "_djvu.txt")).read_text(encoding="utf8")
        text = unicodedata.normalize("NFD", raw.lower().replace("ſ", "s"))
        yield re.sub("[^a-z]", "", text).replace("v", "u").replace("j", "i")


def occurrences(text, word):
    start = count = 0
    while (index := text.find(word, start)) >= 0:
        count += 1
        start = index + 1
    return count


def main(folder):
    texts = list(corpus(folder))
    # Longer strings for checking how many matches concern the proposed words.
    for word in ("sbaguesdu", "accompaigned", "tlagrandeurd", "ploierl"):
        print(word, [occurrences(t, word) for t in texts])
    for b in (False, True):
        for radius in (2, 3):
            print("radius", radius, "1 as b" if b else "literal")
            total = Counter()
            for loc, label, mask in windows(radius, b):
                if "?" in mask:
                    total[label, "masked"] += 1
                    continue
                # Count all starts including overlapping matches.
                pairs = [tuple(occurrences(t, mask.replace("_", c))
                               for c in "ig") for t in texts]
                i, g = map(sum, zip(*pairs))
                total[label, "i" if i > g else "g" if g > i else "tie"] += 1
                if (label == "^" and g > i) or (label == "^!" and i > g) or loc in (
                    ("f207r", "05", 10), ("f207v", "21", 8)):
                    print(*loc, label, mask, i, g, pairs)
                    if radius == 3 and b and label == "^":
                        word = mask.replace("_", "g" if g > i else "i")
                        for j, t in enumerate(texts, 1):
                            for m in re.finditer(word, t):
                                print(j, t[max(0, m.start()-8):m.end()+10])
            print(sorted(total.items()))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
