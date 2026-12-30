"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = False
POLYPHONY = {"n": ["t", "u"]}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def mechanical():
    k = decode.load_key()
    seq = []
    for u in decode.units():
        v = k.get(u)
        if v and "|" in v:
            v = v.split("|")[0]
        seq.append([(u, v)])
    return [("X-1.3.226.1", seq)]


def reading():
    return {"X-1.3.226.1": decode.reading_text()}
