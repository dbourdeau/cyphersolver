"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def mechanical():
    k = decode.load_key()
    units = []
    for _, _, toks, _ in decode.load_runs():
        units.extend([(u, k.get(u)) for u in toks])
    return [("DCXXI.10.991.2", [units])]


def reading():
    return {"DCXXI.10.991.2": decode.reading_text()}
