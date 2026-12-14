"""Compare 32 with French usage. Run with a directory of five IA OCR texts."""
from collections import Counter
import json
from pathlib import Path
import re
import sys
import unicodedata

from code_context import BASE, literal, streams


def contexts():
    for hand in (0, 1):
        rows = [(loc, s) for h, loc, s in streams() if h == hand]
        signs = [s for _, s in rows]
        text = literal(signs, hand)
        for i, (loc, sign) in enumerate(rows):
            if sign == "32" or text.startswith("mais", i):
                size = 1 if sign == "32" else 4
                print(*loc, text[i-12:i], signs[i:i+size], text[i+size:i+size+12])


def pairs(path):
    text = unicodedata.normalize("NFD", path.read_text(encoding="utf8").lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    words = re.findall("[a-z]+", text.replace("ſ", "s"))
    for i, w in enumerate(words):
        if w not in ("seulement", "seullement") or not i:
            continue
        if words[i-1] not in ("non", "pas", "point", "poinct"):
            continue
        for j in range(i+1, min(len(words), i+18)):
            if words[j] in ("aussi", "ausi", "aussy", "ausy"):
                if j >= i+2:
                    yield j-i-2, words[j-1], words[i-1]
                break


def compare(folder):
    sources = json.loads((BASE.parents[1]/"lang/sources.json").read_text())
    sample = []
    for name in sources["fr-henri4"]["ia"]:
        path = folder / (name + "_djvu.txt")
        if not path.exists():
            path = folder / (name + ".txt")
        data = list(pairs(path))
        print(name, len(data), sum(w == "mais" for _, w, _ in data))
        sample.extend(data)
    for lo, hi in [(5, 5), (3, 7), (0, 15)]:
        group = [(w, neg) for gap, w, neg in sample if lo <= gap <= hi]
        print(lo, hi, Counter(w for w, _ in group),
              "pas only", Counter(w for w, neg in group if neg == "pas"))


if __name__ == "__main__":
    contexts()
    compare(Path(sys.argv[1]))
