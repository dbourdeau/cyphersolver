#!/usr/bin/env python3
"""Compare the frozen first readings of image 209 (the counted text) with those of image 206 (the witness).

    python3 dorffler-1684/witness-206/compare.py     # exits non-zero if the two differ
"""
import re, sys
from pathlib import Path
HERE = Path(__file__).parent

def groups(path):
    out = []
    for l in path.read_text().splitlines():
        if l.startswith("#") or not l.strip():
            continue
        for part in re.split(r"\{[^}]*\}", l.split("|", 1)[1]):
            out += [t.split("/") for t in re.split(r"[.\s]+", part.strip()) if t]
    return out

a, b = groups(HERE.parent / "transcription.txt"), groups(HERE / "transcription.txt")
same = len(a) == len(b) and all(x[0] == y[0] for x, y in zip(a, b))
da = [i for i, x in enumerate(a) if len(x) > 1]
db = [i for i, x in enumerate(b) if len(x) > 1]
print(f"image 209: {len(a)} groups, {len(da)} doubted; image 206: {len(b)} groups, {len(db)} doubted")
print(f"first readings identical: {same}; groups doubted on both pages: {len(set(da) & set(db))}")
sys.exit(0 if same else 1)
