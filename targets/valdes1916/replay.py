"""Adapter for docs/_replay.py on valdes1916 (both Clave No 11 telegrams)."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "words.tsv (set into texts/t1_reading.md and texts/t2_reading.md)",
}


def mechanical():
    K = decode.key()
    out = []
    for doc, _ in decode.DOCS:
        out.append((doc, [[(u, decode.fold(K[u]) if u in K else None) for u in decode.units(doc)]]))
    return out


def reading():
    return {doc: " ".join(w["reading"] for w in decode.words(doc)) for doc, _ in decode.DOCS}
