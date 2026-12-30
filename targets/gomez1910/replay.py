"""Adapter for docs/_replay.py on gomez1910 (five telegrams)."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "texts/<folio>_transcription.txt (5 files)",
    "reading": "words.tsv (set into texts/<folio>_reading.md)",
}


def mechanical():
    K = decode.key()
    return [(d, [[(u, decode.fold(K[u]) if u in K else None) for u in decode.units(d)]]) for d in decode.DOCS]


def reading():
    return {d: " ".join(w["reading"] for w in decode.words(d)) for d in decode.DOCS}
