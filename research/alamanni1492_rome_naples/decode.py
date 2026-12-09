"""Decode possible glyph identifications using Aymeloglu's published transcription."""
import json
from pathlib import Path

here = Path(__file__).resolve().parent
repository = here.parents[1]
key_file = repository / "targets/milan1494/aaymeloglu/key.json"
signs = json.loads(key_file.read_text())["signs"]


def decode(token):
    values = []
    for glyph in token.split("|"):
        candidates = ["·"] if glyph == "?" else signs[glyph]["values"]
        for value in candidates:
            if value not in values:
                values.append(value)
    if len(values) == 1:
        return values[0]
    return "[" + "/".join(values) + "]"


for row in (here / "signs.tsv").read_text().splitlines():
    insert, transcription = row.split("\t")
    tokens = transcription.split()
    print(insert, len(tokens), "".join(decode(token) for token in tokens))
