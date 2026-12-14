"""Replay the unchanged DB 4980 stencil on the frozen reading, in row order."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("transcription", type=Path)
parser.add_argument("stencil", type=Path)
args = parser.parse_args()
rows = [line.split() for line in args.transcription.read_text().splitlines()]
stencil = json.loads(args.stencil.read_text())
key = stencil["grid"]
assert len(rows) == len(key) == 20
assert all(len(a) == len(b) == 20 for a, b in zip(rows, key))
for pid in range(stencil["P"]):
    print(f"Pass {pid}")
    stream = []
    for index, (row, letters) in enumerate(zip(rows, key), 1):
        hits = [(col, cell) for col, (cell, p) in enumerate(zip(row, letters), 1) if p == pid]
        print(f"r{index:02d}", " ".join(f"{col}:{cell}" for col, cell in hits))
        stream.extend(cell for _, cell in hits)
    print(f"{len(stream)} cells:", "".join(stream))
    print()
