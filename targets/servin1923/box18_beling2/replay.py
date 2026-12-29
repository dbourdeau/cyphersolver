"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading_*.md."""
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
    "reading": "reading_1770.md, reading_1825.md, reading_1826.md, reading_1828.md",
}


def mechanical():
    k = decode.load_key()
    return [(d, [[(u, k.get(u))] for u in decode.units(d)]) for d in decode.DOCS]


def reading():
    return {d: decode.reading(d) for d in decode.DOCS}
