"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def mechanical():
    k = decode.load_key()
    words = [[(u, k.get(u)) for u in toks] for _, toks, _, _ in decode.load_runs()]
    return [("DCXXI.3.247.2", words)]


def reading():
    return {"DCXXI.3.247.2": decode.reading_text()}
