"""Test words common to both DD contexts using the project's fr-henri4 files."""
from collections import Counter
import json
from pathlib import Path
import re
import sys
import unicodedata

from code_context import BASE, streams


def compare(folder):
    rows = [(p, s) for h, p, s in streams() if h == 1]
    for i, (loc, sign) in enumerate(rows):
        if sign == "DD":
            print(loc, " ".join(s for _, s in rows[i-3:i+5]))

    counts = [Counter(), Counter()]
    before = [Counter(), Counter()]
    sources = json.loads((BASE.parents[1] / "lang/sources.json").read_text())
    for name in sources["fr-henri4"]["ia"]:
        text = (folder / (name + "_djvu.txt")).read_text(encoding="utf8")
        text = unicodedata.normalize("NFD", text.lower().replace("ſ", "s"))
        text = "".join(c for c in text if not unicodedata.combining(c))
        tokens = list(re.finditer("[a-z]+", text))
        words = [m.group() for m in tokens]
        for i, word in enumerate(words):
            if word == "a" and words[i+2:i+4] == ["le", "dict"]:
                slot = 0
            elif word == "sur" and words[i+2:i+3] == ["il"]:
                slot = 1
            else:
                continue
            gap = text[tokens[i-1].end():tokens[i].start()].strip() if i else ""
            candidate = words[i+1]
            counts[slot][candidate] += 1
            before[slot][candidate, gap] += 1
    print("Totals", [sum(c.values()) for c in counts])
    for w in sorted(counts[0].keys() & counts[1].keys()):
        print(w, [c[w] for c in counts])
        print("Before sur", {p: n for (x, p), n in before[1].items() if x == w})
    for w in ("ce", "cela", "quoi"):
        print(w, [c[w] for c in counts])


if __name__ == "__main__":
    compare(Path(sys.argv[1]))
