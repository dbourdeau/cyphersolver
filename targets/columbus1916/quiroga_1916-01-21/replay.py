"""Adapter for docs/_replay.py on quiroga1916 (N1987, 21 January 1916)."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "words.tsv (set into reading.md)",
}


def mechanical():
    K = decode.key()
    return [(decode.DOC, [[(u, decode.fold(K[u]) if u in K else None) for u in decode.units()]])]


def reading():
    return {decode.DOC: " ".join(w["reading"] for w in decode.words())}
