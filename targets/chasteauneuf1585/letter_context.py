"""Compare open signs with and without outer word boundaries."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
import unicodedata

from compare_block import HERE, REVISED
from compare_line2 import read_rows


def letters(s):
    s = re.sub("[^a-z]", "", unicodedata.normalize("NFD", s.lower()))
    return s.replace("j", "i").replace("v", "u")


def texts(folder):
    ids = json.loads((HERE.parents[1] / "lang/sources.json").read_text())["fr-henri4"]["ia"]
    for i, name in enumerate(ids, 1):
        raw = (folder / (name + ".txt")).read_bytes()
        print(i, name, sha256(raw).hexdigest(), len(raw))
        text = raw.decode("utf-8")
        plain = re.sub("[\u0300-\u036f]", "", unicodedata.normalize("NFD", text.lower()))
        tokens = re.findall("[a-z]+", plain)
        offsets = bytearray(sum(map(len, tokens)) + 1)
        pos = 0
        for token in tokens:
            offsets[pos] = 1
            pos += len(token)
        offsets[pos] = 1
        yield "".join(tokens).replace("j", "i").replace("v", "u"), offsets


def runs():
    old = read_rows("november_values.tsv", "values")
    values = {f"{i}.{j}": letters(REVISED.get(f"{i}.{j}", value))
              for i, row in old.items() for j, value in enumerate(row, 1)}
    refs = list(values)
    # Stop before the next unresolved position. Do not use the spelling
    # of the masked sign, even where November already suggested a letter.
    for first, gap, last in (("1.29", "1.32", "2.6"), ("2.1", "2.7", "2.31"),
                             ("2.8", "2.32", "3.12"), ("5.30", "6.3", "6.25")):
        left = refs[refs.index(first):refs.index(gap)]
        right = refs[refs.index(gap)+1:refs.index(last)+1]
        yield gap, "".join(values[r] for r in left), "".join(values[r] for r in right)


def longest(corpus, left, right, boundary):
    # One unknown letter. Search both flanks with at least one known
    # letter each. Keep ties, including overlapping occurrences.
    for size in range(len(left)+len(right), 1, -1):
        hits = Counter()
        for n in range(max(1, size-len(right)), min(len(left), size-1)+1):
            mask = left[-n:] + "." + right[:size-n]
            for i, (text, offsets) in enumerate(corpus, 1):
                start = text.find(mask[:n])
                while start >= 0:
                    mid = start + n
                    if text.startswith(mask[n+1:], mid+1) and (
                            not boundary or offsets[start] and offsets[start+len(mask)]):
                        hits[mask, text[mid], i] += 1
                    start = text.find(mask[:n], start+1)
        if hits:
            return hits
    return Counter()


if __name__ == "__main__":
    corpus = list(texts(Path(sys.argv[1])))
    for ref, left, right in runs():
        print(ref, left + "." + right)
        for boundary in (False, True):
            for key, count in sorted(longest(corpus, left, right, boundary).items()):
                print("bounded" if boundary else "raw", *key, count)
