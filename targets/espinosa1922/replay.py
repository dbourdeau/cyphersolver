"""Adapter for docs/_replay.py: key.tsv on transcription.txt against the four reading_*.md files."""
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
    "reading": "reading_625.md, reading_848.md, reading_920.md, reading_1001.md",
}


def mechanical():
    k = decode.load_key()
    return [(d, [[(u, k.get(u))] for u in decode.units(d)]) for d in decode.DOCS]


def reading():
    return {d: decode.reading(d) for d in decode.DOCS}
