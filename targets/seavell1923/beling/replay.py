"""Adapter for docs/_replay.py: key.tsv on transcription.txt against texts/*_reading.md."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "texts/DCXXI.4.380.1_reading.md",
}


def mechanical():
    k = decode.load_key()
    out = []
    for d in decode.DOCS:
        out.append((d, [[(u, k.get(u))] for u in decode.units(d)]))
    return out


def reading():
    return {d: decode.reading(d) for d in decode.DOCS}
