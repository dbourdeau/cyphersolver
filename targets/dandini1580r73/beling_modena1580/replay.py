"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = False
POLYPHONY = {
    "82": ["u", "v"],
    "46": ["u", "v"],
    "388+": ["quello", "quella", "quel"],
    "988+": ["essere", "esser"],
    "9": [""],
}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def mechanical():
    k = decode.load_key()
    out = []
    for u in decode.units():
        if u == "?":
            out.append((u, None))
        else:
            out.append((u, k.get(u)))
    return [(decode.DOC_ID, [out])]


def reading():
    return {decode.DOC_ID: decode.reading()}
