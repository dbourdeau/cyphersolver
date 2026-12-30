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
    for _, toks, _ in decode.load_runs():
        for u in toks:
            units.append((u, k.get(u)))
    return [("CMXV.22.2160.3-3", [units])]


def reading():
    return {"CMXV.22.2160.3-3": decode.reading()}
