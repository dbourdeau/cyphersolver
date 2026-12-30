"""Adapter for docs/_replay.py on trevino1910 (11 bare outgoing telegrams)."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcriptions/<doc>.txt (11 files)",
    "reading": "words.tsv (set into texts/<doc>_reading.md)",
}


def mechanical():
    K = decode.key()
    out = []
    for doc in decode.DOCS:
        out.append((doc, [[(u, decode.fold(K[u]) if u in K else None) for u in decode.units(doc)]]))
    return out


def reading():
    return {doc: " ".join(w["reading"] for w in decode.words(doc)) for doc in decode.DOCS}
