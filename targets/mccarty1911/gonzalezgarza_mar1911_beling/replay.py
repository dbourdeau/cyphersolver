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
    return [("CMXV.14.1348.2-5", [[(u, k.get(u))] for u in decode.units()])]


def reading():
    return {"CMXV.14.1348.2-5": decode.reading()}
